# Facebook direkt über Meta Business Suite planen (getestet 07.12.2026)

Eingebauter Browser auf Mikes Mac (browser_repl), Mike ist dort eingeloggt. Niemals selbst einloggen.
Seite: Mike Buchberger, asset_id=1147904878397987, business_id=721026897472587. Zeitzone Europe/Vienna = Berlin.

## 1. Dateien in den Browser holen (CSP-Umweg)
business.facebook.com darf nichts von GitHub laden. Darum: Hilfs-Tab auf jsDelivr öffnen und von dort
raw.githubusercontent.com laden (CORS erlaubt). Daten in Stücken (<140.000 Zeichen) an die Facebook-Seite übergeben.

```js
const h = await browser.tabs.create("https://cdn.jsdelivr.net/gh/mikerbuchberger/tiktok-media@main/STRATEGIE.md");
const files = await h.page.evaluate(async (ps) => { const out = [];
  for (const p of ps) { const r = await fetch("https://raw.githubusercontent.com/mikerbuchberger/tiktok-media/main/" + p);
    const a = new Uint8Array(await r.arrayBuffer()); let s = "";
    for (let j = 0; j < a.length; j += 0x8000) s += String.fromCharCode.apply(null, a.subarray(j, j + 0x8000));
    out.push(btoa(s)); } return out; }, PFADE);   // z.B. ["facebook/FB02.mp4"] oder ["<ordner>/01.jpg", ...]
await h.close();

async function sendFiles(page, list, names, type) {   // type "video/mp4" oder "image/jpeg"
  await page.evaluate(() => { window.__parts = []; });
  for (let i = 0; i < list.length; i++) { await page.evaluate((i) => { window.__parts[i] = ""; }, i);
    for (let o = 0; o < list[i].length; o += 140000)
      await page.evaluate(([i, c]) => { window.__parts[i] += c; }, [i, list[i].slice(o, o + 140000)]); }
  return await page.evaluate(([names, type]) => {
    window.__fbFiles = window.__parts.map((d, i) => { const b = atob(d); const a = new Uint8Array(b.length);
      for (let k = 0; k < b.length; k++) a[k] = b.charCodeAt(k); return new File([a], names[i], {type}); });
    if (!window.__hookedX) { const orig = HTMLInputElement.prototype.click;
      HTMLInputElement.prototype.click = function () {
        if (this.type === "file" && window.__fbFiles) { const dt = new DataTransfer(); window.__fbFiles.forEach(f => dt.items.add(f));
          this.files = dt.files; this.dispatchEvent(new Event("input", {bubbles: true})); this.dispatchEvent(new Event("change", {bubbles: true}));
          window.__fbFiles = null; window.__inj = (window.__inj || 0) + 1; return; }
        return orig.call(this); }; window.__hookedX = true; }
    return window.__fbFiles.map(f => f.size); }, [names, type]); }
```
Danach den Hochladen-Button klicken, der Hook setzt die Dateien ein (window.__inj wird 1).

## 2a. Textpost-Video (Reel), z.B. FB02.mp4
1. goto https://business.facebook.com/latest/reels_composer/?asset_id=1147904878397987&business_id=721026897472587
2. sendFiles(..., "video/mp4"), dann Button "Video hinzufügen".
3. Combobox "Posten in" öffnen, Option "mikebuchberger" (Instagram) abwählen, wenn selected. Prüfen: combobox heißt danach "Posten in Mike Buchberger".
4. Textfeld (Name beginnt mit "Wenn du zu deinem Beitrag einen Text") klicken, keyboard.insertText(caption).
5. "Weiter" (es gibt 2 Buttons mit dem Namen, den sichtbaren aktiven nehmen) → Bearbeiten-Schritt: Tab Audio, einen ruhigen Instrumental-Track anklicken (z.B. per Suche "piano", "ambient", "calm"), immer einen anderen als beim letzten Mal; Titel in fb_texte.json unter "song" notieren.
6. "Weiter" → Teilen-Schritt: Button "Planen", Stunden/Minuten per keyboard.press Ziffer für Ziffer (z.B. "1","8" und "0","0"); Datum: Feld anklicken, im Kalender Button "<Wochentag>, <T> December <JJJJ>" (englische Namen) klicken.
7. Unteren Button "Planen" klicken → Dialog "Reel wurde geplant" → "Fertig".

## 2b. Folienpost (Fotos)
1. goto https://business.facebook.com/latest/composer/?asset_id=1147904878397987&business_id=721026897472587
2. sendFiles(..., "image/jpeg") mit allen Folien in Reihenfolge, dann Button "Foto/Video hinzufügen".
3. Instagram abwählen wie oben (die Hinweise zum Seitenverhältnis betreffen nur Instagram).
4. Text: combobox "Wenn du zu deinem Beitrag einen Text …" klicken, insertText(caption), Escape (Hashtag-Popup).
5. Switch "Datum und Uhrzeit festlegen" an, Datum über Kalender, Zeit wie oben.
6. Button "Planen" → Dialog "Dein Beitrag wurde geplant" mit Bewerben-Angebot → IMMER "Vielleicht später" (nie bewerben, kostet Geld).

## Hinweise
- jsDelivr direkt liefert manche Dateien mit 403, deshalb immer raw.githubusercontent über den Hilfs-Tab.
- Für Facebook-Beiträge die Caption normal schreiben (Groß/klein richtig), TikTok-Caption bleibt klein.
- Kein Erstkommentar-Feld im Planer: den Link-Kommentar weglassen.
