"""Extra rules for providers.json that a JSON schema cannot express."""


def check(data):
    errors = []
    ids, domains = set(), {}
    for p in data.get("providers", []):
        pid = p.get("id", "?")
        if pid in ids:
            errors.append(f"{pid}: duplicate id")
        ids.add(pid)
        for d in p.get("domains", []):
            if d in domains:
                errors.append(f"{pid}: domain {d} is also used by {domains[d]}")
            domains[d] = pid
        if p.get("auth", {}).get("method") == "app-password" and "app_password" not in p.get("links", {}) and "note" not in p:
            errors.append(f"{pid}: an app-password provider needs a note or an app_password link")
        if p.get("tested") and "checked" not in p:
            errors.append(f"{pid}: tested without a checked date")
        server = p.get("server", {})
        if server.get("mkcalendar") is False and "mkcalendar_keeps_path" in server:
            errors.append(f"{pid}: mkcalendar_keeps_path without mkcalendar")
    return errors
