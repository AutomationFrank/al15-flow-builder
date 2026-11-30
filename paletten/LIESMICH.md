# Offline-Paletten für das Release

`tools/make_release.py` legt alle `*.tgz` aus diesem Ordner (mit `.sha256` und der Lizenz des Pakets)
in den Ordner `Paletten/` des Release-ZIP. Der Builder findet sie dort neben der EXE und installiert
sie bei „Auf AL15 übertragen“, wenn sie in Node-RED auf dem AL15 fehlen.

Die tgz-Dateien selbst stehen nicht im Repository (`.gitignore`). Erwartet werden Offline-Bundles
(npm pack mit allen Abhängigkeiten, Node-RED 4.1 / Node.js 22 / ARM64), z. B.:

- `flowfuse-node-red-dashboard-1.32.0-offline.tgz` + `.sha256` – @flowfuse/node-red-dashboard (Apache-2.0)

Bekannt sind die Pakete aus `V24_PALS` im Programm (Dashboard 2.0, OPC UA); andere bricht das Skript ab.
Neue Pakete auch in `NOTICE` eintragen.
