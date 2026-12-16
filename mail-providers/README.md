# mail-providers

Mail services that Maillet (desktop and Android) can set up from an e-mail address alone: IMAP and SMTP
server, port, encryption and how the sign-in works. Data only: no instructions, no credentials, no
personal data.

| Version | File | Used by |
|---|---|---|
| `v1/` | `providers.json` (schema: `providers.schema.json`) | Maillet (desktop and Android) |

Apps load `mail-providers/v1/providers.json` from the `main` branch, keep the last good copy and ship one for
offline use. The lookup itself happens on the device: the address never leaves it. A breaking change of the
format gets a new folder `v2/`; `v1/` stays as long as released apps read it.

## Add or change a provider

1. Edit `v1/providers.json` (every field is described in `v1/providers.schema.json`). Texts in German and English.
2. Run `python3 scripts/validate.py` from the repository root (needs `jsonschema`).
3. Open a pull request. The CI runs the same check. What lands on `main` is live for all apps.

## Rules

- Take the values from the provider's own help pages. `checked` is the date a person last compared them; leave it
  out if that did not happen. `tested` is `true` only after a real sign-in, mail reading and sending worked.
- Encryption is `ssl` or `starttls`, never none. Hosts are plain DNS names, no ports, paths or schemes.
- `auth.method`: `password`, `app-password` (a separate password for apps; give the `app_password` link or a
  note) or `oauth2` (no password works; the entry says so in a note and apps that cannot do OAuth2 tell the
  user). Apps without OAuth2 support still list such a provider so that they can explain instead of failing.
- Links are `https` only. A domain belongs to one provider.
- Apps skip fields and values they do not know, so `v1` may gain optional fields; a provider with a broken
  known field makes apps reject the whole file. Anything released apps must understand needs `v2/`.
