"""Extra rules for roles.json that a JSON schema cannot express."""


def check(data):
    errors = []
    ids, names, flags = set(), {}, {}
    for r in data.get("roles", []):
        rid = r.get("id", "?")
        if rid in ids:
            errors.append(f"{rid}: duplicate role")
        ids.add(rid)
        for n in r.get("names", []):
            if n != n.lower():
                errors.append(f"{rid}: name {n!r} must be lower case")
            if n in names and names[n] != rid:
                errors.append(f"{rid}: name {n!r} is also used by {names[n]}")
            names[n] = rid
        for f in r.get("flags", []):
            if f in flags and flags[f] != rid:
                errors.append(f"{rid}: flag {f} is also used by {flags[f]}")
            flags[f] = rid
    for p in data.get("hidden", {}).get("paths", []):
        if p != p.lower():
            errors.append(f"hidden path {p!r} must be lower case")
    for f in data.get("hidden", {}).get("flags", []):
        if f in flags:
            errors.append(f"hidden flag {f} is also a role flag of {flags[f]}")
    if "inbox" not in ids:
        errors.append("the role inbox is missing")
    return errors
