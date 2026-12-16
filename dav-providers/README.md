# dav-providers

Calendar and contacts services (CalDAV/CardDAV) that Daylet (desktop and Android) can set up from an e-mail
address alone: where discovery starts, how the sign-in works and how the server treats data an app writes.
Data only: no instructions, no credentials, no personal data.

| Version | File | Used by |
|---|---|---|
| `v1/` | `providers.json` (schema: `providers.schema.json`) | Daylet (desktop and Android) |

Apps load `dav-providers/v1/providers.json` from the `main` branch, keep the last good copy and ship one for
offline use. The lookup itself happens on the device: the address never leaves it. A provider that is not
listed still works if its server answers `/.well-known/caldav`; the list adds the sign-in hints and the
server's known behaviour. A breaking change of the format gets a new folder `v2/`; `v1/` stays as long as
released apps read it.

## Add or change a provider

1. Edit `v1/providers.json` (every field is described in `v1/providers.schema.json`). Texts in German and English.
2. Run `python3 scripts/validate.py` from the repository root (needs `jsonschema`).
3. Open a pull request. The CI runs the same check. What lands on `main` is live for all apps.

## Rules

- Take the values from the provider's own help pages. `checked` is the date a person last compared them; leave it
  out if that did not happen. `tested` is `true` only after a real sign-in, reading calendars and contacts, and
  creating, changing and deleting a task list with one task worked.
- `server` holds what was observed in such a test, not what the provider advertises. Leave a field out if it
  was not tried; apps then assume the cautious case.
- Only providers reachable with a password or an app password. Services that need OAuth2 or their own
  protocol (Google, iCloud, Microsoft) are not a goal of Daylet and are not listed.
- Links are `https` only. A domain belongs to one provider.
- Apps skip fields and values they do not know, so `v1` may gain optional fields; a provider with a broken
  known field makes apps reject the whole file. Anything released apps must understand needs `v2/`.
