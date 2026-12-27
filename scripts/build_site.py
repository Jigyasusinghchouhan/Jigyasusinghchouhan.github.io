#!/usr/bin/env python3
"""Generate the static site: index.html, projects.html, 404.html, sitemap.xml, robots.txt.

    python3 scripts/build_site.py

Styles live in assets/site.css and behaviour in assets/site.js (no CDN, no build tooling).
Project content lives in scripts/projects_data.py. Only state facts you can support.

The contact address is not stored in this script. It comes from the CONTACT_EMAIL
environment variable, or else from the mailto: link already published in index.html.
"""
import html
import json
import os
import re
from pathlib import Path

from projects_data import CATS, PROJECTS

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jigyasusinghchouhan.github.io"
CREDLY = "https://www.credly.com/badges/4d9b1f2b-e49f-4742-b7d5-4d13f0afee01/public_url"
LINKEDIN = "https://www.linkedin.com/in/jigyasusinghchouhan/"
GITHUB = "https://github.com/Jigyasusinghchouhan"
FORM = "https://formspree.io/f/mqazqjyl"
e = html.escape


def contact_address():
    env = os.environ.get("CONTACT_EMAIL")
    if env:
        return env
    found = re.search(r'mailto:([^"?]+)', (ROOT / "index.html").read_text())
    if not found:
        raise SystemExit("Set CONTACT_EMAIL (no mailto: link found in index.html).")
    return found.group(1)


CONTACT = contact_address()

ICONS = {
    "github": '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.4 5.4 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65S8.93 17.38 9 18v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "ext": '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    "down": '<path d="M12 15V3"/><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "lock": '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
}


def ic(name, cls=""):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def head(title, desc, path, extra=""):
    url = f"{SITE}/{path}"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Jigyasu Singh Chouhan">
<meta name="theme-color" content="#fff8ef">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Jigyasu Singh Chouhan">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Jigyasu Singh Chouhan, DevOps, Platform and SRE Engineer">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/images/og-image.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='22' fill='%23c2410c'/%3E%3Ctext x='50' y='70' font-size='62' font-family='sans-serif' font-weight='900' text-anchor='middle' fill='%2304121a'%3EJ%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/site.css">
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div id="reel-progress" aria-hidden="true"></div>
'''


def nav(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''<header class="nav"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Home"><span class="logo">J</span><span>Jigyasu Singh Chouhan</span></a>
  <nav class="links" id="nav-links" aria-label="Primary">
    {a("index.html#about", "About", "about")}{a("index.html#skills", "Skills", "skills")}{a("projects.html", "Projects", "projects")}{a("index.html#experience", "Experience", "experience")}{a("index.html#contact", "Contact", "contact")}
  </nav>
  <div style="display:flex;gap:8px">
    <button class="icon-btn menu-btn" id="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav-links">{ic("menu")}</button>
  </div>
</div></header>
'''


def footer():
    return f'''<footer><div class="wrap">
  <div class="social">
    <a href="{GITHUB}" target="_blank" rel="noopener noreferrer" aria-label="GitHub">{ic("github")}</a>
    <a href="{LINKEDIN}" target="_blank" rel="me noopener noreferrer" aria-label="LinkedIn">{ic("linkedin")}</a>
    <a href="mailto:{CONTACT}" aria-label="Email">{ic("mail")}</a>
  </div>
  <p>&copy; 2026 Jigyasu Singh Chouhan &middot; Built with HTML, CSS and a healthy fear of Friday deploys.</p>
  <p><a href="projects.html">Projects</a> &middot; <a href="Jigyasu%20Singh%20Chouhan_2026.pdf">Resume (PDF)</a></p>
</div></footer>
<script src="assets/site.js" defer></script>
</body>
</html>
'''


def tags(items):
    return "".join(f'<span class="tag">{e(t)}</span>' for t in items)


def badge(p):
    name, _, _ = CATS[p["cat"]]
    return f'<span class="badge b-{p["cat"]}">{e(name)}</span>'


def featured_card(p, i=0):
    mark = {"breezestay": "B", "drishti-enterprise": "D", "sutra-monitor": "S", "multi-model-ai-infrastructure": "M", "django-cicd-aws": "CI"}.get(p["slug"], p["name"][0])
    return f'''<a class="card poster rv pg{i % 5}" href="projects.html#{p["slug"]}">
  <div class="art" aria-hidden="true"><span>{mark}</span></div><div class="body">
  {badge(p)}
  <h3>{e(p["name"])}</h3>
  <div class="role">{e(p["role"])}</div>
  <p style="margin:0;color:var(--muted)">{e(p["purpose"])}</p>
  <div class="tags">{tags(p["tags"][:5])}</div>
  <span class="more">Read case study {ic("arrow")}</span></div>
</a>'''


TERM_LINES = [
    ("$ whoami", "jigyasu  (devops, platform, sre, gpu whisperer)"),
    ("$ cat /etc/motto", "automate everything that introduces human error"),
    ("$ kubectl get coffee", 'error: the server doesn\'t have a resource type "coffee"'),
    ("$ ./deploy.sh --day=friday", "nice try. fridays are for reading dashboards, not shipping."),
    ("$ vllm serve --multi-model", "all models loaded. the GPU is fine. the GPU is always fine."),
    ("$ echo $STATUS", "DevOps Engineer @ Sigma Solve (present). Open to Pune, Ahmedabad, Bangalore, Remote."),
]
STAGES = ["git push", "build", "test", "sonarqube", "docker", "deploy", "prod"]

SKILLS = [
    ("Cloud", ["AWS (EC2, ECS, EKS, S3, RDS, ALB, VPC, IAM, Route53, CloudWatch)", "Azure", "Cloudflare"]),
    ("CI/CD & IaC", ["Jenkins", "GitHub Actions", "GitLab CI/CD", "Terraform", "SonarQube", "Maven", "Git", "Bitbucket"]),
    ("Containers", ["Docker", "Kubernetes", "AWS ECS / EKS", "NGINX"]),
    ("Observability", ["Prometheus", "Grafana", "CloudWatch", "New Relic"]),
    ("Web, Linux & Networking", ["Linux", "NGINX", "Apache Tomcat", "Cloudflare", "SSL/TLS", "DNS", "VPN"]),
    ("AI Infrastructure", ["vLLM", "GPU infrastructure", "CUDA", "Multi-model serving", "Inference benchmarking"]),
    ("Distributed Systems", ["Redis", "RabbitMQ", "Celery", "Event-driven design", "Async workers"]),
    ("Security & Compliance", ["DevSecOps", "IAM roles & policies", "Secrets management", "Git branch protection", "ISO 27001 / ISMS / SOC 2 support", "Disaster recovery"]),
    ("Languages & Data", ["Python", "Bash", "TypeScript", "YAML", "SQL", "PostgreSQL", "MySQL", "SQL Server", "MongoDB", "Backup & restore"]),
]

EXPERIENCE = [
    ("DEC 2026 — PRESENT", "DevOps Engineer", "Sigma Solve, Inc.",
     ["Rejoined Sigma Solve in December 2026, back where my DevOps career started in November 2023.",
      "Present work: CI/CD pipelines and AWS infrastructure."],
     ["AWS", "CI/CD"]),
    ("NOV 2025 — DEC 2026", "Associate DevOps Engineer", "Rootle AI (Rootle Voconv Private Limited)",
     ["Operated cloud, hybrid and GPU infrastructure for production AI and platform workloads.",
      "Managed AWS and hybrid infrastructure supporting 18+ production and 10+ staging servers.",
      "Operated GPU-based vLLM inference for several open-weight LLMs, benchmarking latency, throughput, utilisation and cost.",
      "Built asynchronous Redis, RabbitMQ and Celery workflows; automated 15+ production deployments and reduced AWS costs by about 40%.",
      "Delivered observability, access governance, database recovery and audit support for ISO 27001 and SOC 2 initiatives."],
     ["AWS", "vLLM", "GPU ops", "Jenkins", "GitHub Actions"]),
    ("JUL 2025 — OCT 2025", "DevOps Engineer", "Vrinsoft Technology Pvt. Ltd.",
     ["Supported infrastructure and deployments for 5+ production applications on AWS.",
      "Built CI/CD pipelines with Jenkins, GitHub Actions and GitLab CI/CD, including standardised build, test, deploy and rollback workflows.",
      "Implemented AWS ECS and Auto Scaling, added SonarQube quality gates and managed Docker production deployments."],
     ["AWS ECS", "Jenkins", "Docker", "SonarQube"]),
    ("NOV 2023 — JUN 2025", "DevOps Engineer", "Sigma Solve, Inc. (first stint)",
     ["Delivered DevOps and infrastructure work across 30+ client projects, with 10+ production deployments and support for 10+ live applications.",
      "Designed CI/CD and release workflows for Python, Node.js, PHP, .NET, AI/ML and JavaScript applications.",
      "Deployed distributed services and configured Grafana, Prometheus, CloudWatch and New Relic, DevSecOps controls and database operations."],
     ["GitLab CI", "Prometheus", "Grafana", "SonarQube"]),
]

PERSON_LD = {
    "@context": "https://schema.org", "@type": "Person", "@id": SITE + "/#person", "name": "Jigyasu Singh Chouhan", "url": SITE + "/",
    "image": SITE + "/images/about-me.png", "jobTitle": "DevOps Engineer at Sigma Solve; DevOps, Platform & SRE Engineer; Founder & Sole Engineer of BreezeStay", "worksFor": {"@type": "Organization", "name": "Sigma Solve"},
    "description": "DevOps Engineer at Sigma Solve (present, rejoined December 2026) and Founder & Sole Engineer of BreezeStay, with experience in AWS, Azure, Kubernetes, DevSecOps, compliance and production AI infrastructure.",
    "sameAs": [GITHUB, LINKEDIN, CREDLY],
    "alternateName": ["Jigyasu Chouhan", "Jigyasu Singh Chouhan DevOps Engineer"],
    "knowsLanguage": ["en", "hi"],
    "workLocation": [{"@type": "Place", "name": "Pune, Maharashtra, India"}, {"@type": "Place", "name": "Ahmedabad, Gujarat, India"},
                     {"@type": "Place", "name": "Bangalore, Karnataka, India"}, {"@type": "Place", "name": "Remote"}],
    "hasOccupation": {"@type": "Occupation", "name": "DevOps Engineer", "occupationLocation": [
        {"@type": "City", "name": "Pune"}, {"@type": "City", "name": "Ahmedabad"}, {"@type": "City", "name": "Bangalore"}]},
    "knowsAbout": ["AWS", "Microsoft Azure", "Kubernetes", "Terraform", "DevSecOps", "CI/CD", "ISO 27001", "SOC 2", "vLLM", "Redis", "RabbitMQ", "Celery"],
    "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "AWS Certified Solutions Architect - Associate (SAA-C03)",
                      "credentialCategory": "Professional Certification", "validFrom": "2026-12-05",
                      "recognizedBy": {"@type": "Organization", "name": "Amazon Web Services (AWS)"}, "url": CREDLY},
}


INTRO_JS = ('<script>try{if(!sessionStorage.getItem("intro")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)'
            'document.documentElement.classList.add("intro-on")}catch(e){}</script>')

INTRO_HTML = ('<div id="intro"><div class="curtain l"></div><div class="curtain r"></div>'
              '<div class="leader"><div class="sweep"></div><div class="count">3</div></div>'
              '<div class="title"><small>A feature presentation</small><b>Jigyasu Singh Chouhan</b><small style="margin:12px 0 0">DevOps &middot; Platform &middot; SRE</small></div>'
              '<button class="skipbtn" type="button" aria-label="Skip intro">Skip intro &rsaquo;</button></div>')


def slate(n, name, take="1"):
    return (f'<div class="slate"><span class="stick"></span><div class="row"><span>Scene <em>{n}</em></span>'
            f'<span>{name}</span><span>Take {take}</span></div></div>')


def index_page():
    desc = ("Jigyasu Singh Chouhan: DevOps, Platform & SRE Engineer at Sigma Solve, AWS Certified, Founder of BreezeStay. "
            "Open to DevOps conversations in Pune, Ahmedabad, Bangalore and remote. Projects, resume, LinkedIn, GitHub.")
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Jigyasu Singh Chouhan", "url": SITE + "/",
               "inLanguage": "en", "about": {"@id": SITE + "/#person"}}
    page_ld = {"@context": "https://schema.org", "@type": "ProfilePage", "url": SITE + "/", "name": "Jigyasu Singh Chouhan, DevOps Engineer",
               "mainEntity": {"@id": SITE + "/#person"}}
    out = head("Jigyasu Singh Chouhan | DevOps Engineer, Pune & Ahmedabad", desc, "",
               INTRO_JS + "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in (PERSON_LD, site_ld, page_ld)))
    out += INTRO_HTML + nav("")
    marq = "".join(f"<span>{t}</span>" for t in ["AWS","Kubernetes","Terraform","Docker","Jenkins","GitHub Actions","GitLab CI","Prometheus","Grafana","Python","Bash","Redis","RabbitMQ","vLLM","Azure","SonarQube"])
    term = "".join(
        f'<div class="l l{i}"><span class="c">{e(c)}</span><span class="o">{e(o)}</span></div>' for i, (c, o) in enumerate(TERM_LINES))
    stages = '<div class="stage-line"></div>'.join(
        f'<div class="stage" style="--i:{i}">{e(s)}</div>' for i, s in enumerate(STAGES))
    skills = "".join(f'<div class="card skill rv"><h3>{e(n)}</h3><div class="tags">{tags(items)}</div></div>' for n, items in SKILLS)
    featured = "".join(featured_card(p, i) for i, p in enumerate(q for q in PROJECTS if q["slug"] != "timetable-generation-system"))
    exp = "".join(
        f'<div class="tl-item{" now" if i == 0 else ""} rv"><div class="tl-date">{d}</div><h3>{e(r)}{'<span class="present">NOW PLAYING</span>' if i == 0 else ""}</h3><div class="co">{e(c)}</div>'
        f'<ul class="ticks">{"".join(f"<li><span>{e(b)}</span></li>" for b in bl)}</ul>'
        f'<div class="tags" style="margin-top:12px">{tags(tg)}</div></div>'
        for i, (d, r, c, bl, tg) in enumerate(EXPERIENCE))
    out += f'''<main id="main">
<section class="hero"><div class="beam" aria-hidden="true"></div><canvas id="motes" aria-hidden="true"></canvas><div class="wrap">
  <div class="hero-grid">
    <div>
      <div class="presents">A DevOps feature presentation</div>
      <img class="avatar" src="images/about-me.png" width="92" height="92" alt="Portrait of Jigyasu Singh Chouhan">
      <h1><span class="title-line"><span class="grad" style="--td:.3s">Jigyasu</span></span> <span class="title-line"><span class="grad" style="--td:.5s">Singh Chouhan</span></span></h1>
      <p class="role">DevOps, Platform &amp; SRE Engineer, currently at <b>Sigma Solve</b>, and Founder &amp; Sole Engineer of <b>BreezeStay</b>. I design, build, deploy and operate real systems on AWS.</p>
      <div class="typed" aria-hidden="true">$ <span>automate --everything --pray-never</span></div>
      <div class="cta">
        <a class="btn primary" href="projects.html">View projects {ic("arrow")}</a>
        <a class="btn amber" href="https://breezestay.in" target="_blank" rel="noopener noreferrer">BreezeStay</a>
        <a class="btn" href="Jigyasu%20Singh%20Chouhan_2026.pdf">{ic("down")} Resume</a>
        <a class="btn" href="#contact">{ic("mail")} Contact</a>
      </div>
      <div class="chips"><span class="chip live">Present: Sigma Solve (rejoined Dec 2026)</span><span class="chip">AWS Certified Solutions Architect &ndash; Associate</span><span class="chip">Pune &middot; Ahmedabad &middot; Bangalore &middot; Remote</span></div>
    </div>
    <div class="scene" aria-hidden="true">
      <div class="world">
        <div class="slab s1"><i></i><i></i><i></i><i></i><b>Cloud &middot; AWS &middot; Azure</b></div>
        <div class="slab s2"><i></i><i></i><i></i><i></i><b>Containers &middot; K8s</b></div>
        <div class="slab s3"><i></i><i></i><i></i><i></i><b>CI/CD &middot; IaC</b></div>
        <div class="slab s4"><i></i><i></i><i></i><i></i><b>Observe &middot; Secure</b></div>
        <div class="cube-pos c1"><div class="cube" style="--cd:-1s"><span>K8s</span><span>AWS</span><span>Git</span><span>TF</span><span>CI</span><span>Py</span></div></div>
        <div class="cube-pos c2"><div class="cube" style="--cd:-4s"><span>Linux</span><span>Docker</span><span>Grafana</span><span>Redis</span><span>vLLM</span><span>Bash</span></div></div>
        <div class="cube-pos c3"><div class="cube" style="--cd:-7s"><span>IAM</span><span>VPC</span><span>EC2</span><span>S3</span><span>ECS</span><span>RDS</span></div></div>
      </div>
      <div class="hint">move your cursor to orbit &middot; click to explode the stack</div>
    </div>
  </div>
  <div class="term" aria-label="Animated terminal" style="margin-top:34px">
    <div class="term-bar"><i></i><i></i><i></i><span style="margin:0 auto">jigyasu@platform-eng: ~</span></div>
    <div class="term-body">{term}</div>
  </div>
  <div class="pipe" role="img" aria-label="Animated pipeline from git push to production">
    <div class="pipe-title">commit to production, no humans harmed</div>
    <div class="stages">{stages}</div>
    <div class="pipe-cap">all stages green. nobody touched the console. go get chai.</div>
  </div>
</div></section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marq}{marq}</div></div>

<section style="padding-top:34px;padding-bottom:20px"><div class="wrap">
  <div class="stats rv">
    <div class="stat"><b class="grad">18+ / 10+</b><span>production / staging servers managed</span></div>
    <div class="stat"><b class="grad" data-count="15" data-suf="+">15+</b><span>production deployments automated</span></div>
    <div class="stat"><b class="grad" data-count="40" data-pre="~" data-suf="%">~40%</b><span>AWS cost reduction through right-sizing and governance</span></div>
    <div class="stat"><b class="grad" data-count="50" data-pre="~" data-suf="%">~50%</b><span>faster deploys in my Django CI/CD project</span></div>
    <div class="stat"><b class="grad" data-count="30" data-suf="+">30+</b><span>client projects delivered</span></div>
  </div>
  <p class="fine">Figures come from my resume and are approximate where marked. Server counts and cost savings are from a past employer role; the ~50% figure is self-reported from an independent project.</p>
</div></section>

<section style="padding-top:20px;padding-bottom:20px"><div class="wrap">
  <div class="featured rv">
    <span class="badge b-independent">Featured &middot; Independent</span>
    <h2>BreezeStay: <span class="grad">renting without the broker</span></h2>
    <p>I am the <b>Founder &amp; Sole Engineer</b> of BreezeStay: zero-brokerage, owner-authorised flats, rooms and PGs with flatmate matching. The fee is clear before booking and there are no fake listings. I design, build, deploy and operate it end to end, alongside my DevOps role at Sigma Solve.</p>
    <p class="honest">Honest status: the first owner-authorised pilot home in Pune is being prepared. No homes are open for booking yet.</p>
    <div class="cta" style="margin-bottom:0;position:relative">
      <a class="btn amber" href="https://breezestay.in" target="_blank" rel="noopener noreferrer">Visit breezestay.in</a>
      <a class="btn" href="projects.html#breezestay">Read the case study</a>
    </div>
    <div class="tags"><span class="tag">Next.js</span><span class="tag">TypeScript</span><span class="tag">Node.js</span><span class="tag">MongoDB</span><span class="tag">Docker</span><span class="tag">AWS</span><span class="tag">Terraform</span></div>
  </div>
</div></section>

<section id="about"><svg class="reel" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="56"/><circle cx="60" cy="60" r="10"/><circle cx="60" cy="24" r="12"/><circle cx="60" cy="96" r="12"/><circle cx="24" cy="60" r="12"/><circle cx="96" cy="60" r="12"/></svg><div class="wrap">
  <div class="sec-head rv">{slate("01","about")}<h2>Engineer who ships <span class="grad">and operates</span></h2><p>About three years of hands-on DevOps and Platform Engineering, from November 2023 to today, now back at Sigma Solve where I started.</p></div>
  <div class="two">
    <div class="card rv"><ul class="ticks">
      <li><span>Manage production infrastructure across <b>AWS and Azure</b> with Docker, Kubernetes, Terraform and Infrastructure as Code.</span></li>
      <li><span>Built and operated CI/CD with <b>Jenkins, GitHub Actions and GitLab CI/CD</b>, with a focus on DevSecOps and cloud security.</span></li>
      <li><span>Used monitoring and observability tooling, and supported infrastructure controls for <b>ISO 27001 and SOC 2</b>.</span></li>
      <li><span>Operated GPU-based <b>vLLM</b> serving and distributed workloads with Redis, RabbitMQ and Celery.</span></li>
      <li><span>Founded <b>BreezeStay</b> and built <b>Drishti Enterprise</b> and <b>Sutra Monitor</b> independently.</span></li>
    </ul></div>
    <div class="grid">
      <div class="card rv"><h3 class="mono" style="font-size:.95rem;color:var(--accent-dark)">Production experience</h3><ul class="ticks"><li>Incident handling and P1/P2 support</li><li>High availability and auto-scaling</li><li>Reliability engineering</li><li>Production infrastructure ownership</li></ul></div>
      <div class="card rv"><h3 class="mono" style="font-size:.95rem;color:var(--accent-dark)">Current focus</h3><ul class="ticks"><li>AI infrastructure and GPU optimisation</li><li>Platform engineering</li><li>DevSecOps integration</li><li>Scalable distributed systems</li></ul></div>
    </div>
  </div>
</div></section>

<section id="skills"><div class="wrap">
  <div class="sec-head rv">{slate("02","skills")}<h2>Technical arsenal</h2><p>What I use day to day, grouped by job to be done.</p></div>
  <div class="grid g3">{skills}</div>
</div></section>

<section id="flow"><div class="wrap">
  <div class="sec-head rv">{slate("--","interlude")}<h2>The loop <span class="grad">I work in</span></h2><p>An illustration of the delivery loop and a typical request path. These are generic diagrams to show how I think about systems, not diagrams of a specific production system.</p></div>
  <div class="diag">
    <div class="card rv"><h3 class="mono" style="font-size:.95rem">Continuous delivery loop</h3>
      <ol class="steps" aria-label="Delivery loop steps">{"".join(f'<li style="--i:{i}">{n}</li>' for i, n in enumerate(["Plan","Code","Build","Test","Release","Deploy","Operate","Monitor"]))}</ol>
      <svg class="loopsvg" viewBox="30 36 500 190" role="img" aria-label="Infinity-shaped delivery loop: plan, code, build, release, deploy, operate">
        <path class="lp-path" d="M280,130 C340,40 500,40 500,130 C500,220 340,220 280,130 C220,40 60,40 60,130 C60,220 220,220 280,130 Z"/>
        <circle class="runner" r="9"/>
        <g class="lp" style="--i:0"><rect x="136" y="48" width="68" height="28" rx="14"/><text x="170" y="67" text-anchor="middle">Plan</text></g><g class="lp" style="--i:1"><rect x="28" y="116" width="68" height="28" rx="14"/><text x="62" y="135" text-anchor="middle">Code</text></g><g class="lp" style="--i:2"><rect x="136" y="184" width="68" height="28" rx="14"/><text x="170" y="203" text-anchor="middle">Build</text></g><g class="lp" style="--i:3"><rect x="356" y="48" width="68" height="28" rx="14"/><text x="390" y="67" text-anchor="middle">Release</text></g><g class="lp" style="--i:4"><rect x="464" y="116" width="68" height="28" rx="14"/><text x="498" y="135" text-anchor="middle">Deploy</text></g><g class="lp" style="--i:5"><rect x="356" y="184" width="68" height="28" rx="14"/><text x="390" y="203" text-anchor="middle">Operate</text></g>
        <text x="280" y="136" text-anchor="middle" class="mid">test &amp; monitor</text>
      </svg></div>
    <div class="card rv"><h3 class="mono" style="font-size:.95rem">A request, end to end (illustrative)</h3>
      <svg class="flowsvg flowh" viewBox="0 0 900 190" role="img" aria-label="Request path: users, DNS and CDN, load balancer, app containers, database">
        <path class="rail" d="M70,90 L830,90"/>
        <g class="nd" style="--i:0"><rect x="8" y="62" width="124" height="56" rx="14"/><text x="70" y="96" text-anchor="middle">Users</text></g><g class="nd" style="--i:1"><rect x="188" y="62" width="124" height="56" rx="14"/><text x="250" y="96" text-anchor="middle">DNS + CDN</text></g><g class="nd" style="--i:2"><rect x="388" y="62" width="124" height="56" rx="14"/><text x="450" y="96" text-anchor="middle">Load balancer</text></g><g class="nd" style="--i:3"><rect x="588" y="62" width="124" height="56" rx="14"/><text x="650" y="96" text-anchor="middle">App containers</text></g><g class="nd" style="--i:4"><rect x="768" y="62" width="124" height="56" rx="14"/><text x="830" y="96" text-anchor="middle">Database</text></g>
        <circle class="pk" style="--d:0.0s" r="7"/><circle class="pk" style="--d:1.4s" r="7"/><circle class="pk" style="--d:2.8s" r="7"/><circle class="pk" style="--d:4.199999999999999s" r="7"/>
        <g class="mon"><path d="M450,128 L450,168" /><text x="450" y="184" text-anchor="middle">logs &amp; metrics</text></g>
      </svg>
      <svg class="flowsvg flowv" viewBox="0 0 330 560" role="img" aria-label="Request path: users, DNS and CDN, load balancer, app containers, database">
        <path class="rail" d="M115,47 L115,527"/>
        <g class="nd" style="--i:0"><rect x="30" y="20" width="170" height="54" rx="14"/><text x="115" y="53" text-anchor="middle">Users</text></g><g class="nd" style="--i:1"><rect x="30" y="128" width="170" height="54" rx="14"/><text x="115" y="161" text-anchor="middle">DNS + CDN</text></g><g class="nd" style="--i:2"><rect x="30" y="236" width="170" height="54" rx="14"/><text x="115" y="269" text-anchor="middle">Load balancer</text></g><g class="nd" style="--i:3"><rect x="30" y="344" width="170" height="54" rx="14"/><text x="115" y="377" text-anchor="middle">App containers</text></g><g class="nd" style="--i:4"><rect x="30" y="452" width="170" height="54" rx="14"/><text x="115" y="485" text-anchor="middle">Database</text></g>
        <circle class="pk pkv" style="--d:0.0s" r="7"/><circle class="pk pkv" style="--d:1.4s" r="7"/><circle class="pk pkv" style="--d:2.8s" r="7"/><circle class="pk pkv" style="--d:4.199999999999999s" r="7"/>
        <g class="mon"><path d="M200,367 L262,367"/><text x="265" y="371" text-anchor="start">logs &amp;</text><text x="265" y="387" text-anchor="start">metrics</text></g>
      </svg></div>
  </div>
</div></section>

<section id="projects"><div class="wrap">
  <div class="sec-head rv">{slate("03","projects")}<h2>Systems I have built and operated</h2><p>Independent products are kept separate from employer work. Each card opens a case study with architecture, challenges and what the evidence supports.</p></div>
  <div class="grid g3 p5">{featured}</div>
  <p style="text-align:center;margin-top:32px"><a class="btn primary" href="projects.html">View all projects and case studies {ic("arrow")}</a></p>
</div></section>

<section id="experience"><div class="wrap">
  <div class="sec-head rv">{slate("04","experience")}<h2>Professional timeline</h2></div>
  <div class="tl">{exp}</div>
</div></section>

<section id="certifications"><div class="wrap">
  <div class="sec-head rv">{slate("05","certifications")}<h2>Credentials</h2></div>
  <div class="grid g3">
    <div class="card rv"><span class="badge b-independent">Certified</span><h3>AWS Certified Solutions Architect &ndash; Associate (SAA-C03)</h3><p style="color:var(--muted);margin:0">Amazon Web Services &middot; Passed 5 December 2026</p><a class="more" href="{CREDLY}" target="_blank" rel="noopener noreferrer">Verify on Credly {ic("ext")}</a></div>
    <div class="card rv"><span class="badge b-academic">Graduate</span><h3>AWS Academy Cloud Architecting</h3><p style="color:var(--muted);margin:0">AWS Academy</p></div>
    <div class="card rv"><span class="badge b-academic">Completed</span><h3>AWS Cloud Technical Essentials</h3><p style="color:var(--muted);margin:0">edX / AWS</p></div>
  </div>
</div></section>

<section id="shell"><div class="wrap">
  <div class="sec-head rv">{slate("06","shell")}<h2>Poke around the terminal</h2><p>A tiny shell, because every DevOps portfolio needs one. Try <code class="mono">help</code>, <code class="mono">joke</code> or <code class="mono">coffee</code>.</p></div>
  <div class="shell rv">
    <div class="term-bar"><i style="background:#cfc8b8"></i><i style="background:#cfc8b8"></i><i style="background:#cfc8b8"></i><span style="margin-left:auto;margin-right:auto">jigyasu@platform-eng: ~</span></div>
    <div class="shell-body"><div class="out">Welcome. Type <b>help</b> to see commands.</div><div id="shell-out"></div></div>
    <label class="shell-in"><span>$</span><input id="shell-input" type="text" autocomplete="off" spellcheck="false" aria-label="Terminal command" placeholder="help"></label>
  </div>
</div></section>

<section id="contact"><div class="wrap">
  <div class="sec-head rv">{slate("07","contact")}<h2>Let&rsquo;s build something reliable</h2><p>Open to DevOps, Platform and SRE roles. Reach out about cloud infrastructure, DevSecOps or production AI infrastructure.</p></div>
  <div class="two">
    <form class="card rv" action="{FORM}" method="POST">
      <label>Name<input name="name" type="text" required autocomplete="name"></label>
      <label>Email<input name="email" type="email" required autocomplete="email"></label>
      <label>Message<textarea name="message" rows="5" required></textarea></label>
      <button class="btn primary" type="submit" style="justify-content:center">Send message {ic("arrow")}</button>
    </form>
    <div class="card rv kv">
      <div><b>Email</b><a href="mailto:{CONTACT}">{CONTACT}</a></div>
      <div><b>Location</b>Pune, India (available for remote)</div>
      <div><b>Links</b><a href="{LINKEDIN}" target="_blank" rel="me noopener noreferrer">LinkedIn</a> &middot; <a href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub</a></div>
      <div><b>Resume</b><a href="Jigyasu%20Singh%20Chouhan_2026.pdf">Download PDF</a></div>
    </div>
  </div>
</div></section>
<div class="theend wrap"><big aria-hidden="true">THE END</big><small>thanks for watching &middot; no incidents were harmed</small></div>
</main>
'''
    return out + footer()


def links_for(p):
    out = []
    if p["live"]:
        host = p["live"].replace("https://", "").rstrip("/")
        out.append(f'<a class="btn primary" href="{e(p["live"])}" target="_blank" rel="noopener noreferrer">Live site: {e(host)} {ic("ext")}</a>')
    if p["repo"]:
        out.append(f'<a class="btn" href="{e(p["repo"])}" target="_blank" rel="noopener noreferrer">{ic("github")} Source on GitHub</a>')
    elif p["slug"] == "sutra-monitor":
        out.append(f'<a class="btn" href="mailto:{CONTACT}">{ic("mail")} Source on request: {CONTACT}</a>')
    else:
        out.append(f'<span class="pill">{ic("lock")} Source not public</span>')
    return "".join(out)


def li(items):
    return "".join(f"<li><span>{e(i)}</span></li>" for i in items)


def project_card(p):
    layers = "".join(f'<div class="layer"><b>{e(n)}</b><div class="tags">{tags(cs)}</div></div>' for n, cs in p["layers"])
    return f'''<article id="{p["slug"]}" class="card proj rv" data-category="{p["cat"]}">
  {badge(p)} <span class="role" style="margin-left:8px">Role: {e(p["role"])}</span>
  <h2>{e(p["name"])}</h2>
  <p class="purpose">{e(p["purpose"])}</p>
  <p class="sum">{e(p["summary"])}</p>
  <div class="tags">{tags(p["tags"])}</div>
  <div class="links-row">{links_for(p)}</div>
  <details class="case"><summary><span>Case study: architecture, challenges and evidence</span>{ic("chev")}</summary>
    <div class="case-body">
      <div><section><h3>My role and contribution</h3><ul>{li(p["contribution"])}</ul></section><br><section><h3>Architecture and implementation</h3><ul>{li(p["architecture"])}</ul></section></div>
      <div><section><h3>Key technical challenges</h3><ul>{li(p["challenges"])}</ul></section><br><section><h3>Engineering outcomes</h3><ul>{li(p["outcomes"])}</ul></section><br><section><h3>Evidence basis</h3><p class="ev">{e(p["evidence"])}</p></section></div>
      <div class="case-wide"><h3>Stack at a glance</h3><div class="layers" role="img" aria-label="Layer map of {e(p["name"])}">{layers}</div><p class="ev" style="margin-top:8px">Layer map derived from the stack and my description of the project. It is not a network or deployment diagram.</p></div>
    </div>
  </details>
</article>'''


def projects_page():
    title = "Projects & Case Studies | Jigyasu Singh Chouhan, DevOps & Platform Engineer"
    desc = ("Engineering case studies by Jigyasu Singh Chouhan: BreezeStay, Drishti Enterprise, Sutra Monitor, "
            "multi-model GPU inference infrastructure and a Django CI/CD platform on AWS.")
    url = f"{SITE}/projects.html"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": title, "description": desc,
         "author": {"@type": "Person", "@id": SITE + "/#person", "name": "Jigyasu Singh Chouhan", "url": SITE + "/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Projects", "item": url}]},
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{url}#{p['slug']}", "name": p["name"]} for i, p in enumerate(PROJECTS)]}]}
    out = head(title, desc, "projects.html", f'<script type="application/ld+json">{json.dumps(ld)}</script>')
    out += nav("projects")
    filters = "".join(
        f'<button type="button" class="filter-btn" data-filter="{k}" aria-pressed="false">{l}</button>'
        for k, l in [("all", "All"), ("independent", "Independent"), ("handson", "Hands-on"), ("professional", "Professional"), ("academic", "Academic")])
    cards = "".join(project_card(p) for p in PROJECTS)
    out += f'''<main id="main">
<section class="hero" style="padding-bottom:24px"><div class="wrap" style="text-align:center">
  <div class="eyebrow">projects</div>
  <h1><span class="grad">Projects &amp; case studies</span></h1>
  <p class="note">Systems I have designed, built, deployed and operated. Each one is labelled by where it came from, so employer work and independent work are never mixed up.</p>
  <div class="grid g2" style="max-width:860px;margin:26px auto 0;text-align:left">
    <div class="card"><b style="color:var(--accent-dark)">Independent</b><p style="margin:6px 0 0;color:var(--muted)">BreezeStay, Drishti Enterprise and Sutra Monitor are my own products. They are not employer projects.</p></div>
    <div class="card"><b style="color:#14532d">Professional</b><p style="margin:6px 0 0;color:var(--muted)">Work done in an employer role is marked as professional, without company details. Internal systems have no public code, and figures appear only where I can support them.</p></div>
  </div>
  <div class="filters" role="group" aria-label="Filter projects by origin">{filters}</div>
</div></section>
<section style="padding-top:24px"><div class="wrap grid" id="project-list">{cards}</div></section>
<section style="padding-top:0"><div class="wrap"><p class="note">More code lives on <a href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub</a>. I only list repositories that contain real implementations, so empty repositories, README-only projects and coursework are left out.</p><p class="note"><a href="index.html">&larr; Back to portfolio</a></p></div></section>
</main>
'''
    return out + footer()


def not_found():
    out = head("Page not found | Jigyasu Singh Chouhan", "This page could not be found.", "404.html", '<meta name="robots" content="noindex">')
    out = out.replace('href="assets/site.css"', 'href="/assets/site.css"')
    out += nav("").replace('href="index.html', 'href="/index.html').replace('href="projects.html', 'href="/projects.html')
    out += f'''<main id="main"><section class="hero"><div class="wrap" style="text-align:center">
<div class="eyebrow">error 404</div><h1><span class="grad">Page not found</span></h1>
<p class="note">This route returned <code class="mono">404</code>. Unlike my pipelines, it did not roll back automatically.</p>
<p><a class="btn primary" href="/index.html">Back to portfolio {ic("arrow")}</a></p></div></section></main>
'''
    foot = footer().replace('src="assets/site.js"', 'src="/assets/site.js"').replace('href="projects.html"', 'href="/projects.html"').replace('href="Jigyasu', 'href="/Jigyasu')
    return out + foot


def main():
    # build all pages in memory first: index.html is read for the contact address above
    pages = {"index.html": index_page(), "projects.html": projects_page(), "404.html": not_found()}
    for name, content in pages.items():
        (ROOT / name).write_text(content)
    import datetime
    today = datetime.date.today().isoformat()
    urls = [SITE + "/", SITE + "/projects.html"]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    bots = ["GPTBot", "ChatGPT-User", "OAI-SearchBot", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai",
            "PerplexityBot", "Google-Extended", "Applebot-Extended", "CCBot", "Bingbot"]
    rob = "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n"
    (ROOT / "robots.txt").write_text(rob)
    c = CONTACT
    llms = f"""# Jigyasu Singh Chouhan

> DevOps, Platform and SRE Engineer (about 3 years, AWS Certified Solutions Architect - Associate). Open to DevOps roles in Pune, Ahmedabad, Bangalore and remote.

- Website: {SITE}/
- Projects: {SITE}/projects.html
- Resume (PDF): {SITE}/Jigyasu%20Singh%20Chouhan_2026.pdf
- LinkedIn: {LINKEDIN}
- GitHub: {GITHUB}
- Credential: {CREDLY}
- Contact: {c}

## Focus
AWS, Azure, Kubernetes, Terraform, CI/CD, DevSecOps, observability and production AI infrastructure.

## Projects
- BreezeStay (independent, sole engineer): https://breezestay.in
- Drishti Enterprise (independent): https://drishti.breezestay.in
- Sutra Monitor (independent): https://sutra.breezestay.in
- Details and evidence notes: {SITE}/projects.html
"""
    (ROOT / "llms.txt").write_text(llms)


if __name__ == "__main__":
    main()
