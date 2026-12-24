# Ting-Feng Zhao · Research homepage

Live site at https://nkuztf.github.io/.

A static research portfolio covering multimodal continual adaptation and video portrait matting. The homepage and both research notes are available in English and Chinese. The public Chinese CV leads with video portrait matting.

## Structure

- `index.html` contains the profile, research overview, publications, education and service.
- `research/` contains the two research notes with status and experimental scope.
- `assets/site.css` contains responsive styles. `assets/ting-feng-zhao.jpg` is the existing personal portrait. `assets/resume.pdf` is the public version of the video and vision CV.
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

Update the English and Chinese text together. Keep accepted work separate from submissions. The video gallery uses qualitative examples from the author's manuscript. Preserve the order of reference mattes, predictions and comparison methods. Red overlays in the unguided examples mark the people for display only.

The continual learning note compares predictions on the same inputs before and after caption tuning. Individual examples do not establish benchmark-wide improvements. Keep the underlying training records, checkpoints and full manuscript private.

The CVM survey is a published second-author paper. Personal contribution to specific survey sections is not inferred.

## Deployment

GitHub Pages serves the static site from the main branch root. `.nojekyll` prevents unnecessary Jekyll processing. The inherited `CNAME` pointing to the original template author's domain was removed. Do not restore it unless a personal domain and DNS are deliberately configured.

Legacy template from https://github.com/yangxue0827/yangxue0827.github.io. Preserved legacy material retains its original attribution. New research content and layout were written for Ting-Feng Zhao.
