# PROGRESS — app-design-md

Mesure le système de design d'une appli mobile à partir de captures / vidéo. Local, gratuit, sans IA ni réseau.

## Jalons

- [x] J1 Squelette paquet + CLI + tests de vérité connue (rouges)
- [x] J2 Couleurs (palette, rôles, provenance)
- [x] J3 Typographie (OCR, tailles, échelle, graisse, interlignage)
- [x] J4 Espacements, rayons, barres, grille
- [x] J5 Vidéo + tokens.json + 4 gabarits DESIGN*.md
- [x] J6 preview.html + docs/index.html + docs/img/
- [x] J7 3-5 applis réelles dans examples/ + COMPARAISON.md
- [x] J8 SKILL.md, README, LICENSE, relecture finale

## Contrat d'architecture (source de vérité pour les sous-agents)

Paquet `app_design_md/` :

| Module | Rôle | API publique |
|---|---|---|
| `__main__.py` | `python -m app_design_md` → `cli.main()` | |
| `cli.py` | argparse : `analyze <inputs…> --name --platform ios\|android --out [--scale]`, `preview <dossier>` | `main(argv=None) -> int` |
| `measure.py` | forme commune des mesures | `measured(value, unit, sources, occurrences, screens, confidence, **extra) -> dict`, `not_measured(reason) -> dict`, `source(file, x, y, w, h) -> dict` |
| `screens.py` | chargement images + échelle | `Screen` (dataclass: `file`, `path`, `rgb` HxWx3 uint8, `scale`, `width_pt`, `platform`, `scale_confidence`), `detect_scale(width_px, platform) -> (scale, width_pt, confidence)`, `load_screens(paths, platform, scale=None) -> list[Screen]` |
| `colorutil.py` | conversions | `hex_to_rgb`, `rgb_to_hex`, `rgb_to_lab` (sRGB D65, CIE Lab), `delta_e` (CIEDE2000) |
| `colors.py` | palette | `analyze_colors(screens, text_lines) -> dict` |
| `typography.py` | OCR + échelle | `read_text(screen) -> list[TextLine]`, `analyze_typography(screens, lines_by_screen) -> dict` |
| `spacing.py` | marges, rayons, barres, grille | `analyze_spacing(screens, lines_by_screen) -> dict` |
| `video.py` | images clés | `extract_keyframes(video_path, out_dir) -> list[Path]`, `phash(img) -> int` |
| `pipeline.py` | orchestration | `analyze(inputs, name, platform, out_dir, scale=None) -> dict` (écrit tokens.json + 4 DESIGN*.md + preview.html + screens/) |
| `render.py` | gabarits sans IA | `render_all(tokens) -> dict[filename, str]` |
| `preview.py` | page HTML | `write_preview(out_dir) -> Path` |

Forme d'une mesure (tokens.json) :
```json
{"value": 16, "unit": "pt", "occurrences": 12, "screens": 3, "confidence": 0.8,
 "sources": [{"file": "01.png", "box": [48, 360, 1074, 240]}]}
```
`box` = [x, y, w, h] en PIXELS de l'image source. Non mesuré : `{"value": null, "status": "not measured", "reason": "…"}`.
Police : `{"value": "SF Pro", "status": "assumed", "reason": "…"}`.

`TextLine` (dataclass) : `file, text, box (x,y,w,h px, encre serrée), size_pt, cap_px, x_px, weight, fg (hex), bg (hex), baseline_y (px), left_x (px), score`.

## Décisions (prises seul, la nuit)

- Applis de démo : versions web mobiles publiques (sans compte) capturées en émulation iPhone CDP (390×844 @3) ; bandeaux cookies refusés par clic (« Only necessary » / « Reject all ») ; noté dans chaque SOURCES.md. Bluesky / Apple Music écartés (page vide / sélecteur de pays non fermable).
- `--window-size` seul ne suffit pas (Chrome headless impose une largeur minimale → mise en page tronquée) : passage au protocole CDP avec `websocket-client` (dépendance des scripts de démo seulement).
- ffmpeg : celui du PATH (WindowsApps) n'est pas lançable ; `video.find_ffmpeg()` essaie variable d'env, PATH, paquet WinGet, puis repli OpenCV.
- COMPARAISON.md en anglais (repo public) ; seuls les écarts ΔE2000 ≥ 2 sont présentés comme écarts.
- Fichiers temporaires des sous-agents (`_calib_tmp.py`, `tests/_dbg*.py`…) : suppression bloquée par la sécurité → ignorés via .gitignore.

- Sorties (DESIGN*.md, tokens.json, README) en anglais pour être un remplaçant direct de awesome-ios-design-md ; « non mesuré » s'écrit donc `not measured` dans les fichiers générés.
- Plan tenu ici (PROGRESS.md) plutôt que dans tasks/plan.md : un seul fichier de suivi.
- Couleur : CIE Lab + ΔE2000 implémentés en numpy (pas de dépendance colormath/skimage).
- Taille de texte = hauteur de capitale mesurée / ratio de hauteur de capitale de la police supposée (SF Pro 0,705 ; Roboto 0,711) ; x-height (0,526 / 0,528) si la ligne n'a pas de capitale ni de chiffre.
- Échelle : iOS → on cherche @3x puis @2x donnant une largeur en pt connue (320, 375, 390, 393, 402, 414, 428, 430, 440) ; Android → densité donnant une largeur en dp la plus proche de 411 parmi [1.5, 2, 2.625, 2.75, 3, 3.5, 4]. `--scale` force la valeur.
- Tests de vérité connue : police Segoe UI de Windows (hauteur de capitale 0,700 ≈ SF 0,705).
- Encre d'une ligne = couleur dominante (mode) des pixels d'encre forte, pas la médiane : sombre ΔE 2,01 → 0,34 ; @2x passe de 2,45 à 3,18 (échec documenté, générateur synthétique gardé tel quel).
- Dégradés : groupes de régions voisines (union-find) dont l'écart de couleur dépasse 4 × la tolérance ; corrige les cartes @2x prises pour des dégradés.
- Vidéo : seuil de scène ffmpeg 0,08 (les coupes d'UI blanches ne scorent que 0,11-0,15) ; test de régression.
- Option `--note` (texte libre recopié dans tokens.json et en tête de DESIGN.md) : les exemples portent « Mobile website (logged out), not the native iOS app ».
- La barre basse pleine largeur s'affiche « Bottom bar height » (rien ne prouve qu'elle contient des onglets) ; la clé `tab_bar_height` reste dans tokens.json.
- DESIGN.md : rôles et Do/Don't marqués « inférés » ; le Don't couleur se limite aux couleurs de rôle.
- LICENSE : MIT pour le code et les documents ; captures `examples/*/screens/` et `docs/img/` exclues (contenu de tiers).
- COMPARAISON / README : la colonne de référence s'appelle « Reference » (le dépôt de référence se dit rétro-ingénié, on ne peut pas affirmer qu'il devine).

## Journal

- J1-J5 : 82 tests verts (vérité connue PNG + JPEG q80 + sombre + photo/dégradé). Conseil d'un relecteur appliqué (fusion RGB, capitales seulement, aire de coin pour les rayons).
- Durcissement sur vraies captures : pas de barre d'état sur le web, barres plausibles, rayons hors bords, texte d'illustration écarté (fond dans la boîte OCR), familles de graisse, rôles texte sur fond neutre + `on_accent`, contrôle capitale / x-height.
- J7 : GitHub (4 écrans dont sombre), Airbnb (2), Mastodon (3), Spotify (3), captures web mobiles via CDP (émulation iPhone réelle). COMPARAISON.md vérifiées par `scripts/pixel_probe.py` (indépendant de l'analyseur).
- J6 : preview.html autonome (pastilles cliquables, cadres de provenance, échelle typographique, repères d'espacement), docs/index.html, captures docs/img/.
- J8 : SKILL.md, README, LICENSE, rapport de précision ; relecture finale par le conseiller → corrections de formulation (sources, inférences, licence) ; exemples régénérés.
