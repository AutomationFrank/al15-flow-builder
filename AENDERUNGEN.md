# Änderungen

Neueste Version zuerst. Dieselbe Liste steht im Handbuch (Kapitel „Änderungen“) – englisch im Manual (chapter "Changes").

## Version 2.4

- Reiter ①: alles, was in der Werteliste gelesen wird (Haken „Lesen“ oder „auto“), kommt im Takt aus ① mit einem gemeinsamen getdatamulti und steht in global.AL15.Port<n>.in – jetzt auch Geräte- und Portwerte wie Status, Diagnose, Hersteller, Produktname, Port-Modus und Parameter. Bisher wurden diese nur im Parameter-Flow gelesen und standen in Port<n>.par
- Ein getdatamulti je Takt: Digital I/O und die zyklisch gelesenen pdout-Istwerte senden keine eigenen Abfragen mehr, sondern hängen an derselben Poll-Klasse. Getrennt bleibt nur der Watchdog (Status aller Ports)
- Berechnungen, Logik, Dashboard, Aufzeichnung, moneo und OPC UA verwenden für diese Werte Port<n>.in. Parameter, die Logik, In to Out oder Stufenschalter schreiben, bleiben Parameter (Port<n>.par, Rücklesen nach dem Schreiben)
- Reiter ② (Parameter, Port<n>.par): nur noch auf Anforderung lesen oder schreiben – Knopf, Parameterseite, nach dem Schreiben. Kein automatisches Lesen mehr je Bereitschaft des Ports
- Rohdaten-Modus: ist der HEX-Wert pdin selbst angehakt, steht er jetzt ebenfalls in Port<n>.in (bisher nach dem Entschlüsseln verworfen)
- Auf AL15 übertragen: fehlt Dashboard 2.0 (oder OPC UA) in Node-RED auf dem AL15, installiert der Builder die Offline-Palette (tgz) vor dem Übertragen über die Admin-Schnittstelle – mit Rückfrage, Prüfung von Paketname und Prüfsumme, Anzeige „hochladen … %“, „installiert … m:ss“ und Fortschrittsbalken (dauert ca. 3 min). Gesucht wird neben dem Programm, in Downloads und im zuletzt gewählten Ordner. Das Release-ZIP bringt die Palette für Dashboard 2.0 im Ordner Paletten mit
- Editor/Dashboard im Browser öffnen: Hostname des AL15 wird jetzt gefunden – gelesen aus network/br0/hostname (bisher der leere Feldbus-Hostname, dann blieb es bei der IP); geöffnet wird über <Name>.local, z. B. https://ifm-AL1591-000253600146.local:1880
- Wizard: Fenster breiter (1480 Pixel, höchstens 92 % des Bildschirms), Schritt 3 heißt „Werte (zyklisch)“
- Mehrere Bildschirme: Dialoge, Wizard, Handbuch, Hinweise und Tooltips öffnen auf dem Bildschirm, auf dem das Programm liegt (bisher immer auf dem Hauptbildschirm). Nach dem Sprachwechsel erscheint das Fenster wieder auf demselben Bildschirm
- Performance-Seite: der Schalter „Performance testen“ antwortet sofort („Messung startet …“). Ein Fehler in der Auswertung steht als rote Zeile auf der Seite; kommt 5 s nach dem Schalten keine Antwort von Node-RED, zeigt die Seite, welche Knoten im Editor zu prüfen sind
- Behoben: Performance-Seite blieb stumm – die Dashboard-Lastsenkung (nur bei Änderung senden) hüllte auch das Performance-Gate mit drei Ausgängen ein; das Gate lieferte dadurch nie etwas. Functions mit mehreren Ausgängen oder eigenem node.send bleiben jetzt ohne Hülle
- Änderungsliste 2.3: genaue Zahlen (134 Tooltips, 41 Spaltenköpfe)

## Version 2.3

- Tooltips überall: 134 neue Beschreibungen für Knöpfe, Felder und Auswahlen in Hauptfenster, Wizard (auch die Schritt-Knöpfe), Seiten-Editor, Einstellungen, Lesemodus, In to Out und Stufenschalter – auch für wechselnde Texte wie „Port 3 (X3)“, „Eingang 4:“ oder „Meldungen (2)“
- Tooltips auf den 41 Spaltenköpfen der Listen, z. B. Lesen, Dashboard, Chart, Aufzeichnung, moneo, OPC UA, Wert, Einheit
- „Hinweise …“ öffnet ein eigenes Fenster im ifm-Stil (dunkel, orange Kopfzeile, Überschriften, Aufzählungen) statt der Windows-Meldung. Darunter stehen automatisch die Beschreibungen aller Spalten, Felder und Knöpfe der Seite
- Werteliste: ausführliche Hinweise – was Lesen, Dashboard und Chart bewirken, Chart im Detail (Zeitfenster, 120 Punkte, Mittelwert mit Min/Max-Band, nur im RAM) und dass ein Klick auf den Spaltenkopf alle sichtbaren Werte der Spalte umschaltet

## Version 2.2

- Werteliste (① und Wizard): Lesen, Dashboard, Chart, Aufzeichnung, moneo und OPC UA zeigen echte Checkboxen – orange mit Haken = an, leer = aus, orange umrandet = „auto“ (wird gelesen, weil eine Ausgabe oder Funktion den Wert verwendet). Klick auf die Checkbox schaltet wie bisher
- Seiten zusammenstellen: Änderungen in den Eigenschaften gelten sofort, der Knopf „Übernehmen“ entfällt. Ungültige Eingaben (z. B. keine Zahl, Pfad vergeben) stehen rot unter den Feldern und werden nicht übernommen

## Version 2.1

- Seiten zusammenstellen (Dashboard, auch im Wizard): Ziehen und Ablegen überarbeitet – orange Linie zeigt die Einfügeposition (davor/dahinter), oranger Rahmen „hinein“ (Abschnitt, Seite, Mehrfach-Chart/Tabelle); Schild mit dem gezogenen Wert an der Maus; Text unter dem Baum sagt, was passiert; Rollen am Rand; Esc bricht ab; mehrere Werte, Abschnitte und Seiten gleich bedienbar
- Live-Vorschau unter dem Seitenbaum: gewählter Wert so, wie er im Dashboard aussieht – alle 14 Anzeige- und Bedienelemente; Änderungen in den Eigenschaften sofort sichtbar; Seite/Abschnitt als Miniatur der ganzen Seite
- Disclaimer beim ersten Start jeder Version, im Menü „?“ und als erstes Kapitel im Handbuch
- Flaggen DE / EN oben rechts zum Umschalten der Sprache

## Version 2.0

Version 2.0 fasst die Entwicklung seit 1.15 zusammen (Neuerungen siehe 1.15.10) und wurde vollständig geprüft: Code, Handbuch, Tooltips und Übersetzungen.
- Neues Kapitel „In to Out“ mit Beispielen (vorher Anhang beim Stufenschalter); Tooltip „+ In to Out“ führt dorthin
- Kapitel „Auf AL15 übertragen“: Abschnitt „Editor und Dashboard im Browser öffnen“ (Hostname, Rückfall auf IP)
- In to Out digital: Wert ist jetzt true/false (vorher 1/0) – im Dashboard als LED EIN/AUS, in OPC UA als Boolean
- Handbuch: Befehle nennen den richtigen Dateinamen (AL15FlowBuilder_2_0.py statt mit Punkten)
- Selbsttest: veraltete Erwartungen angepasst (Dezimalkomma im Dashboard, Chart-Verdichtung je Pixel, Seiten-Vorgabe „aus“ seit 1.15.3); Chart-Prüfung war zeitabhängig und schlug zufällig fehl. Alle Stufen laufen fehlerfrei
- Prüfung: keine undefinierten Namen, alle Tooltips gehören zu vorhandenen Feldern und Kapiteln, alle Texte und Handbuchkapitel auf Deutsch und Englisch
- Als EXE (AL15FlowBuilder_2_0.exe, ohne Python-Installation): IODD-Cache im Benutzerordner %APPDATA%\AL15FlowBuilder\iodd_cache; ein Ordner iodd_cache neben der EXE wird zusätzlich durchsucht

## Version 1.15.10

- Auf AL15 übertragen: nach erfolgreicher Übertragung fragt der Builder, ob der Node-RED-Editor, das Dashboard oder beide im Browser geöffnet werden sollen
- Geöffnet wird über den Hostnamen des AL15: Name aus der Verbindungsleiste, sonst aus dem AL15 gelesen bzw. per Namensauflösung der IP (auch <name>.local). Ist kein Name auf dem PC auflösbar, wird die IP verwendet und darauf hingewiesen
- „Dashboard“ erscheint nur, wenn ein Dashboard 2.0 mit übertragen wurde (Pfad aus ui-base, z. B. /dashboard)
- Fenster „Auf AL15 übertragen“: neuer Knopf „Dashboard und Node-RED öffnen“ – öffnet jederzeit (auch ohne Übertragung) Editor und Dashboard im Browser über den Hostnamen
- Logik ⑤: neuer Baustein „+ In to Out“ – digital: bis zu 6 Eingänge (DI, DO, Logikwerte), je Eingang NICHT, dazwischen wählbar OR, OR(, AND, AND(, XOR, XOR(, ) OR, ) AND, ) XOR (von links nach rechts wie AWL) direkt auf DO, pdout oder Parameter; analog: Zahlenwert linear skaliert (In min…max → Out min…max, begrenzt, gerundet) auf pdout oder Parameter, z. B. Füllstand → LED-Streifen. Knöpfe „In-Grenzen aus IODD“ und „Out-Grenzen aus IODD“, Vorschläge (0…100 %, 4…20 mA, 0…10 V, LED 0…10, invertiert), alles änderbar. Der Wert steht als Logic.<Name> überall zur Verfügung (Quellen, Dashboard, Seite /logic, Aufzeichnung, moneo, OPC UA)

## Version 1.15.9

- Dashboard-Seiten zusammenstellen: Fenster etwas niedriger, damit „Schließen“ auch mit Windows-Taskleiste im Bild ist
- Prozessdaten lesen: Auswahl heißt nur noch „Roh (pdin)“ bzw. „Alle interpretiert“; beide Modi sind gleichwertig, Vorgabe ist interpretiert (keine Empfehlung mehr für roh)
- Auf AL15 übertragen: neuer Knopf „Stand in Node-RED“ – zeigt ohne Übertragung, welche Flows und Dashboard-Seiten Node-RED gerade aktiv hat, und warnt bei alten Namen

## Version 1.15.8

- Werteliste ① und Wizard: Dashboard und Chart zeigen ☑ nur noch, wenn der Wert auch gelesen wird (vorher stand bei Prozessdaten ☑ als Vorgabe, auch wenn der Wert gar nicht gelesen wurde). Ein Klick auf Dashboard oder Chart bei einem nicht gelesenen Wert schaltet „Lesen“ mit ein
- Dashboard-Seiten zusammenstellen: die Leiste mit „Schließen“ ist immer sichtbar; die Eigenschaften haben bei Bedarf einen eigenen Scrollbalken (vorher bei markiertem Wert auf kleinen Bildschirmen oder mit Windows-Skalierung aus dem Fenster geschoben)
- Auf AL15 übertragen: danach liest der Builder zur Kontrolle aus Node-RED zurück, welche Flows und Dashboard-Seiten dort jetzt sind, und warnt bei fehlenden Flows oder alten Namen („Dashboard 2.0 – …“). Hinweis: Editor und Dashboard im Browser neu laden – ein vorher geöffneter Editor zeigt sonst den alten Stand, und „Deploy“ dort überschreibt die Übertragung

## Version 1.15.7

- Namen ohne „Dashboard 2.0 –“: auch die Kommentare im Flow heißen „System- und Portübersicht“ (EN „System and port overview“), „Portseiten (Prozessdaten)“, „Parameterseiten“ usw.
- Wizard und Leiste unten: „Auf AL15 übertragen …“ öffnet nicht mehr zusätzlich das Fenster „Flows exportieren“ im Hintergrund; es werden alle Flows übertragen
- Dashboard: die Karten passen ihre Höhe automatisch dem Inhalt an. Vorher hatten sie eine feste Höhe; auf Tablet/Handy oder mit vielen Werten waren sie zu niedrig (Scrollbalken in der Karte bzw. abgeschnitten), am PC teils mit viel Leerraum

## Version 1.15.6

- Nach „gettree laden“ erscheint zuerst „Prozessdaten lesen“; der Wizard öffnet erst, wenn dieses Fenster übernommen oder geschlossen ist (vorher lag der Wizard vorn, war aber durch das Fenster im Hintergrund gesperrt)
- Wizard-Schritt „Parameter“: Filterleiste wie im Reiter ② (Port, Art, Sektion, Funktion, Datentyp, Einheit, „nur ausgewählte“, „Filter zurücksetzen“)
- Werteliste ① und Wizard „Werte“: auch Parameter sind für Dashboard und Chart wählbar. Gewählte Parameter werden im gemeinsamen Takt (mindestens 1 s) gelesen und auf der Portseite /port<n> angezeigt (Gruppe „Parameter“, mit Verlauf bei „Chart“)
- Seiten-Editor: IODD-Parameter stehen in der Werteliste und können auf freien Seiten angezeigt werden (werden dann ebenfalls zyklisch gelesen)
- Digital I/O: an Ports ohne IO-Link-Gerät (Portmodus deaktiviert oder IO-Link ohne Gerät) sind DI4 und DO4 wählbar. Passt der Portmodus nicht, steht das in der Liste und in der Prüfliste; im Wizard-Schritt „Prüfliste und Übertragen“ setzt „Portmodus am AL15 setzen …“ den Modus nach Rückfrage
- Seiten-Editor: mehrere markierte Werte mit Anzeige „Tabelle“ und „Übernehmen“ ergeben eine Tabelle mit einer Zeile je Wert (statt einzelner Tabellen-Elemente)

## Version 1.15.5

- Nach „gettree laden“ erscheint kein Fenster „Projekt speichern“ mehr (der Wizard las dafür unnötig den kompletten Gerätesatz vom Master)
- Prozessdaten lesen: Vorgabe „interpretiert“ für alle Ports
- Werteliste ①, Listen ① und ②: Klick auf den Spaltenkopf (Lesen, Dashboard, Chart, ✓ …) schaltet die Spalte für alle sichtbaren Zeilen
- Wizard: neuer Schritt „Parameter“ nach „Werte“; nach „+ ComputeBox“, „+ LogicBox“ usw. geht es zurück in den Wizard, die angelegten Funktionen werden mit Typ angezeigt; Schritt „Takt“ ohne „Last berechnen“
- ② heißt „Parameter“; der Expertenmodus entfällt – alle Reiter sind immer sichtbar
- Prüfliste: Ports ohne angeschlossenes Gerät erscheinen nicht mehr
- Reiterleiste bricht auf schmalen Bildschirmen in zwei Zeilen um (Wizard und Prüfliste bleiben sichtbar)
- Mehrfach-Chart: „+ markierte“ funktioniert auch direkt nach dem Umstellen der Anzeige; Hinweis, wenn in „Werte“ nichts markiert ist
- Werteliste ①: auch Logik-Ergebnisse sind für Dashboard und Chart wählbar (Seite /logic: ausblenden bzw. Verlauf in der Karte)
- Korrektur: war nur „Logik“, „Performance“ oder „Parameterseite“ angehakt (ohne weitere Standardseite), entstand die Seite nicht

## Version 1.15.4

- Auf AL15 übertragen: Erfolg wird im Fenster angezeigt (grün, ✓) und als Hinweisfenster; das Fenster bleibt offen („Schließen“)
- Flow und Dashboard-Seite /system heißen „System- und Portübersicht“ (EN „System and port overview“)
- Dashboard: keine doppelten Seiten mehr – hat eine freie Seite (z. B. aus „Vorlage je Port“) denselben Namen wie eine Standardseite, entfällt die Standardseite
- Vorlage je Port legt die Rohwerte pdin, iqin und pdout nicht mehr an (manuell weiter möglich)
- Seiten zusammenstellen: mehrere Werte markieren (Strg/Umschalt) und die Anzeige für alle setzen; Löschen gilt für alle markierten

## Version 1.15.3

- Auf AL15 übertragen: keine eigene Anmeldung mehr – Benutzer und Passwort kommen aus der Verbindungsleiste (leer = AL15_HTTP_USER / AL15_HTTP_PASSWORD); Knöpfe bleiben bei langen Meldungen sichtbar
- Korrektur: ① „Takt [ms]“ sprang nach der Auswahl auf 200 ms zurück
- Mehrfach-Chart: Werte mit Anzeige „Mehrfach-Chart“ werden zu einem Chart zusammengefasst – gleiche „Mehrfach-Chart Nr.“ (1–8) auf einer Seite, „automatisch“ je Abschnitt
- ⑥ Dashboard: alle Seiten standardmäßig abgewählt; Seite Digital I/O entfernt (auch in der Vorlage); Seite /system heißt „Systemübersicht“

## Version 1.15.2

- Auf AL15 übertragen: Protokoll wählbar – automatisch (erst https, dann http), https oder http – und Port; wird gemerkt. Bisher fest http, dadurch „nicht erreichbar“, wenn Node-RED auf dem AL15 mit https läuft
- Zertifikat von Node-RED wird wie in der Verbindungsleiste geprüft („Zertifikat nicht prüfen“); verständliche Meldungen bei falschem Protokoll oder nicht vertrauenswürdigem Zertifikat

## Version 1.15.1

- Korrektur: „Auf AL15 übertragen …“ im Fenster „Flows exportieren“ meldete „Kein Flow ausgewählt“, obwohl Flows angehakt waren (Auswahl wird seit 1.12.1 als ☑ angezeigt)

## Version 1.15.0

- Auf AL15 übertragen: Zugangsdaten AL15_HTTP_USER / AL15_HTTP_PASSWORD (und bei Aufzeichnung AL15_FTP_USER / AL15_FTP_PASS) werden auf Wunsch als globale Umgebungsvariablen in Node-RED hinterlegt, Passwörter als verschlüsseltes Credential; geprüft mit Node-RED 4.1 und 5.0
- Ohne Oberfläche: --build erzeugt die Flows aus der kompletten Konfiguration (gleiches Ergebnis wie die Oberfläche); neues Kapitel
- Einstellungsregister BUILD_SETTINGS, build_from_config, temporary_settings
- Auswahl wird in gettree-Reihenfolge erzeugt (reproduzierbare Exporte)
- Verbindung zum AL15 im lokalen Netz immer ohne Proxy (Firmen-PCs mit Proxy-Einstellung)
- Fehlerprotokoll al159x_error.log im Benutzerordner; Handbuch: Dateien, Fehlersuche, Startoptionen aktualisiert

## Version 1.14.0

- Aufbau: Die über die Versionen gewachsenen Wrapper-Ketten sind aufgelöst. Funktionen wie build_project (38 Schichten), _v55_build_tabs (20), load_config/save_config, parse_tree, v513_profile und die Methoden von FlowProject/IoTCoreClient werden an einer Stelle mit compose_layers() aus Basis und benannten Schichten zusammengesetzt; kein globaler Name wird mehr Schicht für Schicht neu gebunden
- Jede Schicht hat einen eindeutigen Namen (z. B. _build_project__v518) – Fehlermeldungen zeigen damit, welche Version betroffen ist
- Vollständig ersetzte Methoden (FlowProject._auth, add_credentials, summary) stehen jetzt direkt in der Klasse; nicht erreichbare Altfassungen entfernt
- Selbsttest: 59 unabhängige Stufen statt einer 58-fachen Kette; ein Fehler bricht die übrigen Stufen nicht mehr ab; Zusammenfassung am Ende; --selftest <Filter> startet einzelne Stufen
- Erzeugte Flows unverändert

## Version 1.13.0

- Sicherheit: Das FTP-Passwort der Aufzeichnung kommt nur noch aus der Umgebungsvariablen AL15_FTP_PASS und steht nicht mehr im Flow (AL15-AR-SEC-001); die Exportprüfung erkennt es zusätzlich
- Sicherheit: Node-RED-Admin-API mit einstellbarer Zertifikatsprüfung (https); Hinweis auf unverschlüsselte Anmeldung über http und auf Zugangsdaten, die nicht in der Sicherung enthalten sind
- Konfiguration im Benutzerordner (Windows %APPDATA%\AL15FlowBuilder, sonst ~/.config/al15flowbuilder); eine vorhandene al15builder.json neben dem Programm wird weiter benutzt (portabel); Speichern atomar, defekte Datei wird als .defekt aufgehoben
- Diagnose: Start mit --debug oder AL15_DEBUG=1 schreibt al15builder.log; bisher verschluckte Fehler werden dort protokolliert
- IODDfinder: Geräte-ID wird exakt verglichen
- Gerätesatz lesen im Hintergrund ohne Austausch globaler Funktionen (thread-sicher)
- Aufgeräumt: rund 1.950 Zeilen nicht erreichbarer Code und doppelte Imports entfernt; eine Versionsangabe

## Version 1.12.26

- Neu: Auswahl „Flows exportieren“ (Datei) oder „Auf AL15 übertragen …“ – direkt in Node-RED auf dem AL15 (Admin-API, Port 1880), aus der Leiste unten, dem Fenster „Flows exportieren“ und dem Wizard
- Beim Übertragen wird vorher alles in Node-RED gelöscht (Flows, Subflows, Konfigurations-Nodes, Dashboard 2.0); nur die globalen Umgebungsvariablen bleiben; Rückfrage mit den betroffenen Flows
- Automatische Sicherung der Flows des AL15 nach Downloads vor jeder Übertragung
- Verbindung prüfen: Node-RED-Version (geprüft 4 und 5), Paletten, fehlende Node-Typen; Anmeldung am Editor nur bei Bedarf, nicht gespeichert
- Node-RED nicht erreichbar: Start über den IoT-Core (Eintrag status/start aus dem gettree)
- „Was fehlt noch?“ heißt jetzt „Prüfliste“; Wizard-Schritt „Prüfliste und Übertragen“
- Neues Kapitel „Auf AL15 übertragen“

## Version 1.12.25

- Dashboard: Seitenfunktionen senden nur bei Änderung
- Nur angesehene Seiten werden in jedem Takt berechnet (Seitenaufrufe über ui-event in global.AL15.dash.open); andere alle 10 s, Seiten mit Chart tasten weiter ab
- Dashboard und pdout-Istwerte höchstens alle 200 ms, auch bei kürzerem gemeinsamem Takt
- Neues Kapitel „Dashboard: Last auf dem AL15“

## Version 1.12.24

- Gemeinsamer Takt zusätzlich 50, 100 und 150 ms; gilt auch für Berechnungen und Digital I/O (vorher mindestens 0,2 s)
- „Was fehlt noch?“ weist bei Takten unter 200 ms auf die höhere Last hin

## Version 1.12.23

- Ein gemeinsamer Takt für alles Zyklische (Prozessdaten, Digital I/O, pdout-Istwerte, Dashboard, Berechnungen, Logik, Aufzeichnung, OPC UA), einstellbar nur in ① „Takt [ms]“ und im Wizard
- Entfernt: Takt je Datenpunkt, Standard-Takt, Takte je Rohdaten-Port, Digital-I/O-Takt, Intervall in ④/⑤, Aktualisierung in ⑥, Aufzeichnungsintervall in ⑦, Schreibtakt in ⑨
- Watchdog-Intervall und Upload-Intervall der Aufzeichnung bleiben eigene Einstellungen

## Version 1.12.22

- ① Werte: gemeinsame Werteliste mit Spalten Lesen, Takt, Dashboard, Chart, Aufzeichnung, moneo, OPC UA; die Listen in ⑥–⑨ sind ausgeblendet
- Digital I/O: kein Reiter ③ mehr; Signale nach Portkonfiguration (Port-Modus, Pin 2) in ①, Übernahme aus älteren Projekten
- Werte freier Dashboard-Seiten werden automatisch gelesen
- Wizard (9 Schritte), öffnet nach jedem erfolgreichen gettree; Hinweis bei fehlender IODD; „Abbrechen“ stellt den alten Stand her
- „Was fehlt noch?“ in der Reiterleiste; Einfach-/Expertenmodus

## Version 1.12.21

- Freie Seiten: Bedienelemente Schalter, Taster (EIN für einstellbare Zeit), Eingabe, Auswahl, Schieber für pdout-Werte und Digital-Ausgänge – über die vorhandenen Schreibbausteine und den IoT-Core-Bus
- Neue Anzeigen: Mehrfach-Chart, Tabelle, Statistik (min / Ø / max)
- pdout-Werte mit Bedienelement werden beim Export automatisch ausgewählt
- „Vorlage je Port“ legt pdout und DO als Bedienelement an

## Version 1.12.20

- Seiten-Editor: „Chart-Zeit [min]“ und „Chart-Größe“ (klein/groß) je Wert; großer Chart über die ganze Breite
- Löschen im Seiten-Editor ohne Rückfrage
- „Vorlage je Port“: Ports (und Digital I/O, Berechnungen, Logik) ankreuzen, je Eintrag eine Seite
- ③ Digital I/O: Vorgabe aus, kein Port gewählt
- Übersicht (/system) und Performance sind wieder abwählbare Standardseiten

## Version 1.12.19

- Dashboard: Übersicht (/system) und Performance sind feste Seiten
- Parameter auf einer Seite /param, je Port ein Abschnitt (ersetzt /port<n>-param)
- Freie Seiten: Editor „Seiten zusammenstellen …“ im Reiter ⑥ mit Seitenbaum, Drag & Drop, Vorlage je Port
- Anzeigearten: Kachel, Kachel mit Chart, Balken, Rundinstrument, LED / Ampel, Statustext; Grenzwerte Warnung/Alarm; Min/Max und Texte aus der IODD

## Version 1.12.18

- Reiter ⑥ Dashboard: neue Liste „Werte – Anzeige und Chart“ mit allen Prozesswerten, pdout-Istwerten, Digital I/O und Berechnungen; Anzeige standardmäßig für alle an
- Abgewählte Werte erscheinen nicht auf /port<n>, /dio, /calc; global.AL15 wird unverändert im Takt geschrieben
- Chart je Wert: Verlauf direkt neben dem Wert, Zeitfenster 1 min … 1 h, Mittelwert mit Min/Max-Band, EIN/AUS als Stufe

## Version 1.12.17

- OPC UA EngineeringUnits: Flow prüft die NodeSet-Datei, sobald der AL15 online ist; fehlt sie, wird sie geschrieben und per loadAddressSpace geladen, ist sie abweichend, wird sie überschrieben (Neustart von Node-RED nötig)

## Version 1.12.16

- OPC UA: Clients nur lesend (Korrektur 1.12.15), echter StatusCode und SourceTimestamp je Wert
- OPC UA: Option „EngineeringUnits (Test, NodeSet)“ – Einheiten (UNECE) und Messbereich über eine erzeugte NodeSet-Datei, Fallback ohne Datei
- Tooltips und Handbuch zum Umfang „in ①–⑤ definiert / alle Werte“; fehlende Tooltips ergänzt (⑨, Logik-Intervall, Global-Pfad)

## Version 1.12.15

- Neu: Reiter ⑨ OPC UA – Node-RED als OPC-UA-Server (node-red-contrib-opcua), Aufbau wie Beispiel-Flow 0.2.355
- Auswahl mit Filtern; ohne Auswahl Umfang „in ①–⑤ definiert“ oder „alle Werte“
- Adressraum nach Funktion (Master, Devices, ProcessData, Outputs, DigitalIO, Parameters, Calculated, Logic, Diagnostics), Datentyp je Variable, optional <Name>_Good
- Nur lesend; Vorgabe mit Benutzer und verschlüsselten Endpoints; Benutzerdatei wird nicht von den Flows geschrieben

## Version 1.12.14

- Neue Dashboard-Seite Logik (/logic): alle Logikbausteine als Karten, nur Anzeige; Grenzwerte im Flow anpassen
- Reiter ⑤ Logik: Intervall [s] einstellbar wie bei Berechnungen
- Flow-Namen ohne Gerätetyp (AL1590 …)
- Watchdog „nur beim Hochlauf“: kein zyklischer Inject mehr; Abfrage nur, bis Master online und Ports bereit sind; Neustart bei abgelehntem Schreiben über Link

## Version 1.12.13

- Korrektur: bei Flow-Aufteilung „je Funktion“ lag der link in „Logik -> pdout“ im Flow „Parameter (alle Ports)“ und war in Node-RED nicht verbunden; link in steht jetzt immer im Flow seines Schreibbausteins
- Logik (Ausgang, Stufenschalter) kann auch azyklische Parameter schreiben: eigener link in „Logik -> Parameter“ zum Parameter-Schreibbaustein
- Prüfung nach dem Erzeugen erkennt Verbindungen über Flow-Grenzen

## Version 1.12.12

- Logik → pdout: unbenutzte link in „Logik -> pdout“ in Port-Flows ohne Logikziel entfernt (erschienen in Node-RED als nicht verbunden)
- Stufenschalter und Ausgang senden erst, wenn der Ziel-Port bereit ist, und erneut nach Master-Neustart/neuem Gerät (vorher ging der erste Wert verloren, wenn pdout noch nicht initialisiert war)
- Prüfung aller Verbindungen Logik → Schreibbaustein nach dem Erzeugen, Befunde im Meldungsbereich

## Version 1.12.11

- Korrektur: Doppelklick im Parametersatz und Gerätesatz – das Eingabefenster schloss sich sofort wieder (gleicher Titel wie das Elternfenster); Werte lassen sich wieder ändern
- Parametersatz als BETA gekennzeichnet (Titel, Hinweis im Fenster, Handbuch); Doppelklick auf nur lesbare Parameter zeigt einen Hinweis

## Version 1.12.10

- Reiter zeigen die Nummern ① bis ⑧ wie im Handbuch, z. B. "① Zyklisch · 15", "⑧ moneo · aus"

## Version 1.12.9

- Korrektur: Handbuch aus dem Fenster "Zugangsdaten in Node-RED eintragen" schloss sich sofort wieder; öffnet jetzt im Vordergrund beim Kapitel Sicherheit (gilt für alle Dialoge)
- Projekt speichern: Knopf "Ohne Gerätesatz speichern" entfernt, das Fenster zeigt nur den Fortschritt
- Handbuch (Bedienung, Einstellungen, Takte, Sicherheit, Gerätesatz, Architektur, KI-Leitfaden) und ARCHITECTURE_GUIDE auf Stand 1.12.9

## Version 1.12.8

- Nach "Flows exportieren": Fenster mit den Schritten zum Eintragen von AL15_HTTP_USER / AL15_HTTP_PASSWORD in Node-RED (Global Environment Variables, Typ Credential), Namen per Knopf kopierbar; Hinweise im Flow und Handbuch angepasst
- IODDfinder: Grund eines fehlgeschlagenen Abrufs im Meldungsbereich (HTTP-Code, Zertifikat, Verbindung, nichts gefunden), mehrere Abfragevarianten; Knopf "IODDs vom IODDfinder laden …"
- Azyklisch: Port "(alle)" mit Port-Spalte, Filter und "Sichtbare wählen" über alle Ports
- Projekt speichern / Beenden: Gerätesatz wird im Hintergrund gelesen, Fortschrittsfenster mit "Ohne Gerätesatz speichern"

## Version 1.12.7

- Neuer Abschnitt "Verbindung Node-RED → AL15" im Fenster "Einstellungen für Flows" (statt "Zugangsdaten"): mit Zugangsdaten / mit Zugangsdaten + TLS / ohne Zugangsdaten (HTTP-Server 0)
- HTTP-Server 0/1 werden nach dem Laden des gettree automatisch im Hintergrund gelesen, Ergebnis im Meldungsbereich
- Fenster "Flows exportieren": derselbe Bereich oben; Fehler beim Anzeigen erscheinen im Meldungsbereich

## Version 1.12.6 (2)

- HTTP-Server 0/1 werden beim Export geprüft (Status, Port, erlaubte Dienste, TLS) und als Hinweis gezeigt
- Fenster "Flows exportieren": Kontrollkästchen "TLS-Verschlüsselung einpflegen" und "Ohne Zugangsdaten über HTTP-Server 0" (nur wenn Server 0 alle Dienste erlaubt)

## Version 1.12.6

- Korrektur: Watchdog-Modus „nur beim Hochlauf“ wurde beim Export immer auf „zyklisch“ gesetzt (Überschreibung aus 5.6); der gewählte Modus steht jetzt im Flow
- Regel: mit Dashboard wird der Watchdog immer zyklisch erzeugt (Hinweis in den Meldungen)
- Selbsttest prüft den Watchdog-Modus am erzeugten Flow und führt den Hochlauf-Ablauf in Node.js aus

## Version 1.12.5

- Korrektur: Watchdog-Modus fehlte im Fenster "Einstellungen für Flows" und wurde beim Start auf "zyklisch" gesetzt
- Korrektur: Sprache der Oberfläche bleibt nach dem Neustart erhalten (wird beim Umschalten gespeichert)

## Version 1.12.4

- Watchdog-Modus im Fenster "Einstellungen für Flows": nur beim Hochlauf (Vorgabe) oder zyklisch, mit Beschreibung und Tooltip
- Korrektur: Projekt speichern ohne Verbindung zum Master hing minutenlang (Gerätesatz wurde trotzdem gelesen); jetzt kurze Erreichbarkeitsprüfung, offline bleibt der vorhandene Gerätesatz im Projekt

## Version 1.12.3

- Korrektur: Oberfläche "zitterte" beim Überfahren von Feldern, Eingaben gingen verloren (Tooltip-Fenster war modal)
- Tooltips erscheinen nach 600 ms, nehmen keinen Fokus und verschwinden bei Klick oder Tastendruck
- Anzeigen (Gerätestatus, Zusammenfassung, gesperrte Felder) werden nur noch bei Änderung neu gezeichnet
- Knopf "Einstellungen speichern" in der Leiste "Flows erzeugen", "Übernehmen + speichern" im Fenster "Einstellungen für Flows"

## Version 1.12.2

- Tooltips an Feldern und Knöpfen mit einem Satz und Verweis auf das Handbuch-Kapitel (auch in Dialogen)
- Digital I/O: "Digital I/O erzeugen", "Abfrage alle [s]"; Ports und Takt grau, solange aus
- moneo: "Azyklische Parameter mitliefern", "Status von Master und Ports mitliefern" – wirken nur ohne eigene Auswahl und sind dann grau; Name/Topologie/Port grau, solange aus
- Korrektur: Projekt speichern/öffnen nach Sprachwechsel

## Version 1.12.1

- Reiterleiste mit drei Gruppenrahmen: Daten (Zyklisch, Azyklisch, Digital I/O), Funktionen, Ausgabe; Stand im Zusatz
- Menü Projekt (öffnen/speichern/speichern unter, Einstellungen für Flows, Vorschau, Export), Gerät in Abschnitten, Extras mit Programmeinstellungen, ? mit Über; Strg+O/S/E, F5
- Titelleiste mit Projektname und *, Rückfrage beim Schließen
- Leiste unten "Flows erzeugen" einzeilig, Einstellungen im Fenster "Einstellungen für Flows"
- Auswahlspalte als Kontrollkästchen ☐/☑, Checkbox-Rahmen kontrastreicher, Auswahlleisten über der Tabelle
- Korrektur 1.12: Zähler der Reiter (fand den Dashboard-Hinweistext), Gerätestatus kurz mit Fehler als Tooltip, Leerzeichen nach ":" in Meldungen

## Version 1.12

- Menü "Gerät / Extras / ?": Werkzeuge, Sprache und Handbuch aus der Verbindungsleiste ins Menü
- Korrektur 1.11.1: Knöpfe der zweiten Verbindungszeile waren ohne Funktion (Befehl beim Umsetzen gelöscht)
- Gerätestatus rechts in der Verbindungsleiste: Gerät, Firmware, Ports, online/offline
- Reiter gruppiert (DATEN, FUNKTIONEN, AUSGABE) mit Status in der Beschriftung statt ①–⑧
- Meldungsbereich über der Export-Leiste statt Hinweis-/Fehler-Popups im Hauptfenster

## Version 1.11.1

- Verbindungsleiste zweizeilig: Prozessdaten lesen …, IODDs, Parametersatz …, Gerätesatz … und Handbuch stehen in einer eigenen Zeile unter IP / User / Passwort und werden nicht mehr rechts abgeschnitten

## Version 1.11

- AL15-AR-SEC-001: HTTP-Zugangsdaten nur noch aus den Umgebungsvariablen AL15_HTTP_USER / AL15_HTTP_PASSWORD
- Subflow "AL15 HTTP" als einzige Stelle, die die Zugangsdaten liest; alle http requests der Flows laufen darüber
- Flow "Zugangsdaten" ersetzt durch "Runtime-Konfiguration" (Selbsttest beim Deploy, Inhalte nie sichtbar)
- IoT-Core-Bus speichert keine Zugangsdaten mehr im Flow-Context; Fehlerpfad ohne auth
- Export-Prüfung auf Zugangsdaten; Builder-Konfiguration ohne Benutzer, nur Identifier
- Auswahl "Zugangsdaten: im Request / zentral (global)" entfällt

## Version 1.10.2

- ⑦ Aufzeichnung / ⑧ moneo: Knopfleiste „Sichtbare wählen …“ bleibt sichtbar, Hinweistext hinter „Hinweise …“
- Popup-Fenster öffnen nur einmal: Dialoge sind modal, ein zweites Fenster mit gleichem Titel wird nicht geöffnet (Handbuch ausgenommen)

## Version 1.10.1

- ⑦ Aufzeichnung und ⑧ moneo: Filter wie in ① / ② – Port, Art, Sektion, Funktion, Datentyp, Einheit, Suche, „nur ausgewählte“, „Filter zurücksetzen“

## Version 1.10

- Neu: moneo-Anbindung (Reiter ⑧) – Node-RED antwortet dem IoT-Core-Agent von moneo wie ein IoT-Core-Gerät (TCP 4711), moneo spricht nur noch mit Node-RED
- Alle Werte aus global.AL15 (Prozesswerte, pdout-Istwerte, Digital I/O, Parameter, Berechnungen, Logik, Status), je Messpunkt value/unit/timestamp
- Ungültige Werte mit code 503, getdatamulti nur für angefragte Adressen, robuster TCP-Empfang, Diagnose global.AL15.moneo und Zeile auf /performance

## Version 1.9.3

- Export-Leiste (mit "Komplette Konfiguration speichern/öffnen") ist unten verankert und bleibt auch bei kleinem Fenster oder hoher Windows-Skalierung sichtbar

## Version 1.9.2

- Performance-Seite: Schiebeschalter "Performance testen" – nach Deploy aus, keine Last; ein = Messung sofort, Zähler neu; Zustand global.AL15.sys.enabled
- Stufenschalter: Filterfunktion für Quelle und Ziel 1…4 (wie in allen anderen Bausteinen)

## Version 1.9.1

- "Komplette Konfiguration speichern/öffnen" enthält jetzt den kompletten Parametersatz des Geräts (Gerätesatz), offline wieder aufrufbar
- Zusätzlich in der Konfiguration: Vendor/Device ID je Port, Flow-Aufteilung, IoT-Core-Bus

## Version 1.9

- Neu: Gerätesatz – kompletten Parametersatz des AL15 sichern (Master-Einstellungen, Port-Konfiguration, Geräteparameter aller Ports), offline öffnen und bearbeiten, vergleichen, zurückschreiben
- Zurückschreiben mit Kennungsprüfung je Port, Master nur auf ausdrücklichen Wunsch, Protokoll in Downloads
- Port aus dem Gerätesatz als Einzel-Parametersatz speichern (für Schreiben auf einen anderen Port)

## Version 1.8

- Aufzeichnung: Auswahl Linux/Windows (Temp-Pfad, Quoting, kein rm unter cmd.exe), SFTP-Hostkey SHA256, Inject "Verbindung testen"
- Parametersatz: kompletten Satz eines Ports lesen, speichern, offline öffnen/bearbeiten, vergleichen, zurückschreiben (Kennungsprüfung, ParamDownloadStore)
- Flanke: Haltezeit und Zähler; Handbuch zu Grenzen der Flankenerkennung in Node-RED
- Neu: Stufenschalter mit Schaltpunkt-Hysterese, OL/UL/NoData/ungültig, bis zu 4 Ziele mit semantischen Werten
- Neu: Performance-Seite /performance (1 exec, Event-Loop, Poll, Bus, Aufzeichnung, Ampel) und geplante Last im Export
- Handbuch: Abnahme am Gerät, Parametersatz, Flanke, Stufenschalter, Performance, Aufzeichnung unter Windows

## Version 1.7

- Zusammengeführt: IODD-Interpretation / Rohmodus (1.5) und Aufzeichnung (Reiter ⑦)
- Aufzeichnung: Upload-Intervall 1 min neu
- Aufzeichnung: automatischer Upload über Upload-Scheduler statt crontab (Upload wurde nicht ausgelöst)
- Aufzeichnung: Takt der Roh-Ports (pdin) wird ebenfalls auf das Aufzeichnungsintervall verkürzt
- FTP-Benutzer und FTP-Passwort im Reiter ⑦ (Umgebungsvariablen haben Vorrang, Passwort wird nicht gespeichert)

## Version 1.6

- Beschreibungen in den Flows Logik, Ausgänge und Berechnungen wieder eingebaut (Stand V5.9, erweitert)
- Kommentar-Node je Flow und Info-Feld je Function-Node, Deutsch/Englisch nach Flow-Sprache
- Quellen mit vollständigem Pfad, Einheit, Bereich und Rohmodus-Hinweis; Ausgänge mit Zielgrenzen und nothing

## Version 1.5

- Fenster "Prozessdaten lesen" nach dem Laden: Vorgabe Roh (pdin) wo möglich, automatische Prüfung je Port
- Takt alle Ports als Vorgabe, eigener Takt je Port, getdatamulti automatisch nach Takt aufgeteilt
- Rohmodus-Knöpfe aus dem Fenster "IODDs" entfernt; Knopf "Prozessdaten lesen …" in der Verbindungsleiste

## Version 1.4

- Rohdaten-Modus je Port: Poll-Klasse liest nur pdin, Decoder in Node-RED (Bitlage aus IODD, Skalierung aus gettree)
- Prüfung gegen den Master vor dem Einschalten, Auswahl der ProcessData-Variante nach pdin-Länge

## Version 1.3

- IODD per REST auf den AL15 übertragen (/ioddmanager/copy_iodd), Knopf "Auf AL15 übertragen"
- Nach der Übertragung gettree neu lesen und "IODD im Master" aktualisieren

## Version 1.2.1

- IODD-Fenster: "Datei wählen" und "IODDfinder öffnen" wirken ohne markierte Zeile auf den ersten Port ohne IODD; Doppelklick auf eine Zeile wählt eine Datei

## Version 1.2

- IODD-Beschaffung: Vendor/Device ID je Port, Suche lokal, IODDfinder, Browser mit Download-Überwachung
- Prüfung jeder IODD über DeviceIdentity, IODD-Cache neben dem Programm
- Anzeige, ob der Master die IODD kennt; Bereitstellung für den Upload über die AL15-Web-Oberfläche

## Version 1.1

- Echtdaten-Test mit AL1591 (VVB306, DP2200)
- Sonderwerte NoData/OL/UL werden erkannt: value null, quality bad, Text im Dashboard
- Werteliste + Wertebereich: Prüfung, Default, Dashboard und Bereichsanzeige als Zahl mit Bereich

## Version 1.0

- Erste freigegebene Version: Poll-Klassen, IoT-Core-Bus, Digital I/O, Berechnungen, Logik, Dashboard 2.0
- Export je Flow nach Downloads, Konfiguration speichern/öffnen
- Integriertes Handbuch Deutsch/Englisch mit HTML- und PDF-Export
- Architekturentscheidungen, Designphilosophie und ARCHITECTURE_GUIDE für Entwickler und KI
