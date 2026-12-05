# Jigyasu Singh Chouhan: Portfolio

DevOps, Platform and SRE engineer portfolio. Live at https://jigyasusinghchouhan.github.io/

## What is here

- `index.html`: home page (hero, about, skills, project cards, experience, certifications, shell, contact)
- `projects.html`: project case studies with an independent / professional / academic filter
- `404.html`, `sitemap.xml`, `robots.txt`
- `assets/site.css`, `assets/site.js`: the whole design system and behaviour. No framework, no CDN, no build tooling.
- `images/`: portrait and social-share image
- `generate_resume.py`: regenerates the resume PDF (`pip install -r requirements-resume.txt`)

## Editing content

Pages are generated, so edit the source and rebuild instead of editing the HTML by hand:

```bash
python3 scripts/build_site.py
```

- Project content: `scripts/projects_data.py`
- Home page copy, skills and experience: `scripts/build_site.py`
- Styling: `assets/site.css`

Every project has an `evidence` field. Do not add metrics, customers or uptime claims without a source.

## Design notes

Light, warm-neutral theme with a ink-and-cream palette with one terracotta accent and no gradients. System font stack, so no font downloads. Animations respect `prefers-reduced-motion`. Independent projects, employer work and academic work are labelled separately.

## Deploy

GitHub Pages serves the repository root from `main`. Push and it is live. See `DEPLOYMENT.md`.
