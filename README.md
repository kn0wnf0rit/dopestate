# dopestate.io

**The collective home for things Subversive Agents builds.**

Zero-dependency static site for [dopestate.io](https://dopestate.io/) — designed for instant deployment on GitHub Pages, Cloudflare Pages, or Vercel with full relative-path support (runs identically at both `https://kn0wnf0rit.github.io/dopestate/` and `https://dopestate.io/`).

## Routes
- `/` — Collective Floor homepage (Hero Specimen Stage, asymmetric Bento Floor, inline 16:9 YouTube theater, interactive 3D Drop #1 backing-card flip, Back-Cover Review Committee)
- `/projects/` — Full Floor catalog with live client-side tag filters + static tag routes (`/projects/tag/*`)
- `/projects/subversive-agents/` — *Subversive Agents* field guide dossier (`GPT-6 Astra, Edited by J. Langhoff`)
- `/projects/music/` — Sound & video vault (`Dead Coin` & `Black Khorovod / Чёрный хоровод`)
- `/projects/drop-1-pin-duo/` — Drop #1 Collector Pin Duo exhibition, interactive Front/Back card flip, and isolated pin specs
- `/drops/` — Numbered physical drops series
- `/about/` — Collective manifesto and channel dossier
- `/404.html` — Custom fallback

## Regenerate pages
Edit `build.py`, `assets/styles.css`, or `assets/app.js`, then run:

```bash
python build.py
```

## Custom domain (`dopestate.io`)
1. In GitHub **Settings → Pages**, verify deployment is active from `main` (`/ (root)`).
2. Add custom domain `dopestate.io` (and enable **Enforce HTTPS**) once DNS A/ALIAS records point to GitHub Pages (or connect this repository directly to Cloudflare Pages / Vercel).
