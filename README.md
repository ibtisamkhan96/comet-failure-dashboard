# Comet, Engineering Failures Decoded #3

An interactive dashboard, a rendered animation, and a LinkedIn carousel on why the de Havilland Comet, the world's first jet airliner, broke apart in 1954. Everyone blames "square windows". The real cause was metal fatigue from cabin pressurisation cycles, made worse by stress concentration at the window corners and hidden by a fatigue test that had been invalidated by cold-working.

Part of my Engineering Failures, Decoded series, where I take one famous disaster at a time and tell it as a materials and mechanical engineer. Tacoma Narrows and Titanic came first. Challenger is next.

**The hero is a rendered MP4 animation** (`Comet_Metal_Fatigue.mp4`), built with Remotion: a fatigue crack grows from the corner of a square cabin window with each pressurisation cycle, then the cabin bursts, then a square corner is set against the rounded fix.

**Live dashboard:** _(deploy `index.html` to Netlify/GitHub Pages)_

---

## What's inside

| File | What it is |
|------|-----------|
| `Comet_Metal_Fatigue.mp4` | The hero animation, square 1080x1080, also postable on its own |
| `animation/` | The Remotion project (React/TSX) that renders the MP4. `npm install` then `npm run render` |
| `index.html` | Interactive Chart.js dashboard, 5 tabs: The Failure (video), The Fatigue (S-N curve + stress concentration), The Numbers, Myth vs Data, What Changed |
| `fetch_data.py` | Reproducible Python pipeline that compiles the cited figures into `data/*.csv` |
| `data/*.csv` | Tidy datasets (crashes, fatigue life, pressure margins, stress concentration, S-N curve, stresses, timeline) |
| `carousel/index.html` | 9-slide LinkedIn carousel (1080x1080) |
| `Comet_Failure_Carousel.pdf` | Exported carousel, ready to upload |
| `linkedin-post.txt` | Post caption, with the LinkedIn document title and GitHub slug at the top |

## Reproduce

```bash
python fetch_data.py                 # writes data/*.csv
cd animation && npm install && npm run render   # renders the MP4
```

The dashboard embeds the same numbers in JS so it runs from `file://` with no server.

## What the data shows

- In 1954, two Comets broke up in flight from **metal fatigue**: BOAC 781 (G-ALYP) near Elba on 10 January (**35 lost**) and SAA 201 (G-ALYY) near Naples on 8 April (**21 lost**).
- The cabin was pressurised to **8.25 psi**, twice that of earlier airliners. Cracks grew at the corners of the near-square windows, where the **stress concentration was about 2.8x** the smooth-skin stress (around **266 MPa** locally versus about 95 MPa nominal). Rounding the corner brings the factor down toward **1.5**.
- It was a **fatigue, not a strength, failure**. The cabin was designed to **2.5P** and proof-tested to **2P** with no static failure, yet it cracked at **1P** through repeated cycling.
- The pre-crash fatigue test **lied**: it cleared the cabin for **16,000 cycles**, but on a fuselage that had first been proof-loaded to 2P, which **cold-worked** the corners and faked a long life. The aircraft that crashed had flown about **1,290 cycles**; a fresh water-tank fuselage at RAE Farnborough burst at about **3,057**.
- The inquiry made **full-scale fatigue testing** part of certifying aircraft, drove the move to **fail-safe and damage-tolerant design** and **rounded oval windows**. The redesigned Comet 4 flew safely in 1958, but the Boeing 707 had taken the market.

## Sources

Court of Inquiry into the Comet accidents (Cohen report, 1955) and the Royal Aircraft Establishment Farnborough investigation, via the RAF Museum and the Cometra archive · FAA Lessons Learned (G-ALYP, G-ALYY) · Aerossurance, "Common Comet Misconceptions" (the cold-worked fatigue test) · failure-analysis literature on the Comet I.

The S-N and stress-concentration curves are representative engineering shapes; the hoop-stress values are approximate estimates; the cycle counts and pressures are from the inquiry and the RAE tests. Figures rounded and attributed.

---

*Built by Ibtisam Ahmed Khan · June 2026 · [linkedin.com/in/ibtisam-ahmed-khan](https://linkedin.com/in/ibtisam-ahmed-khan)*
