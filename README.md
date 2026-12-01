# tiktok-media

Ablage für Mikes automatische Posts (TikTok + Facebook über Metricool).

- `queue.json`: Folienposts mit Status (bereit, geplant, gepostet)
- `<datum>_<id>/NN.jpg`: Folien 1080x1920
- `videos/`: Videos, die von Instagram auf TikTok und Facebook verteilt werden; `videos/verteilt.json` merkt sich, was schon raus ist
- `tools/build_posts.py`: baut neue Folienposts aus einer Spec-Datei (`python3 tools/build_posts.py tools/specs_X.json <datum>`)
