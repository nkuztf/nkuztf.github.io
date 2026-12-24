# Ting-Feng Zhao · Research homepage

Live site at https://nkuztf.github.io/.

A static research portfolio covering multimodal continual adaptation and video portrait matting. The homepage and both research notes are available in English and Chinese. One downloadable Chinese CV covers both research directions.

## Structure

- `index.html` contains the profile, research overview, publications, education and service.
- `research/` contains the two research notes with status and experimental scope.
- `assets/site.css` contains responsive styles. `assets/ting-feng-zhao.jpg` is the existing personal portrait. `assets/resume.pdf` is the public CV for both research directions.
- `scripts/check_site.py` checks HTML metadata, local links, section anchors and research-status markers.
- Archived template resources remain in the original [homepage repository](https://github.com/2112529/2112529.github.io/tree/master/archive/template).
- Old personal entry URLs redirect to the refreshed homepage.

## Local preview and checks

```bash
python3 scripts/check_site.py
python3 -m http.server 8080
```

Open http://localhost:8080/. The site needs no build step or external fonts. The language switch uses a small local script and remembers the selection. With JavaScript disabled the English content remains accessible.

## Content maintenance

Update the HTML directly. Keep accepted work separate from submissions. Attribute HiRA as an existing method. Short-run correctness checks and partial task matrices must not be described as full-benchmark improvements. When updating metrics, preserve dataset, input guidance, backbone and comparison scope.

The December 2026 refresh uses the author's submitted video matting manuscript (Tables 1 and 2) and recorded local HiRA/HiLoRA implementation and validation notes. No anonymous manuscript PDF, training data, private paths or checkpoints are published.

The CVM survey is a published second-author paper. Personal contribution to specific survey sections is not inferred.

## Deployment

GitHub Pages serves the static site from the main branch root. `.nojekyll` prevents unnecessary Jekyll processing. The inherited `CNAME` pointing to the original template author's domain was removed. Do not restore it unless a personal domain and DNS are deliberately configured.

Legacy template from https://github.com/yangxue0827/yangxue0827.github.io. Preserved legacy material retains its original attribution. New research content and layout were written for Ting-Feng Zhao.
