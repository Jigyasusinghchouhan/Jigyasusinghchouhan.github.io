# Jigyasu Singh Chouhan — Portfolio

Static engineering portfolio published with GitHub Pages at <https://jigyasusinghchouhan.github.io/>.

## Local development

The site is served from `index.html`; there is no JavaScript build step.

```sh
python3 -m http.server 8000
```

Open <http://localhost:8000>. The page uses Tailwind CSS, Lucide, AOS, and web fonts from their hosted CDNs.

## Resume

`generate_resume.py` is the source for `Jigyasu Singh Chouhan_2026.pdf`. To regenerate the ATS-friendly PDF:

```sh
python3 -m pip install -r requirements-resume.txt
python3 generate_resume.py
```

The resume reflects approximately three years of experience from December 2023 and the AWS Certified Solutions Architect – Associate (SAA-C03), passed 5 December 2026. Credential verification: <https://www.credly.com/badges/4d9b1f2b-e49f-4742-b7d5-4d13f0afee01/public_url>.

## Portfolio content

The portfolio presents professional experience, skills, certifications, and the BreezeStay, Drishti Enterprise, Sutra Monitor, Multi-Model AI Infrastructure, Django CI/CD Platform on AWS, and Timetable Generation System projects. Project claims are limited to the information in the page and resume.
