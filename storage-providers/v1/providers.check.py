"""Extra rules for providers.json that a JSON schema cannot express."""
import re


def check(data):
    errors = []
    seen = set()
    for p in data.get("providers", []):
        pid = p.get("id", "?")
        if pid in seen:
            errors.append(f"{pid}: duplicate id")
        seen.add(pid)
        keys = {f["key"] for f in p.get("fields", [])}
        template = p.get("endpoint", {}).get("template", "")
        if re.search(r"[/?#@\\]", template.removeprefix("https://")):
            errors.append(f"{pid}: endpoint template may only name a host, no path")
        for r in p.get("endpoint", {}).get("regions", []):
            if not re.fullmatch(r"[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?", r["id"]):
                errors.append(f"{pid}: region id {r['id']!r} must be a host name label (a-z, 0-9, -)")
        regions = bool(p.get("endpoint", {}).get("regions"))
        for ph in re.findall(r"\{(\w+)\}", p.get("endpoint", {}).get("template", "")):
            if ph == "region":
                if not regions:
                    errors.append(f"{pid}: endpoint uses {{region}} but lists no regions")
            elif ph not in keys:
                errors.append(f"{pid}: endpoint placeholder {{{ph}}} has no field")
        if len(keys) != len(p.get("fields", [])):
            errors.append(f"{pid}: duplicate field key")
        if p.get("kind") == "s3" and not {"bucket", "access_key_id", "secret_access_key"} <= keys:
            errors.append(f"{pid}: an s3 provider needs the fields bucket, access_key_id, secret_access_key")
        for f in p.get("fields", []):
            if f["key"] == "secret_access_key" and not f["secret"]:
                errors.append(f"{pid}: secret_access_key must be marked secret")
    return errors
