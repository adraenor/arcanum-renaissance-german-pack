# Arcanum Renaissance auf Deutsch

Das Sprachpaket für die englische Ausgabe von Arcanum enthält die deutschen Texte und Stimmen der Kampagne **Arcanum**. Es übersetzt auch den Launcher, die Spieloberfläche, das Tutorial und die Häuser in Renaissance. Filme und Schlussbilder haben deutsche Untertitel.

## Installation

Du brauchst [Arcanum Renaissance](https://github.com/adraenor/arcanum-modern/releases/latest) **ab Version 2.7.4**. Version 2.7.3 kann das Spiel aktualisieren, unterstützt aber noch keine Sprachpakete mit Untertiteln.

1. Installiere über den Launcher den UAP 2.0.2 mit **Base** und **Race Mod** sowie die Hotfixes 1.2.0.
2. Öffne **Game language** und wähle **Deutsch** mit der Option **Download**. Falls der Eintrag fehlt, wähle **Manage languages… → Refresh**.
3. Starte das Spiel mit **Spielen**. Unter **Spielsprache** kannst du mit **English · Originalausgabe** wieder zu Englisch wechseln.

Für die Offline-Installation lade [arcanum-de-1.0.0.zip](https://github.com/adraenor/arcanum-renaissance-german-pack/releases/download/v1.0.0/arcanum-de-1.0.0.zip) herunter. Kopiere die ZIP-Datei ungeöffnet nach `modern-ui/language-packs/`. Öffne **Game language → Manage languages…**, wähle die Datei mit den Pfeiltasten und klicke auf **Import**. Wähle anschließend **Deutsch**.

## Umfang und Grenzen

Die Filme und die Sprachausgabe des Tutorials bleiben auf Englisch. Einige Zitate und Grabinschriften sind auch in der deutschen Vorlage auf Englisch. Die Aufnahme zu Donn Throgg im elften Schlussbild bricht nach „Vorkämpfer“ ab. Der Untertitel endet an derselben Stelle.

Die deutschen Texte und Aufnahmen stammen aus dem [German Localization Package von Drog Black Tooth](https://terra-arcanum.com/drog/languages.html). Die [Mitwirkenden und Quellen](pack/notices/credits.txt) sowie die [Hinweise zu den Gegenstandsbeschreibungen](pack/notices/AID.txt) liegen dem Paket bei. Die Rechte an den Originaltexten und Aufnahmen verbleiben bei den jeweiligen Rechteinhabern.

## Erstellen und prüfen

Führe mit Python 3.10 oder höher im Stammverzeichnis des Projekts `python3 build.py` aus. Das Skript erstellt das ZIP und die Datei `SHA256SUMS.txt` in `dist/`. Anschließend vergleicht `python3 verify.py` alle Dateien im Archiv mit dem Manifest und den Quellen. Die Texte verwenden UTF-8 in NFC.
