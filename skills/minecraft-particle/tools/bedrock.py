"""Match observations to the actual assets and report gaps in the web preview."""
import hashlib
import json
import re
from dataclasses import asdict

COMPONENTS = set("""
emitter_initialization emitter_lifetime_once emitter_lifetime_looping emitter_lifetime_expression
emitter_lifetime_events emitter_rate_instant emitter_rate_steady emitter_rate_manual
emitter_shape_point emitter_shape_box emitter_shape_sphere emitter_shape_disc emitter_shape_entity_aabb
particle_initialization particle_initial_speed particle_initial_spin particle_motion_parametric
particle_motion_dynamic particle_motion_collision particle_lifetime_expression particle_lifetime_events
particle_appearance_billboard particle_appearance_tinting
""".split())
MATH = set("""
abs ceil exp floor ln max min pow sqrt trunc clamp cos sin inverse_lerp lerp mod round pi random random_integer
""".split())


def web_gaps(file):
    effect = file["particle_effect"]
    warnings = [f"Unsupported component {key}" for key in effect["components"]
                if key.removeprefix("minecraft:") not in COMPONENTS]
    code = json.dumps(effect).lower()
    for function in sorted(set(re.findall(r"\bmath\.(\w+)", code)) - MATH):
        warnings.append(f"Unsupported math.{function}")
    for query in sorted(set(re.findall(r"\b(?:q|query)\.(\w+)", code))):
        warnings.append(f"Check game context for query.{query}")
    return sorted(set(warnings))


def revision(recipe, children):
    """Ignore PNG encoder versions, include decoded pixels, preview inputs and event dependencies."""
    digest = hashlib.sha256()
    for layer in [recipe, *sorted(children, key=lambda r: r.name)]:
        image = layer.texture.convert("RGBA")
        definition = [layer.particle, asdict(layer.preview), image.size, getattr(layer.module, "TECHNIQUE", None)]
        digest.update(json.dumps(definition, sort_keys=True, separators=(",", ":")).encode())
        digest.update(image.tobytes())
    return digest.hexdigest()


def match(observation, recipe, children):
    unknown = {"status": "unknown", "version": None, "evidence": None}
    if not observation or observation["revision"] != revision(recipe, children):
        return unknown
    return {k: observation[k] for k in ("status", "version", "evidence", "comparison") if k in observation}
