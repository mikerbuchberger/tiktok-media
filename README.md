# tiktok-media

Ablage für Mikes automatische Posts (TikTok + Facebook über Metricool).

- `queue.json`: Folienposts mit Status (bereit, geplant, gepostet, alter_stil = nicht mehr verwenden)
- `<datum>_<id>/NN.jpg`: Folien 1080x1920
- `tools/build_posts.py` (v2 ab 07.12.2026): baut Folienposts aus einer Spec (`python3 tools/build_posts.py tools/specs_X.json <datum>`), Vorlage: `tools/specs_2026-12-07.json`
  - Folie 1 = Grafik + Hook (nie ein Foto von Mike); Cover-Typ `koerper` (ab 11.12.) = Versalien-Titel + Körpergrafik, Beispiel `tools/specs_2026-12-11.json`, Inhaltsfolien mit Icon/Grafik, Listen, Gegenüberstellungen; letzte Folie = Foto + CTA
  - Ton: locker, menschlich, ausführlich, wie einem Freund erklärt
  - Icons: `tools/icons` (Fluent 3D Emoji, MIT), Liste in `tools/icons/INDEX.txt`
- `tools/build_fb_text.py`: Facebook-Textposts im X-Look als 6-Sek-Loop-Video, Texte in `facebook/fb_texte.json`, Ausgabe `facebook/<id>.mp4`
- `videos/`: Videos, die von Instagram auf TikTok und Facebook verteilt werden; `videos/verteilt.json` merkt sich, was schon raus ist
- `tools/build_posts_v1_alt.py`: alter Stil (Foto-Cover), nicht mehr verwenden

## Mikes Ordner (ab 07.12.2026)
- iCloud Drive → Social Media (früher TikTok_Upload, nicht mehr verwenden). TikTok/FB: `05_TIKTOK_FACEBOOK`, Videos in `05_TIKTOK_FACEBOOK/videos/`.
- Jeder Clip hat eine ID (P1-M03, QG-<Name>, TRE-<Name>, EIGEN-<Name>); vor dem Posten gegen `videos/verteilt.json` und `Social Media/gepostet.csv` prüfen.
