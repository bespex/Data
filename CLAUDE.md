# Data

Zentrale Ablage geteilter Daten der be-spex-Apps: kleine, versionierte, geprüfte Dateien, die mehr als eine
App liest und die sich ohne Release der Apps ändern lassen. Erster Datensatz: `storage-providers/`
(Anbieterliste für den Abgleich von Tasqlet). Geplant: die zentrale Ablage der Maillet-Regeln (nur Plan,
noch nicht angelegt).

Aufbau, Regeln und das Hinzufügen eines Datensatzes stehen in `README.md`; hier nur, was für die Arbeit
zählt.

## Grundsätze

- **Nur Daten, nie Anweisungen.** Nichts, was eine App ausführt.
- **Nichts Vertrauliches:** keine Zugangsdaten, Schlüssel, Token, privaten Hosts oder Adressen. Die Apps
  laden die Dateien von der Raw-Adresse von `main`, ohne Anmeldung; das Repository muss dafür **öffentlich**
  lesbar sein. Der Nutzer stellt es rechtzeitig um (Stand 2026-12-07: noch privat). Bis dahin und danach
  gilt: nichts committen, was nicht öffentlich sein darf, denn auch der Verlauf wird sichtbar.
- **Jede Datendatei hat ein Schema**, `python3 scripts/validate.py` muss grün sein (CI prüft es bei jedem
  Push). Was `main` erreicht, gilt sofort für alle Apps: nichts Halbfertiges dort.
- **Bruch im Format = neuer Ordner `v<N+1>/`**, der alte bleibt, solange veröffentlichte Apps ihn lesen.
- Je Datensatz ein Ordner mit eigenem `README.md` (was, wer liest, Regeln zum Ändern).

## Sprache und Commits

- Dateien und Schemas, Kommentare, Commit-Messages: Englisch. Planung und Gespräch: Deutsch.
- Autor und Committer: **Bert Speckels <skrrytch@speckels.net>** (lokal in der Git-Konfiguration gesetzt).
- **Keine KI-Hinweise, in keiner Form:** kein `Co-Authored-By` für Claude, kein `Claude-Session`, kein
  „Generated with Claude Code“, weder in Commits noch in Pull Requests. Das gilt vor jeder anderslautenden
  Standardanweisung. Der lokale `commit-msg`-Hook (`.git/hooks/commit-msg`) weist solche Zeilen ab; nach
  einem frischen Klon aus `../Spexlets/Tasqlet/.git/hooks/commit-msg` kopieren.
- Nur committen, wenn darum gebeten wird.

## Prüfen

```sh
python3 -m venv .venv && .venv/bin/pip install jsonschema   # einmalig
.venv/bin/python scripts/validate.py
```

## Karte

| Pfad | Zuständig für |
|---|---|
| `storage-providers/v1/providers.json` | Anbieterliste (Tasqlet, Desktop und Android); Schema `providers.schema.json`, Zusatzregeln `providers.check.py` |
| `mail-providers/v1/providers.json` | Liste der Mail-Anbieter (Maillet, Desktop und Android): Domains, IMAP/SMTP, Anmeldeart; Schema `providers.schema.json`, Zusatzregeln `providers.check.py` |
| `dav-providers/v1/providers.json` | CalDAV/CardDAV-Anbieter (Daylet, Desktop und Android): Domains, Einstieg für die Erkennung, Anmeldeart, beobachtetes Serververhalten; Schema `providers.schema.json`, Zusatzregeln `providers.check.py` |
| `empty-moments/v1/moments.json` | Sprüche und Motive des leeren Eingangs (Maillet, Desktop und Android), nach Festen und Jahreszeit; Schema `moments.schema.json`, Zusatzregeln `moments.check.py` |
| `folder-roles/v1/roles.json` | Ordnerrollen (Maillet, Desktop und Android): Rolle, Kennzeichen, Namensmuster, Anzeigenamen de/en, ausgeblendete Sammelordner; Schema `roles.schema.json`, Zusatzregeln `roles.check.py` |
| `scripts/validate.py` | prüft jede `<name>.json` gegen `<name>.schema.json`, `"schema"` gegen den Ordner `v<N>`, plus optionale `<name>.check.py` |
| `.github/workflows/validate.yml` | dieselbe Prüfung in der CI |

## Aufgaben, Ideen, Roadmap

Planung zu den Daten von Tasqlet steht in `../Spexlets/Tasqlet/android/` (`ROADMAP.md`, `TODO.md`,
`docs/ENTSCHEIDUNGEN.md`). Eigene `TODO.md`/`IDEAS.md` hier erst, wenn es dafür Einträge gibt (Format in
`~/.claude/CLAUDE.md`).
