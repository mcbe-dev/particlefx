"""Build the approved reference index. Never load a candidate from this module."""
import json
import bedrock
from functools import lru_cache
import re
import subprocess
from pathlib import Path

from fx import LIBRARY, Recipe, dependencies, preview_gaps

SKILL = LIBRARY.parent
GROUPS = ("purpose", "style", "shape", "motion", "element", "placement", "color", "technique")
SEMANTIC = ("purpose", "shape", "motion", "element", "placement", "color")


def read(path):
    def distinct(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"{path}: duplicate key {key}")
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=distinct)


@lru_cache(maxsize=None)
def validator(name):
    try:
        from jsonschema import Draft202012Validator
        from referencing import Registry, Resource
    except ImportError:
        raise SystemExit('Catalog validation requires python -m pip install "jsonschema>=4.18"')
    directory = SKILL / "schemas"
    schema = read(directory / f"{name}.schema.json")
    Draft202012Validator.check_schema(schema)
    meta = read(directory / "metadata.schema.json")
    registry = Registry().with_resource(meta["$id"], Resource.from_contents(meta))
    return Draft202012Validator(schema, registry=registry)


def validate(check, data, source):
    error = next(check.iter_errors(data), None)
    if error:
        raise ValueError(f"{source} {error.json_path}: {error.message}")


def taxonomy():
    directory = SKILL / "taxonomy"
    check = validator("taxonomy")
    groups = {}
    for group in GROUPS:
        terms = read(directory / f"{group}.json")
        validate(check, terms, group)
        seen = {}
        for key, term in terms.items():
            for lang in ("ko", "en"):
                for word in (key, term["label"][lang], *term["aliases"][lang]):
                    norm = word.casefold().replace("_", " ").strip()
                    if seen.setdefault(norm, key) != key:
                        raise ValueError(f"{group}: ambiguous alias {word}")
        groups[group] = terms
    phrases = read(directory / "phrases.json")
    for word, filters in phrases.items():
        if not word.strip() or not isinstance(filters, list) or not filters:
            raise ValueError(f"invalid phrase {word}")
        for token in filters:
            field, _, key = token.partition(":")
            if key not in groups.get(field, {}):
                raise ValueError(f"{word}: invalid filter {token}")
    return {"schema_version": 1, "groups": groups, "phrases": phrases,
            "search": read(SKILL / "search-config.json"), "guides": read(SKILL / "techniques.json")}


def check_terms(groups, field, values, name):
    unknown = set(values) - groups[field].keys()
    if unknown:
        raise ValueError(f"{name}: unknown {field} {sorted(unknown)}")


def annotation_path(recipe):
    if recipe.path.resolve().parent == LIBRARY.resolve():
        return SKILL / "metadata" / (recipe.name + ".json")
    return recipe.path.with_suffix(".meta.json")


def validate_annotation(data, groups, source):
    validate(validator("metadata"), data, source)
    for field in SEMANTIC:
        check_terms(groups, field, data[field], source)
    if "origin" in data:
        check_terms(groups, "placement", [data["origin"]], source)
    for field in ("name", "description", "learning"):
        if not re.search("[가-힣]", data[field]["ko"]) or not re.search("[a-zA-Z]", data[field]["en"]):
            raise ValueError(f"{source}: check both translations of {field}")


def annotation(recipe, groups):
    if getattr(recipe.module, "INTERNAL", False):
        return None
    path = annotation_path(recipe)
    if not path.is_file():
        raise ValueError(f"Missing metadata: {path}")
    data = read(path)
    validate_annotation(data, groups, path.name)
    check_terms(groups, "style", recipe.tags, path.name)
    if not recipe.tags or not re.fullmatch(r"[a-z][a-z0-9_]*", recipe.name):
        raise ValueError(f"{path}: expected style tags and a valid recipe stem")
    identifier = recipe.particle["particle_effect"]["description"]["identifier"]
    if identifier != "mcfx:" + recipe.name:
        raise ValueError(f"{path}: identifier must be mcfx:{recipe.name}")
    return data


def metadata(groups, directory=SKILL / "metadata"):
    result = {}
    for path in sorted(directory.glob("*.json")):
        data = read(path)
        validate_annotation(data, groups, path.name)
        result[path.stem] = data
    return result


def addition_order():
    try:
        history = subprocess.check_output(
            ["git", "log", "--format=", "--name-only", "--diff-filter=A", "--no-renames", "--", "."],
            cwd=LIBRARY, text=True, encoding="utf-8", stderr=subprocess.DEVNULL)
    except (OSError, subprocess.CalledProcessError):
        return {}
    order = {}
    for line in history.splitlines():
        if line.endswith(".py"):
            order.setdefault(Path(line).stem, len(order))
    return order


def technical(recipe, children):
    fx = recipe.particle["particle_effect"]
    parts = {key.removeprefix("minecraft:"): value for key, value in fx["components"].items()}
    face = parts["particle_appearance_billboard"]
    facing = face.get("facing_camera_mode", "lookat_xyz")
    uv = face["uv"]
    flip = uv.get("flipbook")
    driver = getattr(recipe.module, "TECHNIQUE", None)
    required = driver in {"snapshot", "pursuit", "tether", "grapple", "shackle"}
    expressions = json.dumps(parts)
    inputs = set(recipe.preview.variables)
    features = []
    if re.search(r"\b(?:v|variable)\.yaw\b", expressions, re.I):
        inputs.add("yaw")
        features.append("cast_yaw")
    if re.search(r"\b(?:variable|v|math|t|temp|query|q|context|c)\.", expressions, re.I):
        features.append("molang")
    if driver in {"coil", "tether", "chain"}:
        features.append("tiling")
    if children:
        features.append("event_chain")
    if parts.get("emitter_local_space", {}).get("position"):
        features.append("local_space")
    if facing == "direction_z":
        features.append("directed_plane")
    elif facing.startswith(("lookat", "rotate")):
        features.append("camera_facing")
    if flip is not None:
        features.append("flipbook")
    elif re.search(r"\b(?:v|variable|t|temp)\.", json.dumps(uv.get("uv")), re.I):
        features.append("dynamic_uv")
    for component, key in (("particle_motion_parametric", "parametric_motion"),
                           ("particle_motion_dynamic", "dynamic_motion"),
                           ("particle_motion_collision", "collision")):
        if component in parts:
            features.append(key)
    if fx.get("curves"):
        features.append("curves")

    def emitter(group):
        prefix = f"emitter_{group}_"
        return sorted(key[len(prefix):] for key in parts if key.startswith(prefix))

    return {
        "features": sorted(features), "driver": driver,
        "script": "required" if required else "optional" if driver else "none",
        "facing": facing, "inputs": sorted(inputs),
        "dependencies": [child.particle["particle_effect"]["description"]["identifier"] for child in children],
        "texture": {"width": recipe.texture.width, "height": recipe.texture.height,
                    "flipbook": flip is not None, "max_frame": (flip or {}).get("max_frame")},
        "emitter": {"rate": emitter("rate"), "shape": emitter("shape")},
        "offline_warnings": preview_gaps(recipe),
        "web_warnings": sorted({gap for r in [recipe, *children] for gap in bedrock.web_gaps(r.particle)}),
    }


def approved():
    for path in sorted(LIBRARY.glob("*.py")):
        recipe = Recipe(path)
        if not getattr(recipe.module, "INTERNAL", False):
            yield recipe, dependencies(recipe)


def observations():
    # Historical captures establish only partial coverage, even if all sampled views passed.
    result = {}
    for study in read(SKILL / "observations.json"):
        for name in study["effects"]:
            if (not study["version"] or not study["evidence"] or
                    name in result and result[name]["version"] == study["version"]):
                raise ValueError(f"Invalid or duplicate Bedrock observation for {name}")
            revision = study["revisions"][name]
            if not re.fullmatch("[a-f0-9]{64}", revision):
                raise ValueError(f"Invalid revision for {name}")
            result[name] = {"status": study.get("status", "partial"), "revision": revision,
                            "version": study["version"], "evidence": study["evidence"]}
            if study.get("paired"):
                path = SKILL / "studies" / study["version"] / name
                data = read(path.with_suffix(".json"))
                if (data["version"] != study["version"] or revision != data["revision"]
                        or not path.with_suffix(".webp").is_file()):
                    raise ValueError(f"Mismatched evidence for {name}")
                result[name]["comparison"] = {"file":f"studies/{study['version']}/{name}.webp",
                                              "seconds":data["selected"]}
    return result


def compile_catalog(rows):
    terms = taxonomy()
    groups = terms["groups"]
    descriptions = metadata(groups)
    history = observations()
    order = addition_order()
    entries = []
    seen = set()
    for recipe, children in rows:
        name = recipe.name
        if any(r.path.resolve().parent != LIBRARY.resolve() for r in [recipe, *children]):
            raise ValueError(f"{name}: non-library recipe or dependency")
        if name in seen or getattr(recipe.module, "INTERNAL", False):
            raise ValueError(f"{name}: duplicate or internal recipe")
        if name not in descriptions:
            raise ValueError(f"Missing metadata: {name}.json")
        seen.add(name)
        identifier = recipe.particle["particle_effect"]["description"]["identifier"]
        if identifier != "mcfx:" + name:
            raise ValueError(f"{name}: unexpected identifier {identifier}")
        info = technical(recipe, children)
        check_terms(groups, "style", recipe.tags, name)
        check_terms(groups, "technique", info["features"], name)
        entries.append({
            "particle_license": "CC0-1.0", "id": name, "identifier": identifier, "style": list(recipe.tags),
            "summary": recipe.module.__doc__.strip().splitlines()[0],
            "added": order.get(name), "metadata": descriptions.pop(name),
            "technical": info,
            "review": {"status": "approved", "vanilla_reference": recipe.reference,
                       "bedrock": bedrock.match(history.pop(name, None), recipe, children)},
        })
    if history:
        raise ValueError(f"Orphan observation: {sorted(history)}")
    if descriptions:
        raise ValueError(f"Orphan metadata: {sorted(descriptions)}")
    index = {"schema_version": 1, "entries": entries}
    validate(validator("catalog"), index, "catalog")
    return index, terms


def write(directory, index, terms):
    directory.mkdir(parents=True, exist_ok=True)
    for key, data in (("catalog", index), ("taxonomy", terms)):
        (directory / f"{key}.json").write_text(
            json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")


def run(action, directory):
    index, terms = compile_catalog(approved())
    entries = index["entries"]
    if action == "build":
        write(directory, index, terms)
    print(f"{len(entries)} approved effects, {sum(e['metadata'] is not None for e in entries)} annotated")
    return 0
