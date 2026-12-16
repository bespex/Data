# storage-providers

The storage providers the Tasqlet apps (desktop and Android) offer in their setup assistant for syncing.
Data only: no instructions, no credentials, no personal data.

| Version | File | Used by |
|---|---|---|
| `v1/` | `providers.json` (schema: `providers.schema.json`) | Tasqlet (desktop and Android) |

Apps load `storage-providers/v1/providers.json` from the `main` branch and ship a copy for offline use. A
breaking change of the format gets a new folder `v2/`; `v1/` stays as long as released apps read it.

## Add or change a provider

1. Edit `v1/providers.json` (every field is described in `v1/providers.schema.json`). Texts in German and English.
2. Run `python3 scripts/validate.py` from the repository root (needs `jsonschema`).
3. Open a pull request. The CI runs the same check. What lands on `main` is live for all apps.

## Rules

- `tested` is `true` only after the app's connection test (write, read, list, delete an object) passed
  against this provider.
- `checked` is the date a person last verified price, free tier and steps on the provider's own pages.
  Prices are information only; say so and give the month.
- The endpoint is shown to the user and must be confirmed before credentials are entered. Use `https`.
- Fields that hold a secret must have `"secret": true`.
- Apps skip fields and provider kinds they do not know, so `v1` may gain optional fields and new kinds
  (such as `webdav`). A provider with a broken known field makes apps reject the whole file. Anything
  released apps must understand to work correctly needs `v2/`.
- The endpoint template names only `https://` and a host; region ids are host name labels
  (`a-z`, `0-9`, `-`). Apps refuse anything else, so no entry can lead to another address.
