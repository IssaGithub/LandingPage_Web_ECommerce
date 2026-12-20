# WES Automatisierung – eigenständige Landingpage
Zielpfad: https://wes-zaytoun.de/de/automatisierung/

## Festpreispakete (freigegeben)
- Starter: 490 EUR netto, 1 Workflow, 2 Systeme, 6 Schritte.
- Business: 990 EUR netto, bis zu 2 Workflows, 3 Systeme, 15 Schritte insgesamt.
- Pro: 1.990 EUR netto, bis zu 4 Workflows, 5 Systeme, 30 Schritte insgesamt, eine KI-Komponente.

Alle Pakete sind einmalige Leistungen ausschließlich für Unternehmen. Laufende Drittanbieter- und Hostingkosten sind nicht enthalten. Die dargestellten Mengen und Supportfristen sind vorgeschlagene Leistungsgrenzen.

## Stripe
Vor Veröffentlichung als bezahlbarer Checkout: drei **Live**-Payment-Links im verifizierten Geschäftskonto erzeugen, die genau jeweils einem Paket entsprechen. Nur einmalige Preise, steuerliche Behandlung und Rechnungsdaten gemäß den tatsächlichen Firmeneinstellungen, Kunden-E-Mail, Firmenname/Rechnungsanschrift und Umsatzsteuer-ID soweit erforderlich. Den Leistungsumfang, Preis, Steuerbehandlung und Vertragsbedingungen im Checkout überprüfen; keine Kartendaten auf der Landingpage erfassen. Stripe-Zahlungsbestätigung, Benachrichtigung an WES und Rechnungsbeleg prüfen. Keine echte Zahlung für Tests auslösen.

Im HTML im Objekt `packages` die passenden Links (HTTPS, buy.stripe.com, keine Testlinks) eintragen. Das Dialogfenster öffnet dann den entsprechenden Stripe Checkout; bis zur Freischaltung führt es ausdrücklich nur zur kostenlosen Calendly-Buchung. Die tatsächliche Zahlungsbestätigung erfolgt durch Stripe, nicht durch die Landingpage. Falls Stripe keine live Zahlungsabwicklung zulässt, Bestellung nicht als möglich darstellen.

## Veröffentlichung auf Hetzner
- Dokumentenwurzel der zum öffentlichen Host `wes-zaytoun.de` gehörenden Serverkonfiguration ermitteln und gegen die tatsächlich ausgelieferte Startseite überprüfen.
- Nur die neue Datei `de/automatisierung/index.html` in die bestätigte Dokumentenwurzel übernehmen; bestehende Website unverändert lassen. Ist die Zielseite bereits vorhanden, zuerst sichern und abgleichen. Dateiberechtigungen lesbar setzen und atomisch veröffentlichen.
- Öffentliche HTTPS-URL, mobile Darstellung, alle drei Checkouts und Navigationslinks verifizieren. Bei Bedarf separat einen Menülink ergänzen – nicht das ältere GitHub-Hauptprojekt vollständig deployen.
- Für zukünftige Website-Deployments in den tatsächlichen produktiven Quellcode aufnehmen, damit die statische Unterseite nicht überschrieben wird.
