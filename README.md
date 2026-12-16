# Data

Shared data of the be spex apps in one place: small, versioned, validated files that more than one app
reads, and that can change without a release of the apps.

| Dataset | What | Used by |
|---|---|---|
| [`storage-providers/`](storage-providers/) | Storage providers offered for syncing (S3-compatible services first) | Tasqlet (desktop and Android) |
| [`mail-providers/`](mail-providers/) | Mail services Maillet sets up from an address alone (servers, ports, sign-in method) | Maillet (desktop and Android) |
| [`dav-providers/`](dav-providers/) | Calendar and contacts services Daylet sets up from an address alone (CalDAV/CardDAV start, sign-in, observed server behaviour) | Daylet (desktop and Android) |
| [`empty-moments/`](empty-moments/) | What Maillet shows when the inbox is empty: sayings with motifs, by festival and season | Maillet (desktop and Android) |
| [`folder-roles/`](folder-roles/) | What a mail folder is for (inbox, sent, archive, ...), by server flag and common names, with display names per language | Maillet (desktop and Android) |
| `maillet/` (planned) | Central store of the Maillet rules | Maillet |

## Layout

```
<dataset>/
  README.md              what it is, who reads it, rules for editing
  v<N>/
    <name>.json          the data, top-level "schema": N
    <name>.schema.json   JSON schema (required)
    <name>.check.py      optional extra rules: def check(data) -> list[str]
scripts/validate.py      checks every dataset; the CI runs it on every push
```

Apps read raw files from the `main` branch, for example
`https://raw.githubusercontent.com/bespex/Data/main/storage-providers/v1/providers.json`, and keep a
bundled copy for offline use. A breaking change gets a new folder `v<N+1>/`; the old one stays while
released apps read it.

## Rules

- Only data, never instructions or code that an app would run.
- Nothing secret and nothing personal: no credentials, keys, tokens, private hosts or addresses.
- Every data file has a schema; `scripts/validate.py` must pass.
- To add a dataset: create the folder with `README.md` and `v1/`, add a row to the table above.
