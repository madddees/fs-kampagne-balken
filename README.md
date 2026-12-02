# foodsharing Kampagne „300 Menschen, eine Stelle“ – Fortschrittsbalken

Erzeugt stündlich `docs/balken.svg` aus der öffentlichen Spenden-API von foodsharing
(`https://foodsharing.de/api/donation-data`, Feld `donators` des aktuellen Kampagnenprojekts).
Die Grafik wird über GitHub Pages ausgeliefert und auf der Kampagnenseite als Bild eingebunden.

- Manuell auslösen: Actions → „Balken aktualisieren“ → Run workflow
- Test lokal: `python3 scripts/update.py 87`
- Es werden keine personenbezogenen Daten verarbeitet, nur die Gesamtzahl.
