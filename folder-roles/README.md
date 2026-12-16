# folder-roles

What a mail folder is for: inbox, sent, drafts, archive, spam, trash. Maillet (desktop and Android) shows every
folder under the name of its **role** in the language of the app, not under the name the server gave it, so that
the same folder reads the same on every service. Data only: no instructions, no credentials, no personal data.

| Version | File | Used by |
|---|---|---|
| `v1/` | `roles.json` (schema: `roles.schema.json`) | Maillet (desktop and Android) |

Apps load `folder-roles/v1/roles.json` from the `main` branch, keep the last good copy and ship one for offline
use. A breaking change of the format gets a new folder `v2/`; `v1/` stays as long as released apps read it.

## How an app finds the role

1. The special-use flags of the server (RFC 6154: `\Sent`, `\Drafts`, `\Trash`, `\Junk`, `\Archive`, `\All`) win.
2. Else the last part of the folder path (separator `/` or `.`; prefixes such as `INBOX.`, `[Gmail]/` fall away),
   compared in lower case with `names`.
3. Else it is a folder of the user's own and keeps its name. `INBOX` is always the inbox.

`hidden` lists virtual folders (Gmail's starred and important views) that apps do not list as folders: the star is
the app's own "Gemerkt".

## Add or change a name

1. Edit `v1/roles.json`: names in lower case, one name in one role only; `display` in German and English.
2. Run `python3 scripts/validate.py` from the repository root (needs `jsonschema`).
3. Open a pull request. The CI runs the same check. What lands on `main` is live for all apps.

## Rules

- Take names from what services really use (their help pages or a folder list of a real account).
- Apps skip fields they do not know, so `v1` may gain optional fields. Anything released apps must understand
  needs `v2/`.
