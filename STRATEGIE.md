# Strategie TikTok + Facebook (lebendes Dokument)

Ziel: Reichweite, die zu Kunden wird (Erstgespräch, Gruppe, Kurs, Workbook/Check).
Claude ist verantwortlich und passt laufend an. Der Autopilot liest diese Datei vor jedem Bauen.

## Aktuelle Regeln (gelten, bis die Auswertung etwas anderes ergibt)
- 18.12. STOPP (Mike): Auswertungs-Automation deaktiviert, Autopilot war schon aus. Alle 15 TikToks, die die Automation hochgeladen hat (14 über Metricool 01.–09.12. + N04 Browser-Test 02.12.), auf „Nur ich“ gestellt. Nichts mehr auf TikTok einplanen, bis Mike es ausdrücklich wieder will.
- 18.12. (Auswertung): TikTok seit 9 Tagen ohne Post (letzter N19 09.12.), Metricool-Kontolimit weiter aktiv (letzte 5 TikTok-Posts ERROR, nichts Neues geplant). Facebook-Reels laufen wieder (Mike postet selbst, 15.–17.12. fünf Reels). Reihenfolge, sobald Metricool geht: N27→N28→N29 (T5, je 07:30), dann N30/N31 (T7 „Coach bewertet“, 07:30 bzw. 12:30), dann N25/N26 (T3), dann N21–N24, N15/N16/N18. N17 ist raus (alter_stil, Atem-Thema).
- ⚠️ 11.12.: BLOCKER Metricool-Kontolimit. Seit 09.12. 12:30 sind ALLE TikTok-Posts mit „You have reached your Metricool account limit“ gescheitert (N20, N15, N16, N17, N18). Letzter echter TikTok-Post: N19 am 09.12. 07:30. Mike muss den Metricool-Tarif hochstufen (oder das Limit läuft ab). Bis dahin nichts Neues in Metricool einplanen, sondern vorher prüfen: getScheduledPosts → Status ERROR?
- 15.12. (Auswertung): TikTok seit 6 Tagen ohne Post (letzter: N19 09.12.), Facebook seit 4 Tagen ohne Post (letzter Reel 11.12.). Das kostet mehr als jedes Format. Mike muss Metricool hochstufen. Sobald es geht: ZUERST T5-Serie N27→N28→N29 (je 07:30, 3 Tage am Stück), danach N25/N26 (T3), dann N15–N24.
- 15.12.: Unverändert (letzte 5 Metricool-Posts ERROR Kontolimit, nichts in 14 Tagen geplant, kein Foto-Cover, videos/ leer). Nichts eingeplant.
- 14.12.: Unverändert. Keine neuen Metricool-Posts seit 11.12., letzte 5 alle ERROR (Kontolimit), nichts in den nächsten 14 Tagen geplant (also auch kein Foto-Cover). videos/ leer. Nichts eingeplant.
- 13.12.: Weiterhin blockiert (keine neuen Metricool-Posts seit 11.12., letzte 5 alle ERROR). Autopilot plant nichts in Metricool, bis Mike Bescheid gibt. Ordner 05_TIKTOK_FACEBOOK/videos leer, Facebook-Folien und X-Texte pausiert → heute nichts eingeplant.
- Nach jedem Einplanen am Folgetag kontrollieren, ob der Post wirklich PUBLISHED ist. „geplant“ in queue.json heißt nicht „online“.
- Ab 11.12.: Facebook-X-Textposts (6-Sek-Loop) PAUSIERT (Median 6,5 Aufrufe aus 4 Posts). Facebook-Folien (Album) ebenfalls nicht mehr aktiv bauen (Median 36 Impressionen aus 16 Posts). Facebook bekommt stattdessen Mikes Videos als Reels (Median 212, Ausreißer 4.814 und 1.006).
- Ab 08.12.: TikTok-Posts mind. 4 Std. auseinander, nur 07:30 / 12:30 (/ 18:00). Posts dazwischen wurden nicht ausgespielt.
- Ab 08.12.: Videos nur mit großem Text-Hook in der ersten Sekunde und einer Caption mit Frage; Vorlage „Oder einfach fühlen …“ (484).
- HARTE SPERRE (Mike, mehrfach gesagt, nicht verhandelbar): Kein Folienpost auf TikTok/Facebook mit Foto (B-Roll, Landschaft, Mike) auf Folie 1. Vor jedem Planen 01.jpg ansehen. Auch die Auswertung darf diese Regel nicht ändern.
- Folienposts: Folie 1 Grafik + Hook, nie ein Foto von Mike; Icons/Grafiken auf jeder Folie; lockerer, ausführlicher Freundes-Ton; keine Domain; letzte Folie CTA mit Foto.
- Schwelle: Hat ein Format nach 3–4 Posts im Schnitt unter 300 Aufrufe (TikTok) → Format ändern, nicht nur das Thema.

## Läuft gerade (Tests)
- 18.12.2026 T7 „NERVENSYSTEM-COACH BEWERTET“: Cover mit schwarzer Label-Pille, Versalien-Titel („DEINE ABENDROUTINE“), ?/10-Ring mit 4 Icons; danach 1 Gewohnheit pro Folie mit großem Noten-Ring (rot 1–3, orange 4–6, grün 7–10), Urteil in einer Zeile, kurze Begründung; schlechteste Note zuerst, Favorit zuletzt; CTA-Frage „Was soll ich als Nächstes bewerten?“ (Kommentar-Köder wie im Original). Kopie Outlier @dr.michael.lorrain „Neurologe bewertet: Schlaf“ (Video 91 Sek., 533,7 Tsd. = 147× sein Median 3,6 Tsd.; Folge-Teile Schlafgewohnheiten 64,2 Tsd. = 18×, Abendroutine 25,3 Tsd. = 7×). Posts N30 (Abendroutine), N31 (Anti-Stress-Tricks), je 7 Folien. Typen `bewertung` (Cover + Folie) in build_posts.py, Spec tools/specs_2026-12-18.json. Bewerten nach 3 Posts gegen v2 (Median 402): Erfolg = Schnitt ≥ 600 oder ≥ 3 Kommentare mit Themenwünschen. Wenn ja: Kommentarwünsche als nächste Teile bauen (Serie).
- 18.12.2026 T8 (wartet auf Clip von Mike) Facebook-Reel 15–20 Sek. „Ein Griff/eine Bewegung“: Mike zeigt EINE Übung (Klopfen, Schütteln oder ein Qigong-Griff), Text im Bild „Mit dieser Bewegung kommt dein Nervensystem runter“, Caption kurz + QIGONG-Stichwort. Kopie FB-Outlier Jin Shin Jyutsu Zentrum „Mit diesem Griff regulierst du dein Nervensystem ganz natürlich“ (16 Sek., 922 Reaktionen, 25 Kommentare, 100 Shares). Passt zu unserem FB-Ausreißer Qigong im Nebel (1.007).
- 15.12.2026 T5 Serien-Hook „So fühlt sich DAUERSTRESS an“ mit Label „KÖRPER | 1/3“, „KOPF | 2/3“, „ALLTAG | 3/3“. Kopie Outlier @hokibalance „So fühlt sich eine ANGSTSTÖRUNG an – Körper | 1/3“ (286,7 Tsd. = 12× Median 24 Tsd., 4.406 Saves, 1.830 Shares). Idee: Serie erzeugt Profilbesuche + „Teil 2?“-Neugier, Erkennungs-Liste statt Erklärung. Posts N27, N28, N29 (bereit, 5 Folien, Körper-Cover mit vorzeile/nachzeile, Zonen alle/kopf/zwerchfell). Bewerten nach den 3 Posts gegen v2 (Median 393): Erfolg = Schnitt ≥ 600 oder Teil 2/3 über Teil 1 (Serieneffekt).
- 15.12.2026 T6 (wartet auf Clip von Mike) Talking-Head-Serie „Teil 1/3“ wie hōki: Mike erzählt 60–90 Sek. eigene Geschichte („Ich war jahrelang im Dauerstress und dachte, das bin ich“), Text-Hook groß im Bild, Serien-Label. Für TikTok UND Facebook-Reel.
- 11.12.2026 T3 Körper-Cover: Label-Pille „DEIN KÖRPER“, riesiger Titel in Versalien („DER ANGSTMUSKEL“, „DER STRESSKIEFER“), Körpergrafik mit leuchtender Zone, 5 Folien. Kopie Outlier @danielotmar_official „DER STRESS MUSKEL – Dein Patient atmet nur in die Brust“ (Folienpost, 16,4 Tsd. = 13,7× sein Median 1,2 Tsd.). Posts N25, N26 (bereit), als Nächstes vor N21–N24 einplanen, sobald Metricool wieder geht. Serie möglich: Nacken, Zwerchfell. Cover-Typ `koerper` in build_posts.py (zone: psoas, kiefer, zwerchfell, nacken). Bewerten nach 3 Posts gegen v2 (Median 381).
- 11.12.2026 T4 Facebook nur Reels: Mikes Videos (Talking Head, Qigong) als Facebook-Reel, gern mit Kommentar-Stichwort (MUSTER/QIGONG). Ausreißer „Du hast die Kontrolle über deinen inneren Zustand“ (05.12., 4.814 Aufrufe, 14 Likes) als Vorlage: ruhiges Statement, Status/Gelassenheit, kein Erklärvideo. Dieses Video auch auf TikTok bringen, sobald Metricool wieder geht.
- 08.12.2026 T1 Kurz-POV (3 Folien): N19 383 Aufrufe (bester v2-Post, gleichauf mit N13). N24 bereit. Noch 1–2 Posts bis zur Bewertung.
- 08.12.2026 T2 Datums-Plan-Hook: N20 nie auf TikTok erschienen (Metricool-Limit), auf Facebook 16 Impressionen. Bleibt bereit, bis Silvester nutzbar.
- 07.12.2026: Folien v2 (Grafik-Cover, Listen, Gegenüberstellungen) laufen. Facebook über Meta direkt.

## Learnings (neueste oben, mit Zahlen)
### Auswertung 18.12.2026 (Zeitraum 04.–18.12., Metricool)
- WICHTIGSTES: TikTok seit 09.12. ohne Post (Metricool „account limit“). In 14 Tagen nur 9 TikTok-Posts (04.–09.12.), danach 0 Reichweite. TikTok-Follower 4.737 → 4.733 (−4), Facebook 542 → 543.
- TikTok Folien v2 (3): N19 „Faul oder Sparmodus?“ 419, N13 „3 Gänge“ 402, N14 „Außen ruhig, innen Sturm“ 246 → Median 402, Schnitt 356, bleibt. Likes 5–6, Shares 0.
- TikTok Folien alt (6 im Zeitraum): „Zustand Nervensystem“ 467 (bester), „Was dich an anderen nervt“ 428 (15 Likes), TRE 364, Erstarrung 256, Atmen/Meditation 275, flache Atmung 232 (schlechtester) → Median 320. Atem bleibt das schwächste Thema → N17 raus.
- TikTok Videos: keine im Zeitraum. Saves meldet Metricool weiter nicht.
- Facebook Reels (18 echte Reels): Median 210. Ausreißer weiter nur „Du hast die Kontrolle über deinen inneren Zustand“ 4.815 (05.12.) und Qigong im Nebel 1.007 (06.12.). Mikes neue Reels 15.–17.12.: „Jeder der nur reguliert…“ 219, „An schlechten Tagen…“ 218, Qigong 10 Min 208, Doomscrolling 120 und „Du willst nicht nur regulieren“ 87 (beide noch jung). Kein Reel bringt Follower; Likes 0–1.
- Facebook X-Text-Loops 8–11, Folien-Alben 9–55 (Median 35) → bleiben pausiert.
### Auswertung 15.12.2026 (Zeitraum 01.–15.12., Metricool)
- WICHTIGSTES: Seit 09.12. kein TikTok-Post (Metricool „account limit“, 6 Posts ERROR), seit 11.12. auch kein Facebook-Post. Reichweite in der Zeit: 0. TikTok-Follower 4.735 → 4.734 (−5 am 12.12.), Facebook 542 → 543.
- TikTok Folien v2 (3 Posts): N19 „Faul oder Sparmodus?“ 404, N13 „3 Gänge“ 393, N14 „Außen ruhig, innen Sturm“ 240. Median 393, Schnitt 346 → über 300, bleibt. T1 Kurz-POV (N19) bester v2-Post.
- TikTok Folien alt (11 normal ausgespielt): Median 355 (226–465). Bester gesamt: „Stress oder Burnout?“ 465, „Zustand Nervensystem“ 456, „Was dich an anderen nervt“ 426 (15 Likes). Schlechteste: Atmung 226 und 269 → Atem-Themen weiter meiden. N04 (Browser-Test 10:06) 12.
- TikTok Video (1 im Zeitraum): „Selbstoptimierung“ 256. Kommentare/Shares weiter fast 0, Saves meldet Metricool nicht.
- Facebook Reels (24): Median ≈ 211. Ausreißer weiter nur „Du hast die Kontrolle über deinen inneren Zustand“ 4.814 und Qigong im Nebel 1.007. Lange Text-Captions (Muster/Beziehung 223, Ablehnung 208) bringen nicht mehr als kurze.
- Facebook Folien-Alben (16): Median 37 Impressionen (8–55) → tot. FB-X-Text-Loops 8–23 → tot.
### Auswertung 11.12.2026 (Zeitraum 27.11.–11.12., Metricool)
- WICHTIGSTES: TikTok seit 09.12. 07:30 ohne neuen Post. 5 eingeplante Folienposts sind am Metricool-Kontolimit gescheitert. Der Autopilot hat sie in queue.json als „geplant“ geführt, ohne zu prüfen.
- TikTok Folien v2 (3 Posts): N19 „Faul oder im Sparmodus?“ (T1, 3 Folien) 383, N13 „3 Gänge“ 381, N14 „Außen ruhig, innen Sturm“ 234. Median 381, Schnitt 333 → knapp über 300, bleibt, aber Cover wird getestet (T3).
- TikTok Folien alt (11 Posts im Slot): Median 348 (219–461). Bester: „Stress oder Burnout?“ 461, „Zustand Nervensystem“ 448. Schlechteste: Atem-Themen 219 und 266 → Atem weiter meiden.
- TikTok Videos (3): Median 258 (253–484). Unter 300. Seit 01.12. kein neues TikTok-Video.
- Nicht ausgespielte Folienposts: 2, 5, 9 Aufrufe (außerhalb Slot/zu kurz hintereinander).
- Shares/Kommentare auf TikTok nahezu 0 bei allen Formaten. Saves meldet Metricool für den Account nicht.
- Facebook Reels (Mikes Videos, 24 Stück): Median 212. Ausreißer: „Du hast die Kontrolle über deinen inneren Zustand“ 4.814 (23×, 14 Likes), Qigong im Nebel 1.006 (5×), „Gefühle fühlen“-Varianten 550 und 455.
- Facebook X-Text-Loops (FB01–FB04): 7, 10, 6, 5 Aufrufe → tot, pausiert.
- Facebook Folien-Alben (16): Median 36 Impressionen (1–53). Auch über Meta direkt kein Unterschied zu Metricool → tot.
- Follower: TikTok 4.730 → 4.739 (+9), Facebook 540 → 542 (+2). Posts bringen fast keine Follower.

### Auswertung 08.12.2026 (Zeitraum 24.11.–08.12., Metricool; TikTok-Zahlen erst bis 04.12. synchronisiert)
- TikTok Folien alt (7 normale Posts): Median 362 Aufrufe (252–453). Bester: „Stress oder Burnout?“ 453, dann „Was dich an anderen nervt“ 392 (14 Likes). Schlechtester normaler: „5 Min Atmen schlagen Meditation“ 252. Über der 300er-Schwelle, aber knapp und flach: kein Post über 2× Median, Shares fast 0.
- 3 Folienposts mit 2–5 Aufrufen (28.11., 29.11., N04 02.12. 10:06): praktisch nicht ausgespielt. Gemeinsam: außerhalb der 07:30/12:30-Slots bzw. kurz hintereinander gepostet. Regel: mind. 4 Std. Abstand zwischen TikTok-Posts.
- TikTok Videos (4): Median 261 (243–472) → unter 300, Format wird geändert. Bester Post insgesamt: Video „Oder einfach fühlen …“ 472 Aufrufe, 26 Likes (5,5 % Likes, bester Wert).
- Facebook-Folien über Metricool (8 Alben): Median 34 Impressionen (7–51). Tot. Bestätigt den Umzug auf Meta direkt (seit 07.12.).
- Folien v2 (ab 07.12.) und Facebook-X-Texte: noch keine Zahlen in Metricool. Nächste Auswertung.
- Follower TikTok: 4.723 → 4.737 (+14 in 14 Tagen). Posts bringen kaum Follower.
- Mac/eingebauter Browser war offline: Meta-Insights und TikTok-Profil nicht direkt gelesen.

## Ideen-Backlog aus Konkurrenz/Outlier-Recherche
Recherche 18.12. (eingebauter Browser, TikTok-Profile + Facebook-Suche, nur gelesen; Faktor = Aufrufe / Median der sichtbaren ~16 Posts):
- @dr.michael.lorrain (53,7 Tsd. Follower, Median 3,6 Tsd.): Serie „Neurologe bewertet: …“ – Talking Head am Schreibtisch, Label oben „Neurologe bewertet: Schlaf“, groß in der Mitte „Ausschlafen /10“, 91 Sek., Caption „Was sollte ich noch unbedingt bewerten?“ 533,7 Tsd. (147×). „Deine Schlafgewohnheiten“ 64,2 Tsd. (18×), „Top 10 Migräne-Symptome“ 48,1 Tsd. (13×), „Deine Abendroutine“ 25,3 Tsd. (7×). → umgesetzt als T7 (Folien). Als Video mit Mike noch stärker: Mike hält Zettel mit Note hoch.
- @denniskasper_official (8,1 Tsd. Follower, Median 3,6 Tsd.): „Dein Körper meldet Stress oft lange, bevor du ihn im Kopf bemerkst 😮‍💨“ + Emoji-Liste (Augenzucken, plötzliche Hitze …), Video 27 Sek., 64,3 Tsd. (18×). → bestätigt T5-Thema (Körper-Anzeichen, N27). Kurz-Video-Idee für Mike: 25 Sek., Text-Hook groß, Anzeichen als Emoji-Einblendungen.
- @healthbybella0 (4,2 Tsd. Follower, Median 2,6 Tsd.): „So aktivierst du deine Glückshormone ganz natürlich“ 25,9 Tsd. (10×) → Hook „So … ganz natürlich“ als Folien-Hook testen („So bringst du dein Nervensystem ganz natürlich runter“).
- @natalia_psychologie (570 Follower, Median 448): Fotopost zu Bildung/Migration 19,9 Tsd. (44×) – persönliche Geschichte zieht auch bei Mini-Accounts; Thema nicht übertragbar, aber Format „eigene Geschichte als Fotopost“ passt zu T6.
- Facebook: Reel Jin Shin Jyutsu Zentrum „Mit diesem Griff regulierst du dein Nervensystem ganz natürlich“ (16 Sek., 922 Reaktionen, 25 Kommentare, 100 Shares) → T8. Reel „Happy Dings“ mit 14-Tage-Mini-Kurs Nervensystem 496 Reaktionen, 124 Kommentare → Kommentar-Stichwort für Gratis-Mini-Kurs funktioniert auf FB.

Recherche 15.12. (eingebauter Browser, TikTok-Profile, nur gelesen; Faktor = Aufrufe / Median der sichtbaren ~16–20 Posts):
- @hokibalance (16,1 Tsd. Follower, Median ≈ 24 Tsd.): Talking Head 94 Sek., Text im Bild „So fühlt sich eine ANGSTSTÖRUNG an“ + Label „Körper | 1/3“, Caption mit eigener Geschichte („6 Jahre selbst“) und „Teil 1 von 3“: 286,7 Tsd. (12×), 15 Tsd. Likes, 411 Kommentare, 4.406 Saves. Teil 2/3 mit 155 Tsd. und 143 Tsd. (6×). Auch seine Serie „Part X: Angstsymptome einfach erklärt“ (Kribbeln in den Händen 95,5 Tsd. = 4×). → umgesetzt als T5 (Folien) + T6 (Video, braucht Mike).
- @elisa.mnzi (Median ≈ 1,1 Tsd.): Selfie-Video 49 Sek., Text „meine Geheimwaffe No. 1 gegen Overthinking“, Caption „stell dir mal selber diese Frage“: 22,3 Tsd. (20×), 615 Saves. → Hook „Meine Geheimwaffe Nr. 1 gegen …“ als Folien-Hook testen (z. B. gegen Grübeln abends).
- @jelenakonni (112 Tsd. Follower, Median ≈ 5,7 Tsd.): Storytime-Video 3:21 ohne Text, 118,7 Tsd. (20×). Läuft gerade Serie „Tag X/24“ (Adventskalender, je 3–16 Tsd.). → Idee: „Tag X/14 bis Silvester – 1 Nervensystem-Gewohnheit pro Tag“ als Mini-Serie (3 Folien je Tag), ab 18.12.
- Nicht übertragbar: @tom.melchizedek (Verschwörung/Spiritualität), @blooming.blonde (Beauty).

Recherche 11.12. (eingebauter Browser, TikTok-Profile, nur gelesen; Faktor = Aufrufe / Median der letzten ~18 Posts des Accounts):
- @danielotmar_official (Median 1,2 Tsd.): Folienpost „DER STRESS MUSKEL – Dein Patient atmet nur in die Brust. Schau genauer hin.“ 16,4 Tsd. (13,7×). Großer Versalien-Titel + Anatomie-Grafik → umgesetzt als T3. Außerdem Video „Kommentiere mit ‚Trauma‘, wenn du erkennen willst, wo körperlicher Druck ein Symbol für unterdrückte Gefühle ist“ 940 Tsd. (785×): Kommentar-Stichwort + Körperkarte. → Idee: Mike-Video „Wo dein Körper Stress festhält“ mit Kommentar MUSTER.
- @emiliaplock (Median 4,7 Tsd.): Selfie-Video, 1 Satz Text „Hört auf cool zu sein & fangt an echt zu sein“, Caption „Wichtig“, 58 Tsd. (12×, 542 Saves). Ihr größter: „Weil du es immer geschafft hast“ 1,3 Mio. → Idee: Mike filmt 5 Sek. Gesicht/Blick, 1 Satz Text („Du bist nicht faul. Du bist erschöpft.“). Braucht Clip von Mike.
- @sofja_kosheleva (Median 3,8 Tsd.): Talking Head „Das größte Anzeichen, dass du ihn nicht interessierst“ 30,2 Tsd. (8×, 392 Saves). „Nummer 1 Anzeichen“-Hook → als Folien-Hook testen: „Das größte Anzeichen, dass dein Nervensystem im Überlebensmodus ist“.
- @psychologe_lukas (Median 1,1 Tsd.): „Nähe darf ein festes Ritual sein“ 34,3 Tsd. (30×), Alltagsszene Paar. Alte Hits: „Erkennst du dich in einem der Punkte? (Bindungsangst)“ 773 Tsd. → Beziehungsthemen ziehen stärker als Körperthemen.
- @doga_222 (Median 9 Tsd.): „Gedankenangst entsteht im Kopf … körperliche Angst ist real und schützt uns“ 636 Tsd. (70×) → Gegenüberstellung Kopf-Angst vs. Körper-Angst als v2-Vergleichsfolie.
- @jelenakonni (Median 7 Tsd.): Foto-Post „time to introduce myself“ 87,9 Tsd. (12,6×) → Idee: Vorstellungs-Post „Wer ich bin und warum ich über Nervensystem rede“ (Ausnahme der Foto-Sperre gilt NICHT für Folie 1: Folie 1 als Grafik/Text).

Ältere Recherche (08.12.):
Recherche 08.12. (Mac offline, daher über Websuche/Trenddaten, nicht direkt auf TikTok):
- @mindfulnesswithdesiree: „POV: du nennst dich faul, obwohl dein Nervensystem überfordert ist“, Talking Head 1:36, 1,3 Mio. Aufrufe → umgesetzt als N19 (Folien). Auch als Video mit Mike testen.
- @iam_thearchitect: „Rest is part of work“, Voiceover über B-Roll, 2:19, 6,2 Mio. → Idee: Mike spricht über Ruhe als Leistung, B-Roll Wald/Balkon.
- @nianyaodiary: 9-Sek-Reflexion „Erfolg = ruhiges Nervensystem“, 582 Tsd. → 1 Satz Text auf Video, 6–9 Sek. (wie FB-X-Loop auch für TikTok testen).
- Slideshow-Trend „Ein-Bild-Übersicht“ (Zeitstrahl/Symptom-Karte zum Zoomen und Speichern), im Schnitt ca. 11× Normalwert → Idee: „Die 3 Zustände deines Nervensystems auf einen Blick“ als eine dichte Übersichtsfolie + CTA. Braucht neuen Folientyp „uebersicht“ in build_posts.py.
- Slideshow-Trend „Floskel widerlegen“ („Alle sagen X, aber …“), ca. 9× → „Alle sagen: Atme einfach tief durch. Bei vielen macht das alles schlimmer.“
- Trenddaten Nervensystem-Nische: Karussells haben höhere Engagement-Rate (9,3 %) als Talking Head (7,5 %); Frage-Hooks schwach (6,4 %), Kurs-Werbung schwach (5,4 %), Atem-Themen unterdurchschnittlich (4,5 %) → passt zu unserem schwächsten Post (Atmen 252). Weniger Atem, mehr Gefühle/Muster.
