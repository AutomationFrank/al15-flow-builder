# AL15 Flow Builder

Erzeugt fertige Node-RED-Flows für den ifm IO-Link-Master **AL1590 / AL1591** (IoT-Core) – ohne Kenntnisse in Node-RED, REST oder JSON. Der Builder liest die Datenstruktur des Masters (`gettree`), du wählst Werte, Funktionen und Dashboard-Seiten aus, und er erzeugt die Flows oder überträgt sie direkt in Node-RED auf dem AL15. Oberfläche und Handbuch auf Deutsch und Englisch.

*English version below.*

> **Disclaimer**
> Diese Software ist kein offizielles ifm-Produkt. Der AL15 Flow Builder wird ausschließlich zu Demonstrations- und Evaluierungszwecken bereitgestellt. Er wurde als internes Werkzeug / Prototyp entwickelt, um Konfigurationsabläufe zu vereinfachen und mögliche Ansätze für die Geräteeinrichtung zu zeigen.
> Diese Software wird von ifm weder freigegeben noch unterstützt oder gepflegt. Sie ist nicht nach offiziellen Produkt-, Qualitäts- oder Sicherheitsstandards getestet. Die Anwendung ist nicht digital signiert; Betriebssystem oder Virenschutz können daher beim Start eine Warnung anzeigen. Die Nutzung erfolgt vollständig auf eigenes Risiko.

![Werteliste](docs/werteliste.png)

## Download und Start (Windows)

1. Unter [Releases](../../releases) die aktuelle `AL15-Flow-Builder-v<Version>.zip` herunterladen und entpacken.
2. `AL15FlowBuilder_<Version>.exe` doppelklicken – keine Installation, kein Python nötig.
3. Handbuch: PDF in der ZIP (Deutsch und Englisch) oder im Programm mit **F1**.

Einstellungen und IODD-Cache liegen in `%APPDATA%\AL15FlowBuilder`.

## Funktionen

- **Wizard** – Schritt für Schritt: Verbinden → Ziel → Funktionen → Werte → Dashboard → Ausgaben → Takte und Last → Node-RED → Prüfliste und Übertragen
- **Prozessdaten** lesen und schreiben (pdin/pdout), IODD-interpretiert in physikalischen Einheiten, gebündelt nach Takt
- **Parameter** lesen/schreiben, ISDU über Index/Subindex, Parametersatz sichern, vergleichen und zurückschreiben
- **IODDs** automatisch über den IODDfinder holen und auf den AL15 übertragen
- **Digital I/O** (Pin 2 / Pin 4) und **Watchdog** für Master und Ports
- **Berechnungen** (Analogwandler, ComputeBox) und **Logik** (LogicBox, Hysterese, Flanke, Stufenschalter, In to Out mit OR / AND / XOR und Klammern oder skaliertem Zahlenwert)
- **Dashboards ohne Programmieren** (FlowFuse Dashboard 2.0): Seiten per Drag & Drop mit Einfügemarkierung, Live-Vorschau jedes Elements und der ganzen Seite
  - Anzeigen: Kachel, Kachel mit Chart, Mehrfach-Chart, Rundinstrument, Balken, LED / Ampel, Statustext, Tabelle, Statistik
  - Bedienen: Schalter, Taster, Eingabe, Auswahl, Schieber – über die vorhandenen Schreibwege mit Rückmeldung
- **Aufzeichnung** als CSV per FTP/FTPS/SFTP, Anbindung an **moneo** (IoT-Core-Agent) und **OPC-UA-Server**
- **IoT-Core-Bus**: alle Zugriffe gebündelt, höchstens ein Request gleichzeitig am Master
- **Auf AL15 übertragen** (Node-RED Admin API, vorher Sicherung), danach Editor und Dashboard über den Hostnamen im Browser öffnen

![Dashboard-Elemente](docs/dashboard-elemente.png)

## Voraussetzungen

- ifm AL1590 / AL1591 mit IoT-Core, vom PC aus erreichbar
- Node-RED auf dem AL15 (geprüft mit Node-RED 4 und 5; ab Werk aus – der Builder kann es starten)
- Für Dashboards: `@flowfuse/node-red-dashboard` in Node-RED

## Aus dem Quellcode starten

Python 3.8 oder neuer mit tkinter (unter Windows im Python-Installer enthalten). Es werden keine weiteren Pakete benötigt.

```
start_local.bat
```

oder direkt `python AL15FlowBuilder_<Version>.py`. Flows ohne Oberfläche aus einer gespeicherten kompletten Konfiguration:

```
python AL15FlowBuilder_<Version>.py --build projekt.json --out flows.json [--host 192.168.0.10]
```

## Selbsttest

```
run_tests.bat
```

bzw. `python AL15FlowBuilder_<Version>.py --selftest` – über 70 Stufen, ohne Gerät und ohne Oberfläche. Einige Stufen führen das erzeugte JavaScript mit Node.js aus, wenn `node` installiert ist.

## EXE und Release bauen

```
build_release.bat
```

Installiert PyInstaller (`requirements-build.txt`), erzeugt die Handbücher als PDF (über Edge oder Chrome), baut die EXE und packt `dist\AL15-Flow-Builder-v<Version>.zip` (EXE, Handbuch DE/EN, LIESMICH.txt). Die ZIP gehört als Asset in ein GitHub-Release.

## Aufbau

| Datei / Ordner | Inhalt |
|---|---|
| `AL15FlowBuilder_<Version>.py` | das komplette Programm (eine Datei, nur Python-Standardbibliothek) |
| `AENDERUNGEN.md` | Änderungen je Version |
| `start_local.bat`, `run_tests.bat`, `build_release.bat` | Start, Selbsttest, Release bauen |
| `tools/make_release.py` | Handbuch-PDFs, EXE und ZIP erzeugen |
| `release/LIESMICH.txt` | Vorlage für die Kurzanleitung in der ZIP |
| `docs/` | Bilder für dieses README |

## Lizenz

Apache License 2.0 – siehe [LICENSE](LICENSE) und [NOTICE](NOTICE).

---

## English

AL15 Flow Builder generates ready-to-use Node-RED flows for the ifm IO-Link master **AL1590 / AL1591** (IoT core) – no knowledge of Node-RED, REST or JSON needed. It reads the master's data structure (`gettree`); you choose values, functions and dashboard pages, and it generates the flows or transfers them straight into Node-RED on the AL15. User interface and manual in German and English.

> **Disclaimer**
> This software is not an official ifm product. The AL15 Flow Builder is provided for demonstration and evaluation purposes only. It has been developed as an internal/prototype tool to simplify configuration workflows and showcase possible approaches for device setup.
> This software is not released, supported, or maintained by ifm. It is not tested according to official product quality or security standards. The application is not digitally signed, which means your operating system or antivirus software may display a warning when starting it. Use of this tool is entirely at your own risk.

**Download and start (Windows):** download `AL15-Flow-Builder-v<version>.zip` from [Releases](../../releases), unzip, double-click `AL15FlowBuilder_<version>.exe` – no installation, no Python needed. Manual as PDF in the ZIP or **F1** in the program. Settings and IODD cache are stored in `%APPDATA%\AL15FlowBuilder`.

**Features:** wizard; read/write process data (IODD-interpreted, bundled per rate); parameters, ISDU, parameter sets; IODD download and transfer to the AL15; digital I/O and watchdog; calculations and logic (incl. In to Out with OR / AND / XOR and brackets or scaled numbers); dashboards without programming (FlowFuse Dashboard 2.0) with drag & drop and live preview – tile, chart, multi chart, gauge, bar, LED, status text, table, statistics, switch, push button, input, selection, slider; CSV recording via FTP/FTPS/SFTP, moneo and OPC UA server; IoT core bus; transfer to the AL15 and open editor and dashboard via the host name.

**Requirements:** AL1590 / AL1591 with IoT core reachable from the PC; Node-RED on the AL15 (tested with 4 and 5); for dashboards `@flowfuse/node-red-dashboard`.

**From source:** Python 3.8+ with tkinter, no other packages – `start_local.bat` or `python AL15FlowBuilder_<version>.py`. Self-test: `run_tests.bat`. Release: `build_release.bat`.

**License:** Apache License 2.0 – see [LICENSE](LICENSE) and [NOTICE](NOTICE).
