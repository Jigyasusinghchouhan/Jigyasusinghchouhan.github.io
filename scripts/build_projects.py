#!/usr/bin/env python3
"""Generate projects.html (static, SEO-friendly) and the featured grid in index.html.

Run from the repo root:  python3 scripts/build_projects.py
Edit PROJECTS below, then re-run. Every claim here should be backed by the
`evidence` field of that project - do not add metrics without a source.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jigyasusinghchouhan.github.io"
e = html.escape

CATS = {
    "independent": ("Independent", "bg-violet-100 text-violet-700 dark:bg-violet-900/40 dark:text-violet-300", "rocket"),
    "professional": ("Professional · Rootle AI", "bg-blue-100 text-blue-700 dark:bg-blue-900/40 dark:text-blue-300", "briefcase"),
    "handson": ("Independent · Hands-on build", "bg-amber-100 text-amber-700 dark:bg-amber-900/40 dark:text-amber-300", "wrench"),
    "academic": ("Academic · MCA", "bg-slate-200 text-slate-700 dark:bg-slate-700 dark:text-slate-200", "graduation-cap"),
}

PROJECTS = [
    dict(
        slug="breezestay", cat="independent", icon="home", accent="violet",
        name="BreezeStay", role="Founder & Sole Engineer",
        purpose="Zero-brokerage rental marketplace for PGs, hostels, shared flats, rooms and flatmate discovery.",
        summary="A full-stack SaaS product that I designed, built, deployed and operate end to end: product, application code, cloud infrastructure and delivery pipeline.",
        live="https://breezestay.in", repo=None,
        tags=["Next.js", "TypeScript", "Node.js", "MongoDB", "REST APIs", "AWS", "Terraform", "Docker", "JWT / RBAC", "CI/CD"],
        contribution=[
            "Sole engineer: architecture, frontend, backend, database, cloud infrastructure, delivery pipeline and production operations.",
            "Owns the whole product lifecycle, from design through deployment, optimisation, production support and feature delivery.",
        ],
        architecture=[
            "Next.js and TypeScript web application with a Node.js REST API layer backed by MongoDB.",
            "Authentication with JWT and role-based access control separating the different user roles of a marketplace.",
            "AWS infrastructure (EC2) provisioned as code with Terraform; the application ships as Docker containers.",
            "CI/CD and deployment automation so releases are repeatable rather than manual.",
            "AI-powered capabilities and payment integration built into the product.",
        ],
        layers=[("Experience", ["Next.js", "React", "TypeScript", "Tailwind CSS"]),
                ("Services", ["Node.js REST APIs", "JWT auth", "Role-based access", "AI features", "Payments"]),
                ("Data", ["MongoDB"]),
                ("Infrastructure", ["AWS EC2", "Docker", "Terraform"]),
                ("Delivery", ["CI/CD", "Deployment automation", "Monitoring"])],
        challenges=[
            "Designing a multi-role marketplace (listings, seekers, owners) with access control that stays simple to reason about.",
            "Being the only engineer on call: infrastructure has to be reproducible (Terraform) and deployments scripted so one person can operate it safely.",
            "Balancing product velocity with operational discipline across application and infrastructure at the same time.",
        ],
        outcomes=[
            "Product is live and publicly reachable at breezestay.in.",
            "One engineer covers the full stack from application code to Terraform and deployment automation.",
        ],
        evidence="Live site and the resume's Key Projects entry. Source code is not public, so this page describes architecture at the level of the stack. No traffic, customer, revenue or uptime figures are claimed.",
    ),
    dict(
        slug="drishti-enterprise", cat="independent", icon="activity", accent="fuchsia",
        name="Drishti Enterprise", role="Creator & Engineer",
        purpose="AWS observability and infrastructure management platform.",
        summary="A dashboard for watching and managing AWS compute and database resources: EC2 and RDS state, CloudWatch metrics, health checks and server lifecycle actions in one place.",
        live="https://drishti.breezestay.in", repo=None,
        tags=["Next.js", "React", "TypeScript", "AWS SDK v3", "CloudWatch", "EC2", "RDS", "Zod", "Docker"],
        contribution=[
            "Designed and built the platform full stack as an independent project, part of the same independent engineering work as BreezeStay and Sutra Monitor.",
            "Implemented the AWS integrations, dashboards, alerting logic and lifecycle actions.",
            "Built on my own, not for any company or employer.",
        ],
        architecture=[
            "Next.js / React / TypeScript application using Server Actions to call AWS through AWS SDK v3, keeping credentials server-side.",
            "EC2 and RDS inventory and state, with CloudWatch metrics feeding infrastructure dashboards.",
            "Server lifecycle management (start, stop, reboot) from the UI instead of the AWS Console.",
            "Automated health monitoring with alerting; Zod for validating inputs at the boundary; packaged with Docker.",
        ],
        layers=[("Experience", ["Next.js", "React", "TypeScript", "Tailwind CSS", "Dashboards"]),
                ("Server layer", ["Server Actions", "Zod validation", "Health checks", "Alerting"]),
                ("AWS integration", ["AWS SDK v3", "EC2", "RDS", "CloudWatch"]),
                ("Packaging", ["Docker"])],
        challenges=[
            "Exposing powerful infrastructure actions (stop, reboot) safely: validated inputs and server-side AWS calls only.",
            "Turning raw CloudWatch metrics into health signals that are readable at a glance.",
            "Keeping a multi-resource view (EC2 and RDS) consistent while data comes from several AWS APIs.",
        ],
        outcomes=[
            "Platform is live at drishti.breezestay.in.",
            "Lifecycle actions and health checks are available in-app, reducing the need for manual AWS Console operations.",
        ],
        evidence="Live site and the resume's Key Projects entry. Source code is not public. No fleet size, alert volume or time-saved figures are claimed.",
    ),
    dict(
        slug="sutra-monitor", cat="independent", icon="radar", accent="emerald",
        name="Sutra Monitor", role="Creator & Engineer",
        purpose="Open-source, agent-based infrastructure monitoring platform.",
        summary="Lightweight agents run on servers and report to a central dashboard that shows infrastructure health and resource utilisation.",
        live="https://sutra.breezestay.in", repo=None,
        tags=["Monitoring", "Observability", "Agents", "Dashboard", "Resource metrics"],
        contribution=[
            "Creator and engineer of the agents and the central dashboard, part of my independent engineering work alongside BreezeStay and Drishti.",
            "Built on my own, not for any company or employer.",
        ],
        architecture=[
            "Lightweight server-side monitoring agents collect host resource-utilisation metrics.",
            "Agents communicate with a centralised dashboard that presents server health and observability views.",
            "Detailed implementation notes (transport, storage, language) will be added after the repository is reviewed rather than guessed.",
        ],
        layers=[("Hosts", ["Monitoring agent on each server"]),
                ("Transport", ["Agent-to-dashboard communication"]),
                ("Central dashboard", ["Infrastructure health", "Resource utilisation", "Server monitoring"])],
        challenges=[
            "Keeping the agent light enough to run on the servers it observes.",
            "Reliable agent-to-dashboard communication across many hosts.",
        ],
        outcomes=[
            "Platform is live at sutra.breezestay.in and described as open source.",
        ],
        evidence="Live site only. The repository was not accessible when this page was written, so no implementation details beyond the project summary are stated and no GitHub link is shown yet.",
    ),
    dict(
        slug="multi-model-ai-infrastructure", cat="professional", icon="cpu", accent="blue",
        name="Multi-Model AI Infrastructure", role="DevOps / AI Infrastructure Engineer",
        purpose="Self-hosted LLM inference on GPU infrastructure for real-time and batch workloads.",
        summary="Self-hosted Qwen, Llama, Gemma and Mistral models served with vLLM, with benchmarking used to choose how each workload is served.",
        live=None, repo=None,
        tags=["vLLM", "Qwen", "Llama", "Gemma", "Mistral", "CUDA", "Docker", "Linux", "GPU"],
        contribution=[
            "Professional work at Rootle AI (Nov 2025 to Dec 2026), as part of my DevOps role there. I have since left the company. Internal system, so no public code.",
            "Designed the self-hosted inference setup, ran benchmarks and tuned resource utilisation.",
        ],
        architecture=[
            "vLLM inference servers running in Docker on CUDA-enabled Linux GPU hosts.",
            "Multi-model serving: several model families available concurrently, with workload-specific routing between them.",
            "Separate treatment of real-time (latency-sensitive) and batch (throughput-oriented) inference.",
            "Benchmarking of latency, throughput, GPU utilisation and cost per workload to drive tuning.",
        ],
        layers=[("Workloads", ["Real-time inference", "Batch inference"]),
                ("Routing", ["Workload-specific model routing"]),
                ("Serving", ["vLLM", "Qwen", "Llama", "Gemma", "Mistral"]),
                ("Platform", ["Docker", "CUDA", "Linux", "GPU hosts"]),
                ("Measurement", ["Latency", "Throughput", "GPU utilisation", "Inference cost"])],
        challenges=[
            "Fitting several models onto limited GPU memory while keeping them concurrently available.",
            "Trading latency against throughput differently for interactive and batch traffic.",
            "Making GPU cost visible so optimisation is measured rather than assumed.",
        ],
        outcomes=[
            "Benchmark methodology covered latency, throughput, GPU utilisation and cost.",
            "Benchmark numbers come from employer workloads and are not published on this site.",
        ],
        evidence="Resume (Rootle AI role and Key Projects). Internal infrastructure, so there is no public repository or live link. No performance or cost-saving percentages are claimed for this project.",
    ),
    dict(
        slug="django-cicd-aws", cat="handson", icon="git-merge", accent="amber",
        name="Django CI/CD Platform on AWS", role="Designer & Engineer",
        purpose="Automated build, quality-check and deployment pipeline for a Django application on AWS.",
        summary="A three-tier AWS deployment of a Django app where Jenkins builds, tests, scans and ships Docker images behind NGINX.",
        live=None, repo=None,
        tags=["Django", "Docker", "Jenkins", "SonarQube", "NGINX", "AWS EC2", "CI/CD"],
        contribution=[
            "Designed the three-tier architecture and the whole pipeline, from commit to running containers.",
            "Independent hands-on build, not employer work.",
        ],
        architecture=[
            "Three-tier layout: NGINX web tier, Django application tier in Docker, and a data tier, hosted on AWS EC2.",
            "Jenkins pipeline: checkout, build, automated tests, SonarQube code-quality analysis, Docker image build, deployment.",
            "Quality analysis runs inside the pipeline so analysis results gate the deployment.",
        ],
        layers=[("Web tier", ["NGINX reverse proxy"]),
                ("Application tier", ["Django", "Docker container"]),
                ("Data tier", ["Database tier on AWS"]),
                ("Pipeline", ["Jenkins", "Build", "Test", "SonarQube", "Docker build", "Deploy"])],
        challenges=[
            "Separating tiers securely on AWS so only NGINX is exposed.",
            "Wiring SonarQube analysis into Jenkins so quality checks are part of every build.",
            "Keeping build and deploy steps repeatable so deployments no longer depend on manual steps.",
        ],
        outcomes=[
            "Deployment time reduced by approximately 50% through CI/CD automation (author-reported estimate, relative to the earlier manual process; no public benchmark).",
        ],
        evidence="Resume Key Projects entry. The repository is not public, so no code is linked. The ~50% figure is approximate and self-reported.",
    ),
    dict(
        slug="timetable-generation-system", cat="academic", icon="calendar-clock", accent="slate",
        name="Timetable Generation System (TTGS)", role="Developer",
        purpose="Web application that generates conflict-free academic timetables.",
        summary="A Django application that automates timetable creation for educational institutions using a genetic algorithm.",
        live=None, repo="https://github.com/Jigyasusinghchouhan/Timetable-Generation-System",
        tags=["Python", "Django", "Genetic algorithm", "Docker", "SQLite"],
        contribution=["MCA-era project. Included because the repository has working source code and a container build; it is application work, not infrastructure work."],
        architecture=[
            "Django application (models, views, forms, templates) with a genetic-algorithm approach to hard and soft scheduling constraints, as described in the README.",
            "Dockerfile based on python:3.9-slim that installs dependencies and serves the app on port 8000.",
        ],
        layers=[("Application", ["Django", "Genetic algorithm"]),
                ("Data", ["SQLite"]),
                ("Packaging", ["Dockerfile (python:3.9-slim)"])],
        challenges=["Encoding scheduling constraints so generated timetables avoid conflicts."],
        outcomes=["Repository contains a runnable Django project with a Dockerfile and a README describing the algorithm."],
        evidence="Verified by reading the public repository: Django project source, Dockerfile and README. No usage or accuracy figures are claimed.",
    ),
]

ACCENT = {
    "violet": ("from-violet-200/40 to-fuchsia-200/30", "text-violet-600"),
    "fuchsia": ("from-fuchsia-200/40 to-rose-200/30", "text-fuchsia-600"),
    "emerald": ("from-emerald-200/40 to-teal-200/30", "text-emerald-600"),
    "blue": ("from-blue-200/40 to-cyan-200/30", "text-blue-600"),
    "amber": ("from-amber-200/40 to-orange-200/30", "text-amber-600"),
    "slate": ("from-slate-200/50 to-slate-100/30", "text-slate-600"),
}


def host(url):
    return re.sub(r"^https?://", "", url).rstrip("/")


def li(items, icon="check"):
    return "".join(
        f'<li class="flex gap-3"><i data-lucide="{icon}" class="w-4 h-4 mt-1 flex-shrink-0 text-violet-500" aria-hidden="true"></i><span>{e(i)}</span></li>'
        for i in items)


def links(p, big=True):
    out = []
    if p["live"]:
        out.append(f'<a href="{e(p["live"])}" target="_blank" rel="noopener noreferrer" class="connect-btn text-white px-5 py-2.5 rounded-full text-sm font-bold inline-flex items-center gap-2">Live site: {e(host(p["live"]))} <i data-lucide="external-link" class="w-4 h-4" aria-hidden="true"></i></a>')
    if p["repo"]:
        out.append(f'<a href="{e(p["repo"])}" target="_blank" rel="noopener noreferrer" class="px-5 py-2.5 rounded-full text-sm font-bold inline-flex items-center gap-2 border border-slate-300 dark:border-slate-600 text-slate-700 dark:text-slate-200 hover:border-violet-500 hover:text-violet-600 transition-colors"><i data-lucide="github" class="w-4 h-4" aria-hidden="true"></i> Source on GitHub</a>')
    if not p["repo"]:
        out.append('<span class="px-3 py-2 rounded-full text-xs font-semibold inline-flex items-center gap-2 bg-slate-100 dark:bg-slate-800 text-slate-500 dark:text-slate-400"><i data-lucide="lock" class="w-3.5 h-3.5" aria-hidden="true"></i> Source not public</span>' if p["slug"] != "sutra-monitor" else '<span class="px-3 py-2 rounded-full text-xs font-semibold inline-flex items-center gap-2 bg-slate-100 dark:bg-slate-800 text-slate-500 dark:text-slate-400"><i data-lucide="clock" class="w-3.5 h-3.5" aria-hidden="true"></i> Repository link coming soon</span>')
    return "".join(out)


def layer_map(p):
    rows = "".join(
        f'<div class="flex flex-col sm:flex-row sm:items-center gap-2 sm:gap-4 p-3 rounded-xl bg-white/70 dark:bg-slate-800/60 border border-slate-200 dark:border-slate-700">'
        f'<div class="sm:w-36 flex-shrink-0 text-xs font-bold uppercase tracking-widest mono {ACCENT[p["accent"]][1]}">{e(n)}</div>'
        f'<div class="flex flex-wrap gap-2">' + "".join(
            f'<span class="px-2.5 py-1 rounded-md text-xs font-semibold bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200">{e(c)}</span>' for c in cs)
        + "</div></div>" for n, cs in p["layers"])
    return (f'<figure class="mt-2"><div class="space-y-2" role="img" aria-label="Layer map of {e(p["name"])}">{rows}</div>'
            f'<figcaption class="text-xs text-slate-500 dark:text-slate-400 mt-2">Layer map derived from the stack and my description of the project. It is not a network or deployment diagram.</figcaption></figure>')


def card(p):
    cname, cclass, cicon = CATS[p["cat"]]
    glow = ACCENT[p["accent"]][0]
    tags = "".join(f'<span class="px-2.5 py-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-xs font-bold {ACCENT[p["accent"]][1]}">{e(t)}</span>' for t in p["tags"])
    return f'''
        <article id="{p["slug"]}" data-category="{p["cat"]}" class="project-card glass-card rounded-[2rem] p-6 md:p-10 relative overflow-hidden scroll-mt-28" itemscope itemtype="https://schema.org/CreativeWork">
          <div class="absolute top-0 right-0 w-96 h-96 bg-gradient-to-br {glow} rounded-full blur-3xl -mr-24 -mt-24 pointer-events-none" aria-hidden="true"></div>
          <div class="relative z-10">
            <div class="flex flex-wrap items-center gap-3 mb-4">
              <span class="inline-flex items-center gap-2 px-3 py-1.5 rounded-lg text-xs font-bold uppercase tracking-widest {cclass}"><i data-lucide="{cicon}" class="w-3.5 h-3.5" aria-hidden="true"></i> {e(cname)}</span>
              <span class="text-sm font-semibold text-slate-500 dark:text-slate-400">Role: <span itemprop="creator" class="text-slate-700 dark:text-slate-200">{e(p["role"])}</span></span>
            </div>
            <h2 class="text-3xl md:text-4xl font-extrabold text-slate-900 dark:text-white tracking-tight mb-3" itemprop="name">{e(p["name"])}</h2>
            <p class="text-lg font-semibold text-slate-700 dark:text-slate-200 mb-3" itemprop="description">{e(p["purpose"])}</p>
            <p class="text-slate-600 dark:text-slate-300 mb-6 max-w-3xl">{e(p["summary"])}</p>
            <div class="flex flex-wrap gap-2 mb-6">{tags}</div>
            <div class="flex flex-wrap gap-3 mb-6">{links(p)}</div>
            <details class="group rounded-2xl border border-slate-200 dark:border-slate-700 bg-white/50 dark:bg-slate-900/40">
              <summary class="cursor-pointer select-none list-none flex items-center justify-between gap-3 px-5 py-4 font-bold text-slate-800 dark:text-slate-100">
                <span class="flex items-center gap-2"><i data-lucide="book-open" class="w-5 h-5 flex-shrink-0 text-violet-500" aria-hidden="true"></i> Case study: architecture, challenges and evidence</span>
                <i data-lucide="chevron-down" class="w-5 h-5 flex-shrink-0 transition-transform group-open:rotate-180" aria-hidden="true"></i>
              </summary>
              <div class="px-5 pb-6 grid grid-cols-1 lg:grid-cols-2 gap-8 text-sm md:text-base text-slate-600 dark:text-slate-300">
                <div class="space-y-6">
                  <section><h3 class="font-bold text-slate-900 dark:text-white mb-2">My role and contribution</h3><ul class="space-y-2">{li(p["contribution"])}</ul></section>
                  <section><h3 class="font-bold text-slate-900 dark:text-white mb-2">Architecture and implementation</h3><ul class="space-y-2">{li(p["architecture"], "layers")}</ul></section>
                </div>
                <div class="space-y-6">
                  <section><h3 class="font-bold text-slate-900 dark:text-white mb-2">Key technical challenges</h3><ul class="space-y-2">{li(p["challenges"], "mountain")}</ul></section>
                  <section><h3 class="font-bold text-slate-900 dark:text-white mb-2">Engineering outcomes</h3><ul class="space-y-2">{li(p["outcomes"], "badge-check")}</ul></section>
                  <section><h3 class="font-bold text-slate-900 dark:text-white mb-2">Evidence basis</h3><p class="text-sm italic">{e(p["evidence"])}</p></section>
                </div>
                <div class="lg:col-span-2"><h3 class="font-bold text-slate-900 dark:text-white mb-2">Stack at a glance</h3>{layer_map(p)}</div>
              </div>
            </details>
          </div>
        </article>'''


def featured_card(p):
    cname, cclass, cicon = CATS[p["cat"]]
    tags = "".join(f'<span class="px-2 py-0.5 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-md text-[11px] font-bold {ACCENT[p["accent"]][1]}">{e(t)}</span>' for t in p["tags"][:5])
    return f'''
                    <a href="projects.html#{p["slug"]}" class="glass-card rounded-3xl p-6 flex flex-col gap-3 group focus:outline-none focus-visible:ring-2 focus-visible:ring-violet-500" data-aos="fade-up">
                        <span class="inline-flex w-fit items-center gap-2 px-2.5 py-1 rounded-lg text-[11px] font-bold uppercase tracking-widest {cclass}"><i data-lucide="{cicon}" class="w-3 h-3" aria-hidden="true"></i> {e(cname)}</span>
                        <h3 class="text-xl font-extrabold text-slate-900 dark:text-white tracking-tight">{e(p["name"])}</h3>
                        <p class="text-xs font-semibold text-slate-500 dark:text-slate-400">{e(p["role"])}</p>
                        <p class="text-sm text-slate-600 dark:text-slate-300 flex-1">{e(p["purpose"])}</p>
                        <div class="flex flex-wrap gap-1.5">{tags}</div>
                        <span class="text-sm font-bold text-violet-600 flex items-center gap-1 mt-1">Read case study <i data-lucide="arrow-right" class="w-4 h-4 group-hover:translate-x-1 transition-transform" aria-hidden="true"></i></span>
                    </a>'''


def build_page(index_src):
    style = re.search(r"<style>.*?</style>", index_src, re.S).group(0)
    theme = re.search(r"<script>\s*tailwind\.config.*?</script>", index_src, re.S).group(0)
    title = "Projects & Case Studies | Jigyasu Singh Chouhan, DevOps & Platform Engineer"
    desc = ("Engineering case studies by Jigyasu Singh Chouhan: BreezeStay, Drishti Enterprise, Sutra Monitor, "
            "multi-model vLLM GPU infrastructure and a Django CI/CD platform on AWS.")
    url = f"{SITE}/projects.html"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "CollectionPage", "@id": url, "url": url, "name": title, "description": desc,
             "author": {"@type": "Person", "name": "Jigyasu Singh Chouhan", "url": SITE + "/"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Projects", "item": url}]},
            {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": f"{url}#{p['slug']}", "name": p["name"]}
                for i, p in enumerate(PROJECTS)]},
        ]}
    filters = "".join(
        f'<button type="button" data-filter="{k}" class="filter-btn px-4 py-2 rounded-full text-sm font-bold border border-slate-300 dark:border-slate-600 text-slate-700 dark:text-slate-200 hover:border-violet-500 transition-colors" aria-pressed="false">{e(l)}</button>'
        for k, l in [("all", "All"), ("independent", "Independent"), ("handson", "Hands-on"), ("professional", "Professional"), ("academic", "Academic")])
    cards = "".join(card(p) for p in PROJECTS)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}">
    <meta name="author" content="Jigyasu Singh Chouhan">
    <link rel="canonical" href="{url}">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{e(title)}">
    <meta property="og:description" content="{e(desc)}">
    <meta property="og:url" content="{url}">
    <meta name="twitter:card" content="summary">
    <meta name="twitter:title" content="{e(title)}">
    <meta name="twitter:description" content="{e(desc)}">
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%9B%A0%3C/text%3E%3C/svg%3E">
    <script type="application/ld+json">{json.dumps(ld, indent=1)}</script>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/lucide@latest"></script>
    {style}
    {theme}
    <style>details>summary::-webkit-details-marker{{display:none}} .filter-btn[aria-pressed="true"]{{background:#7c3aed;color:#fff;border-color:#7c3aed}}</style>
</head>
<body class="antialiased">
    <div class="bg-grid"></div>
    <nav class="fixed top-0 w-full z-50 glass-nav" aria-label="Primary">
        <div class="max-w-7xl mx-auto px-6 md:px-8 h-16 flex items-center justify-between">
            <a href="index.html" class="flex items-center gap-3">
                <span class="w-8 h-8 gradient-bg rounded-xl flex items-center justify-center text-white font-bold text-sm">J</span>
                <span class="font-bold tracking-tight text-slate-800 dark:text-slate-100 nav-brand text-lg hidden sm:inline">Jigyasu Singh Chouhan</span>
            </a>
            <div class="flex items-center gap-4 sm:gap-6 text-sm font-semibold text-slate-600 dark:text-slate-300">
                <a href="index.html#about" class="hover:text-violet-600 hidden sm:inline">About</a>
                <a href="index.html#experience" class="hover:text-violet-600 hidden sm:inline">Experience</a>
                <a href="projects.html" class="text-violet-600" aria-current="page">Projects</a>
                <a href="index.html#contact" class="connect-btn text-white px-4 py-2 rounded-full text-xs font-bold">Contact</a>
            </div>
        </div>
    </nav>
    <main class="pt-28 pb-20 relative z-10">
        <header class="max-w-5xl mx-auto px-6 md:px-8 text-center mb-12">
            <nav aria-label="Breadcrumb" class="text-xs text-slate-500 mb-4"><a href="index.html" class="hover:text-violet-600">Home</a> / Projects</nav>
            <h1 class="text-4xl md:text-6xl font-extrabold tracking-tight text-slate-900 dark:text-white mb-4">Projects &amp; case studies</h1>
            <p class="text-lg text-slate-600 dark:text-slate-300 max-w-3xl mx-auto">Systems I have designed, built, deployed and operated. Each one is labelled by where it came from, so employer work and independent work are never mixed up.</p>
            <div class="mt-8 grid sm:grid-cols-2 gap-3 text-left text-sm text-slate-600 dark:text-slate-300 max-w-3xl mx-auto">
                <div class="glass-card rounded-2xl p-4"><strong class="text-violet-600">Independent</strong>: BreezeStay, Drishti Enterprise and Sutra Monitor are my own products under one body of independent engineering work. They are not Rootle projects.</div>
                <div class="glass-card rounded-2xl p-4"><strong class="text-blue-600">Professional</strong>: work done in an employer role is marked with the employer. Internal systems have no public code, and figures are only stated where I can support them.</div>
            </div>
            <div class="flex flex-wrap justify-center gap-2 mt-8" role="group" aria-label="Filter projects by origin">{filters}</div>
        </header>
        <div class="max-w-6xl mx-auto px-6 md:px-8 space-y-10" id="project-list">{cards}
        </div>
        <section class="max-w-4xl mx-auto px-6 md:px-8 mt-16 text-center text-sm text-slate-500 dark:text-slate-400">
            <p>More code lives on <a class="text-violet-600 font-semibold" href="https://github.com/Jigyasusinghchouhan" target="_blank" rel="noopener noreferrer">GitHub</a>. I only list repositories that contain real implementations, so empty repositories, README-only projects and coursework are left out.</p>
            <p class="mt-4"><a href="index.html" class="font-bold text-violet-600">&larr; Back to portfolio</a></p>
        </section>
    </main>
    <script>
        lucide.createIcons();
        (function () {{
            var btns = document.querySelectorAll('.filter-btn'), cards = document.querySelectorAll('.project-card');
            function apply(f) {{
                btns.forEach(function (b) {{ b.setAttribute('aria-pressed', String(b.dataset.filter === f)); }});
                cards.forEach(function (c) {{ c.hidden = !(f === 'all' || c.dataset.category === f); }});
            }}
            btns.forEach(function (b) {{ b.addEventListener('click', function () {{ apply(b.dataset.filter); }}); }});
            apply('all');
            // open the case study when arriving from an anchor link
            function openHash() {{
                var t = location.hash && document.querySelector(location.hash);
                if (t) {{ var d = t.querySelector('details'); if (d) d.open = true; }}
            }}
            openHash(); window.addEventListener('hashchange', openHash);
        }})();
    </script>
</body>
</html>
'''


def build_index(src):
    start = src.index("<!-- Featured Projects -->")
    end = src.index("<!-- Experience -->")
    featured = [p for p in PROJECTS if p["slug"] != "timetable-generation-system"]
    cards = "".join(featured_card(p) for p in featured)
    new = f'''<!-- Featured Projects -->
        <section id="projects" class="py-24" aria-labelledby="projects-heading">
            <div class="max-w-7xl mx-auto px-6 md:px-8">
                <div class="flex flex-col items-center mb-12 text-center" data-aos="fade-up">
                    <div class="p-3 bg-violet-100 text-violet-600 rounded-2xl mb-4"><i data-lucide="folder-code" class="w-8 h-8"></i></div>
                    <h2 id="projects-heading" class="text-4xl md:text-5xl font-extrabold text-slate-900 dark:text-white tracking-tight">Engineering Projects</h2>
                    <p class="text-lg text-slate-600 dark:text-slate-300 mt-4 max-w-2xl">Systems I have designed, built, deployed and operated. Independent products are kept separate from employer work.</p>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">{cards}
                </div>
                <div class="flex justify-center mt-12">
                    <a href="projects.html" class="connect-btn text-white px-8 py-3 rounded-full text-sm font-bold inline-flex items-center gap-2">View all projects and case studies <i data-lucide="arrow-right" class="w-4 h-4"></i></a>
                </div>
            </div>
        </section>

        '''
    return src[:start] + new + src[end:]


def main():
    idx = ROOT / "index.html"
    src = idx.read_text()
    if "<!-- Featured Projects -->" in src and "<!-- Architecture Showcase -->" in src:
        pass
    (ROOT / "projects.html").write_text(build_page(src))
    idx.write_text(build_index(src))
    urls = [SITE + "/", SITE + "/projects.html"]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    main()
