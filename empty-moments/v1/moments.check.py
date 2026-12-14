"""Extra rules for moments.json: unique ids, icons that exist and are used, ranges in order."""


def check(data: dict) -> list[str]:
    errors = []
    moments = data["always"] + [m for p in data["periods"] for m in p["moments"]]
    for what, ids in (("moment", [m["id"] for m in moments]), ("period", [p["id"] for p in data["periods"]])):
        errors += [f"{what} id {i!r} is used twice" for i in sorted({i for i in ids if ids.count(i) > 1})]
    used = {m["icon"] for m in moments}
    errors += [f"icon {i!r} is missing" for i in sorted(used - set(data["icons"]))]
    errors += [f"icon {i!r} is not used" for i in sorted(set(data["icons"]) - used)]
    for p in data["periods"]:
        errors += [f"period {p['id']}: a moment without a place" for m in p["moments"] if "place" not in m][:1]
        for r in p.get("dates", []) + ([p["easter"]] if "easter" in p else []):
            if r["from"] > r["to"]:
                errors.append(f"period {p['id']}: {r['from']} is after {r['to']}")
    return errors
