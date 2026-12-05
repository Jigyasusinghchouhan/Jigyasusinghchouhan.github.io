# Portfolio Audit Report

- **Subject:** Jigyasu Singh Chouhan, https://jigyasusinghchouhan.github.io/
- **Repository audited:** `Jigyasusinghchouhan/Jigyasusinghchouhan.github.io`, branch `main`, commit `755e5b3` (also compared with the profile repo `Jigyasusinghchouhan/Jigyasusinghchouhan`, `master`, commit `68d0932`)
- **Audit date:** 2026-12-05
- **Mode:** read-only. No site files were modified. This report is the only file created, and it is not committed.

Classifications: **PASS** verified and working · **WARNING** needs attention · **FAIL** incorrect or broken · **NOT VERIFIED** insufficient evidence.

## 0. What could and could not be tested

| Area | How tested | Limit |
|---|---|---|
| Repository source | Read every file; grep scans; HTML parsed with Python | none |
| Local rendering | Playwright (Chromium) at 320/375/390/768/1024/1440 px on all 3 pages; click-through of filters, menu, shell | none |
| Lighthouse / accessibility | Lighthouse (mobile and desktop) against a local static server | Local server, so caching and latency figures do not represent GitHub Pages |
| GitHub Pages deployment | GitHub REST API (`deployments`, `actions/runs`) | `/pages` and `/pages/builds` endpoints are blocked by the sandbox proxy |
| **Live website, project sites, Credly, LinkedIn, Google indexing** | **Not testable.** The sandbox network blocks `jigyasusinghchouhan.github.io`, `breezestay.in`, `drishti.breezestay.in`, `sutra.breezestay.in` and `www.credly.com` (HTTP 403 from the agent proxy). A request to allow those hosts was declined, so every live-site item below is NOT VERIFIED. | Required: a person must click the links, or allow the hosts and re-run |

## 1. Overall result

**Source repository: mostly PASS. Live verification: NOT VERIFIED. 4 FAIL items, 11 WARNING items.**

The core professional facts (name, ~3 years, Rootle end date, SAA-C03 passed 5 Dec 2026) are correct and consistent across the site source, resume PDF and profile README. There is no stale "Present", "2.5+ years" or "in progress" status for SAA-C03 anywhere. The failures are: no project screenshots, WCAG colour-contrast failures, a resume/repo mismatch (MySQL vs SQLite), and an inconsistent LinkedIn URL in the profile README.

## 2. Professional information

| Check | Result | Evidence |
|---|---|---|
| Name | PASS | `index.html:6`, `index.html:27` (JSON-LD), resume PDF page 1 |
| ~3 years of experience | PASS | `index.html:80` ("About three years ... December 2023 through December 2026"); `index.html:7` meta description ("3 years"); resume summary ("approximately 3 years ... December 2023 to December 2026") |
| Positioning "DevOps to Platform & SRE" | PASS | Resume line 2; `index.html:6` title; JSON-LD `jobTitle` at `index.html:27` |
| Rootle ended 1 Dec 2026 | PASS | `index.html:144` "NOV 2025 — 1 DEC 2026"; resume "Nov 2025 - 1 Dec 2026"; profile `README.md:49,155` "Nov 2025 – Dec 2026" |
| No stale "Present"/"currently employed" | PASS | grep for `present`/`currently` across HTML, MD, PY, JS: only unrelated matches ("presents", "concurrently") |
| Employment dates consistent | PASS | Rootle Nov 2025–1 Dec 2026, Vrinsoft Jul–Oct 2025, Sigma Solve Dec 2023–Jun 2025 identical in `index.html:144`, `scripts/build_site.py:170-190`, `generate_resume.py` and the PDF |
| Present-tense skill statements after leaving Rootle | WARNING | `index.html:83` ("Manage production infrastructure..."), `index.html:84`, `index.html:86` ("Operate GPU-based vLLM serving...") are written in present tense, which can read as current employment. Source: `scripts/build_site.py:261-264`. Suggest "Have managed / Have operated". |
| LinkedIn URL consistent | **FAIL** (profile repo) | Site, resume and generator use `.../in/jigyasusinghchouhan/` (`index.html:177,186`, `generate_resume.py:229`). Profile `README.md:6` and `README.md:318` use `.../in/jigyasusinghchouahn` (different spelling). At least one is wrong. Which is correct: NOT VERIFIED (LinkedIn blocked). |
| "Currently open to roles" consistent with status | PASS | `index.html` hero/contact copy |

## 3. AWS certification

| Check | Result | Evidence |
|---|---|---|
| Name, SAA-C03, AWS issuer, passed 5 Dec 2026 | PASS | `index.html:150`, JSON-LD `index.html:27` (`validFrom 2026-12-05`), `assets/site.js:55`, resume "Passed 5 December 2026" |
| No "In Progress" for SAA-C03 | PASS | grep `in progress` in the site repo: no matches. Profile `README.md:57,297` show SAA-C03 as certified. |
| No Udemy attribution | PASS | grep `udemy`: no matches in either repo |
| Credly link present and identical in all places | PASS | `index.html:27,150`, `scripts/build_site.py:19`, resume PDF link annotation (only clickable link in the PDF) |
| Credly badge "displayed correctly" | WARNING | The site shows only a text link ("Verify on Credly", `index.html:150`). No badge image is embedded. |
| Credly URL resolves and shows the right badge | **NOT VERIFIED** | `www.credly.com` blocked in the sandbox |
| Other certifications shown as "in progress" | WARNING | Profile `README.md:60-61` and `300-301` list DOP-C02 and CKA as "In progress". Not part of the checklist, but unverified and may be outdated. Confirm or remove. |

## 4. Project verification

Five required projects plus one academic project. All appear exactly once (no duplicates): `projects.html:51` (BreezeStay), `65` (Drishti), `79` (Sutra), `93` (Multi-Model AI), `107` (Django CI/CD), `121` (Timetable). Home page shows 5 cards linking to those anchors.

| Project | Description / contribution / stack | Live URL | GitHub link | Screenshots | Result |
|---|---|---|---|---|---|
| BreezeStay | PASS (matches resume: Next.js, TypeScript, Node.js, MongoDB, REST, JWT/RBAC, Docker, AWS EC2, Terraform, payments, AI) | `https://breezestay.in` linked (`projects.html:57`). Opens: NOT VERIFIED | none ("Source not public") | none | WARNING |
| Drishti Enterprise | PASS (matches resume) | `https://drishti.breezestay.in` linked. Opens: NOT VERIFIED | none | none | WARNING |
| Sutra Monitor | WARNING: description is deliberately generic; no implementation details because the repo was not inspected | `https://sutra.breezestay.in` linked. Opens: NOT VERIFIED | **none**, shown as "Repository link coming soon" (`projects.html:85`) although the project is described as open source (`scripts/projects_data.py:81,102`) | none | WARNING |
| Multi-Model AI Infrastructure | PASS (matches resume; model and company names intentionally removed per request) | n/a (internal) | none | none | WARNING |
| Django CI/CD Platform on AWS | PASS | n/a | none | none | WARNING |
| Timetable Generation System | PASS, verified against public repo (Django, genetic algorithm in README, Dockerfile, SQLite) | n/a | `https://github.com/Jigyasusinghchouhan/Timetable-Generation-System`: repo exists (listed in account); link not fetched | none | PASS |

Cross-cutting:

| Check | Result | Evidence |
|---|---|---|
| Screenshots or architecture diagrams for projects | **FAIL** | No images at all in `projects.html`; only text and "layer maps" (`projects.html:61-65` etc.) that are explicitly labelled "not a network or deployment diagram". No project screenshot exists in either repo. |
| Placeholder content | PASS | No "replace with / lorem / upload here" text. (Old placeholder diagram blocks were removed in the redesign.) |
| Unsupported uptime/performance claims | PASS | No `99.x%`, `24/7`, `100%` claims in site files. Only quantified claims: ~40% AWS cost (Rootle), ~50% deploy time (Django CI/CD), 15+/30+/18+/10+ counts, all from the resume. |
| ~50% figure has no stated measurement | WARNING | `index.html:73` and `scripts/projects_data.py` (Django CI/CD outcome). It is labelled "self-reported / approximate", but there is no before/after evidence. |
| Project ownership wording (independent vs employer) | PASS | Independent projects labelled "Independent" (`projects.html` badges); Multi-Model AI labelled "Professional work" without employer name |
| Sutra "open source" claim vs no repository | WARNING | `scripts/projects_data.py:81,102`; claim cannot be checked by a visitor |
| Resume vs repository: Timetable stack | **FAIL** | `generate_resume.py:383` and the PDF say "Python, MySQL, Docker...". The public repo uses SQLite (`M1/settings.py` `django.db.backends.sqlite3`) and `requirements.txt` has no MySQL driver. The website says SQLite, so site and resume disagree. |
| Responsive presentation | PASS | See section 8 |
| Broken links to projects (internal anchors) | PASS | All `projects.html#slug` anchors from `index.html` exist; filter and hash-open verified |
| External project URLs working | **NOT VERIFIED** | Network blocked |

## 5. Resume verification

File: `Jigyasu Singh Chouhan_2026.pdf` (7.6 KB, 2 pages, ReportLab, created 2026-12-05 21:02 UTC, last commit `43a31ff`).

| Check | Result | Evidence |
|---|---|---|
| Download link works (local) | PASS | `index.html:51,178,190` point to `Jigyasu%20Singh%20Chouhan_2026.pdf`, which exists at the repo root |
| Download works on the live site | NOT VERIFIED | Live site unreachable |
| PDF opens / text extractable | PASS | `pdfinfo` and `pdftotext` read it cleanly, single-column order preserved |
| Dates match the website | PASS | See section 2 |
| Experience consistent with website | PASS | Same roles, counts (18+/10+, 15+, ~40%, 30+, 10+, 5+) |
| SAA-C03 passed + Credly link | PASS | "Passed 5 December 2026" and the Credly URL (clickable) |
| Contact details / LinkedIn | PASS (resume) | Email, phone, `linkedin.com/in/jigyasusinghchouhan/`, GitHub, portfolio all present. Correct LinkedIn slug NOT VERIFIED (see section 2). |
| ATS-friendly | WARNING | Good: plain text, standard headings, no tables/images. Weak: PDF is untagged (`Tagged: no`), only the Credly URL is a real hyperlink (portfolio, GitHub, LinkedIn are plain text), and no live URLs for BreezeStay, Drishti or Sutra appear in the resume text. |
| Resume accuracy | FAIL | Timetable stack says MySQL (see section 4). |
| Model names in resume | WARNING (info) | `generate_resume.py:264,295,366` name specific LLMs. Fine for a resume, but note the website intentionally omits them, so the two differ by design. |

## 6. SEO and technical audit

| Check | Result | Evidence |
|---|---|---|
| Title tags | PASS | Unique per page (`index.html` 59 chars, `projects.html` 83 chars, 404 noindex). `projects.html` title is long and may truncate (WARNING, minor). |
| Meta description | WARNING | `index.html:7` is 231 characters (Google shows about 155-160). `projects.html` description is 174 characters. |
| Open Graph / Twitter | PASS | Present on all pages with `og:image` = `https://jigyasusinghchouhan.github.io/images/og-image.png` (file exists, 1200x630, 85 KB). Image URL live: NOT VERIFIED. |
| Canonical | PASS | Self-referencing on every page |
| sitemap.xml | PASS (source) | Lists `/` and `/projects.html`; WARNING (minor): no `<lastmod>`. Live availability and Search Console submission NOT VERIFIED. |
| robots.txt | PASS (source) | `Allow: /` plus sitemap reference. Live: NOT VERIFIED. |
| Structured data | PASS | JSON-LD parses on all pages: Person + credential (`index.html:27`), CollectionPage / BreadcrumbList / ItemList (`projects.html`). Rich-result validation by Google: NOT VERIFIED. |
| Image alt text | PASS | The only `<img>` (`index.html:44`) has alt text; decorative SVG icons are `aria-hidden` |
| Heading structure | PASS | One `h1` per page, ordered `h2`/`h3` |
| Internal links / anchors | PASS | No missing local file or fragment targets, no duplicate IDs |
| External links | NOT VERIFIED | 7 distinct external URLs (GitHub, LinkedIn, Credly, 3 project sites, Timetable repo) could not be fetched. All `target="_blank"` links carry `rel="noopener noreferrer"`. |
| Console errors / failed requests | PASS | 0 errors, 0 failed requests on all 3 pages at all 6 widths (only the Formspree POST was not exercised) |
| Contact form | NOT VERIFIED | Posts to Formspree (`index.html` form). Not submitted. |
| Lighthouse (local, mobile / desktop) | PASS | index: Perf 100/100, A11y 96/96, Best Practices 100/100, SEO 100/100. projects: Perf 100/100, **A11y 91/91**, BP 100, SEO 100. LCP 0.9 s mobile, CLS 0, TBT ≤ 40 ms. |
| Unnecessary JS/CSS | PASS | 14.5 KB CSS, 4.6 KB JS, no framework, no third-party requests (3-4 requests per page) |
| Image weight | WARNING | `images/about-me.png` is 715 KB (800x800 PNG) displayed at 88x88 at `index.html:44`. Lighthouse estimates ~695 KB savings. |
| Render-blocking CSS | WARNING (minor) | Lighthouse flags `assets/site.css` render-blocking (~130 ms mobile). Acceptable for 14 KB. |
| Tracked build junk | WARNING | `scripts/__pycache__/projects_data.cpython-313.pyc` is committed and `.gitignore` does not exclude `__pycache__`. |
| Google indexability | **NOT VERIFIED** | Source has no `noindex` on `index.html` or `projects.html`, `robots.txt` allows all, sitemap present. Whether Google has indexed the site, and whether Search Console has the sitemap, could not be checked. |

## 7. Accessibility and security

| Issue | Result | Evidence |
|---|---|---|
| Colour contrast (WCAG AA) | **FAIL** | Coral accent `#cf4129` on `#faf8f3` = 4.45:1 (needs 4.5:1) for `.eyebrow` (`assets/site.css:45`), inline links and "Projects/Resume" footer links; muted grey `--faint:#7b8794` = 3.2-3.7:1 on `.term-bar` (`site.css:64`), `.pipe-title` (`site.css:71`), `.fine` (`site.css:85`, `index.html:76`). Token defined at `site.css:5`. |
| Links distinguished only by colour | WARNING | `projects.html:136` GitHub link inside paragraph: 1.36:1 against surrounding text, no underline (`link-in-text-block`) |
| Accessible name mismatch | WARNING | Brand link `aria-label="Home"` hides visible text "Jigyasu Singh Chouhan": `index.html:32`, `projects.html:32`, `404.html:32`, `scripts/build_site.py:101` |
| Small touch targets | WARNING | Footer and contact links are 17-20 px tall at 390 px width (`index.html:175,177,178,187,190`). WCAG target size AA is 24 px. |
| Keyboard / skip link / focus | PASS | Skip link, `:focus-visible` outline, menu button has `aria-expanded` (verified toggling) |
| Reduced motion | PASS | `prefers-reduced-motion` disables animations |
| Script injection in the terminal | PASS | Typed `<img onerror=...>` was escaped; 0 injected elements |
| Third-party code / CDN | PASS | None loaded (only Formspree form action) |
| Exposed email address | WARNING (info) | The contact email is public in `index.html` (`mailto:`, 175/187) and in `assets/site.js` shell output. Expected for a portfolio, but it will be scraped. |
| Security headers | NOT VERIFIED | GitHub Pages controls headers; live response not inspectable |

## 8. Mobile and desktop responsiveness

PASS. `index.html`, `projects.html` and `404.html` were loaded at 320, 375, 390, 768, 1024 and 1440 px: no horizontal overflow at any width, no overflowing elements, mobile menu opens and sets `aria-expanded`, project filter shows 3 independent / 1 professional cards, and `#sutra-monitor` auto-opens its case study. Real-device testing: NOT VERIFIED.

## 9. Content consistency scan (repo-wide)

| Pattern | Result | Notes |
|---|---|---|
| `2.5+ years` | PASS | none found |
| `SAA-C03 In Progress` | PASS | none found |
| `Rootle Present` | PASS | none found |
| Outdated employment dates | PASS | all consistent |
| Outdated resume | PASS | PDF dated 2026-12-05 and contains passed-certification text; matches `generate_resume.py` |
| Placeholder text | PASS | none |
| Duplicate content | PASS | no duplicate projects or IDs. `scripts/build_site.py` and generated HTML intentionally duplicate text (generated files). |
| Unsupported uptime/performance claims | PASS | none in site files; none in profile README (`README.md:242` explicitly disclaims) |
| Incorrect project ownership | PASS | independent vs employer labelling is consistent |
| Leftover template files | PASS | `css/`, `js/`, `lib/`, `fonts/`, `scss/`, old styles removed; repo about 1.7 MB |
| Docs accuracy | PASS | `README.md`, `DEPLOYMENT.md`, `FEATURES.md` describe the current build |
| PDF, JSON, XML metadata | PASS | PDF title/subject/author correct; JSON-LD valid; sitemap valid XML |

## 10. Live deployment verification (GitHub vs Pages vs public site)

| Check | Result | Evidence |
|---|---|---|
| Local `HEAD` equals `origin/main` | PASS | both `755e5b3`, clean working tree |
| Pages build for latest commit succeeded | PASS (via API) | `pages build and deployment` run for `755e5b3`: `completed / success` (2026-12-05T21:25:48Z); deployment `8316051806` for `755e5b3` ended in state `success` (21:26:30Z) |
| Latest commit actually served publicly | **NOT VERIFIED** | The deployment API shows `755e5b3` deployed, but the public site could not be fetched, so deployed content, caching (Pages CDN typically caches ~10 minutes), missing assets and stale HTML were not compared |
| Pages settings (branch/source, custom domain, HTTPS enforced) | **NOT VERIFIED** | `/pages` API blocked by the sandbox proxy |
| Profile README repo is on the default branch | PASS | Latest profile changes pushed to `master` (default). Profile page rendering NOT VERIFIED. |

## 11. Prioritised recommended fixes (none applied)

**High**
1. **Fix the LinkedIn URL in the profile repo** (`README.md:6,318`): confirm the real profile slug and use the same one everywhere (site and resume use `jigyasusinghchouhan`).
2. **Correct the resume's Timetable stack** (`generate_resume.py:383`): replace MySQL with what the repo actually uses (SQLite), then regenerate the PDF.
3. **Verify the live site manually** (or allow the 5 hosts and re-run): site loads latest commit, resume downloads, Credly badge resolves, `breezestay.in`, `drishti.breezestay.in`, `sutra.breezestay.in` open, `robots.txt`, `sitemap.xml` and `images/og-image.png` return 200.
4. **Add real screenshots** (2-3 per project, optimised WebP/PNG) to `projects.html` case studies. Supply the images; they cannot be invented.
5. **Sutra:** supply the repository URL (or drop "open source" wording until it is public), then add verified implementation details and the GitHub link.

**Medium**
6. **Fix colour contrast** (`assets/site.css:5,45,64,71,85`): darken `--accent` text use to at least 4.5:1 (e.g. `#c03a23`) and `--faint` to about `#5f6c7a`; underline links in running text (`projects.html:136`).
7. **Past-tense skill bullets** (`index.html:83,84,86` via `scripts/build_site.py:261-264`) so nothing implies current Rootle employment.
8. **Compress `images/about-me.png`** (715 KB to about 40 KB as 176x176 WebP/JPEG).
9. **Trim `index.html` meta description** (`index.html:7`) to about 155 characters; shorten `projects.html` title/description.
10. **Embed the Credly badge image** (or a badge-style card) next to the verification link (`index.html:150`).
11. **Add project URLs to the resume** (BreezeStay, Drishti, Sutra) and make portfolio/GitHub/LinkedIn real hyperlinks; tag the PDF if possible.

**Low**
12. Remove the committed `scripts/__pycache__/` file and add `__pycache__/` to `.gitignore`.
13. Add `<lastmod>` to `sitemap.xml`; submit it in Google Search Console and request indexing.
14. Enlarge small touch targets in footer/contact links (min 24 px).
15. Resolve the brand link's accessible-name mismatch (`aria-label` should contain the visible text).
16. Confirm or remove "In progress" DOP-C02 and CKA claims in the profile README (`README.md:60-61,300-301`).
17. Provide a source for the "~50% faster deploys" figure or soften to "reduced deployment time".

## 12. Approval

No changes have been made to the website, resume or profile repo. Tell me which fixes to apply (for example "1, 2, 6, 7, 8, 12") and I will implement only those and re-verify.

## 13. Post-audit updates (applied after approval)

| Item | Change | Files |
|---|---|---|
| LinkedIn URL (section 2, FAIL) | All references now use `https://www.linkedin.com/in/jigyasusinghchouhan/` (no tracking parameters). Site, resume and generator already matched; the profile README was corrected. | `Jigyasusinghchouhan/README.md:6,318` |
| BreezeStay payments (new finding) | Removed "payment integration" and the "Payments" label. Case study and resume now say payments are handled through manual UPI or bank transfer with payment proof submitted for verification, and that no third-party payment gateway is integrated. Resume PDF regenerated. | `scripts/projects_data.py` (BreezeStay architecture and layers), `generate_resume.py:343`, `projects.html`, `Jigyasu Singh Chouhan_2026.pdf` |
| Sutra Monitor (section 4) | No repository link. The card now shows "Source on request" with the contact email instead of "Repository link coming soon". | `scripts/build_site.py`, `scripts/projects_data.py`, `projects.html` |

Still open from the audit: all other items, including the live-site checks that were NOT VERIFIED.
