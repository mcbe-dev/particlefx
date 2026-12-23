"""Compile each billboard scalar independently of the emitter's last update."""
import re
from copy import deepcopy

VARIABLE = re.compile(r"\b(?:variable|v)\.(\w+)\b", re.I)
ASSIGN = re.compile(r"(?:variable|v)\.(\w+)\s*=(?!=)\s*(.+)", re.I | re.S)


def references(expression):
    return {name.lower() for name in VARIABLE.findall(expression)}


def compile_billboard(source):
    parts = source["particle_effect"]["components"]
    update = parts.get("minecraft:particle_initialization", {}).get("per_update_expression")
    key = "minecraft:particle_appearance_billboard"
    if not update or key not in parts:
        return source

    writes = re.findall(r"\b(?:variable|v)\.(\w+)\s*=(?!=)", update, re.I)
    names = {name.lower() for name in writes}
    if not names & references(str(parts[key])):
        return source

    assignments = []
    for statement in update.split(";"):
        if not statement.strip():
            continue
        match = ASSIGN.fullmatch(statement.strip())
        if not match:
            raise ValueError(f"Expected a simple particle update assignment: {statement}")
        assignments.append((match[1].lower(), match[2]))

    def local(expression):
        return VARIABLE.sub(lambda m: "t." + m[1] if m[1].lower() in names else m[0], expression)

    def compile_value(value):
        if isinstance(value, dict):
            return {k: compile_value(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return [compile_value(v) for v in value]
        if not isinstance(value, str) or not references(value) & names:
            return value
        # Backward slicing keeps repeated updates (e.g. scale = scale * fade) in order.
        needed = references(value) & names
        steps = []
        for name, rhs in reversed(assignments):
            if name in needed:
                needed.remove(name)
                needed.update(references(rhs) & names)
                if re.search(r"\bmath\.random(?:_integer)?\s*\(", rhs, re.I):
                    raise ValueError("Use particle_random_1..4 for repeatable billboard inputs")
                steps.append(f"t.{name}={local(rhs)};")
        if needed or ";" in value:
            raise ValueError(f"Billboard needs a self-contained expression: {value}")
        return "".join(reversed(steps)) + f"return {local(value)};"

    result = deepcopy(source)
    result["particle_effect"]["components"][key] = compile_value(parts[key])
    return result
