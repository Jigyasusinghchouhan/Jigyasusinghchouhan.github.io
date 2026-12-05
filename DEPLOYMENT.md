# Deployment

The site is plain static files served by GitHub Pages from the root of `main`.

1. Edit `scripts/projects_data.py`, `scripts/build_site.py` or `assets/site.css`.
2. Run `python3 scripts/build_site.py` to regenerate the HTML.
3. Preview locally: `python3 -m http.server 8000`, then open http://localhost:8000
4. Commit and push to `main`. Pages publishes within a minute or two.

Settings: repository Settings > Pages > Deploy from branch > `main` / root.

The contact address is read from the existing `mailto:` link in `index.html`, or from the `CONTACT_EMAIL` environment variable.
