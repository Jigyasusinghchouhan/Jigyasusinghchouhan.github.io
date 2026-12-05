#!/usr/bin/env python3
"""Generate the ATS-friendly two-page portfolio resume PDF."""

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "Jigyasu Singh Chouhan_2026.pdf"
PURPLE = colors.HexColor("#5427A8")
INK = colors.HexColor("#182230")
MUTED = colors.HexColor("#526071")
RULE = colors.HexColor("#E9E3F5")
BADGE_URL = (
    "https://www.credly.com/badges/"
    "4d9b1f2b-e49f-4742-b7d5-4d13f0afee01/public_url"
)

styles = getSampleStyleSheet()
styles.add(
    ParagraphStyle(
        name="ResumeName",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=19,
        leading=22,
        textColor=INK,
        alignment=TA_CENTER,
        spaceAfter=2,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeHeadline",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=11,
        textColor=PURPLE,
        alignment=TA_CENTER,
        spaceAfter=3,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeContact",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.6,
        leading=9.2,
        textColor=MUTED,
        alignment=TA_CENTER,
        spaceAfter=2,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeSection",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=12,
        textColor=PURPLE,
        spaceBefore=6,
        spaceAfter=3,
        keepWithNext=True,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeBody",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=7.8,
        leading=9.5,
        textColor=INK,
        spaceAfter=2,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeSkill",
        parent=styles["ResumeBody"],
        fontSize=7.5,
        leading=9,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeJob",
        parent=styles["ResumeBody"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=10,
        spaceBefore=3,
        spaceAfter=1,
        keepWithNext=True,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeDate",
        parent=styles["ResumeBody"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=9,
        alignment=TA_RIGHT,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeProject",
        parent=styles["ResumeBody"],
        fontName="Helvetica-Bold",
        fontSize=8.2,
        leading=9.5,
        spaceBefore=3,
        keepWithNext=True,
    )
)
styles.add(
    ParagraphStyle(
        name="ResumeTech",
        parent=styles["ResumeBody"],
        fontName="Helvetica-Oblique",
        fontSize=7.2,
        leading=8.5,
        textColor=MUTED,
        spaceAfter=1,
    )
)


def paragraph(text, style="ResumeBody"):
    return Paragraph(escape(text), styles[style])


def bullet(text):
    return Paragraph(
        f"- {escape(text)}",
        ParagraphStyle(
            name="ResumeBullet",
            parent=styles["ResumeBody"],
            leftIndent=10,
            firstLineIndent=-8,
            spaceAfter=1,
        ),
    )


def section(title):
    return Paragraph(escape(title.upper()), styles["ResumeSection"])


def experience(title, dates, items):
    heading = Table(
        [[paragraph(title, "ResumeJob"), paragraph(dates, "ResumeDate")]],
        colWidths=[132 * mm, 48 * mm],
    )
    heading.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )
    return [heading, *(bullet(item) for item in items), Spacer(1, 2)]


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.line(15 * mm, 12 * mm, A4[0] - 15 * mm, 12 * mm)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(MUTED)
    canvas.drawString(15 * mm, 7.5 * mm, "Jigyasu Singh Chouhan")
    canvas.drawRightString(A4[0] - 15 * mm, 7.5 * mm, f"Page {doc.page}")
    canvas.restoreState()


document = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    leftMargin=15 * mm,
    rightMargin=15 * mm,
    topMargin=11 * mm,
    bottomMargin=16 * mm,
    title="Jigyasu Singh Chouhan - Resume",
    author="Jigyasu Singh Chouhan",
    subject="DevOps, Platform and SRE Engineer",
)

story = [
    paragraph("Jigyasu Singh Chouhan", "ResumeName"),
    paragraph(
        "DevOps to Platform & SRE Engineer | AWS Certified Solutions Architect - "
        "Associate (SAA-C03)",
        "ResumeHeadline",
    ),
    paragraph(
        "Kubernetes | Terraform | DevSecOps | Compliance | Production AI/LLM Infrastructure",
        "ResumeContact",
    ),
    paragraph(
        "jigyashu2001@gmail.com | +91 8619708469 | Pune / Bangalore (Preferred)",
        "ResumeContact",
    ),
    paragraph(
        "Portfolio: https://jigyasusinghchouhan.github.io | "
        "GitHub: https://github.com/Jigyasusinghchouhan | "
        "LinkedIn: https://www.linkedin.com/in/jigyasusinghchouhan/",
        "ResumeContact",
    ),
    section("Professional Summary"),
    paragraph(
        "DevOps and Platform Engineer with approximately 3 years of hands-on "
        "experience from December 2023 to December 2026. Manage production "
        "infrastructure across AWS, Azure and hybrid on-premises environments; "
        "build CI/CD and Infrastructure as Code; and support cloud security, "
        "observability and compliance initiatives. AWS Certified Solutions "
        "Architect - Associate (SAA-C03). Experience operating GPU-based "
        "production AI/LLM serving with vLLM and distributed workloads with "
        "Redis, RabbitMQ and Celery."
    ),
    section("Technical Skills"),
]

skill_groups = [
    (
        "Cloud",
        "AWS (EC2, ECS, EKS, S3, RDS, ALB, ELB, IAM, VPC, Route53, CloudWatch, "
        "DynamoDB, CloudFront), Microsoft Azure, Azure DevOps",
    ),
    (
        "Containers, CI/CD & IaC",
        "Docker, Kubernetes, Terraform, Jenkins, GitHub Actions, GitLab CI/CD, "
        "Maven, SonarQube, Git, Bitbucket",
    ),
    (
        "Security & Compliance",
        "DevSecOps, IAM, IAM roles and policies, Git branch protection, secrets "
        "management, ISO 27001, ISMS, SOC 2, disaster recovery",
    ),
    (
        "AI & Distributed Systems",
        "vLLM, CUDA, GPU infrastructure, Qwen, Llama, Gemma, Mistral, Redis, "
        "RabbitMQ, Celery, event-driven and asynchronous workers",
    ),
    (
        "Programming & Data",
        "Python, Bash, shell scripting, SQL, YAML, PostgreSQL, MySQL, SQL Server, "
        "MongoDB, backup and restore, performance tuning",
    ),
    (
        "Observability & Systems",
        "Grafana, Prometheus, AWS CloudWatch, New Relic, Linux, NGINX, Apache "
        "Tomcat, Cloudflare, SSL/TLS, DNS, VPN",
    ),
]
for category, values in skill_groups:
    story.append(
        Paragraph(
            f"<b>{escape(category)}:</b> {escape(values)}",
            styles["ResumeSkill"],
        )
    )

story.append(section("Professional Experience"))
story.extend(
    experience(
        "Associate DevOps Engineer | Rootle Voconv Private Limited",
        "Nov 2025 - 1 Dec 2026",
        [
            "Managed AWS and hybrid infrastructure for 18+ production and 10+ staging "
            "servers; reduced AWS costs by approximately 40% through right-sizing, "
            "scheduling and resource governance.",
            "Operated GPU-based vLLM inference for Qwen, Llama, Gemma and Mistral; "
            "benchmarked latency, throughput, utilization and inference cost.",
            "Built asynchronous Redis, RabbitMQ and Celery workflows; integrated "
            "Jambonz, SIP, RTP and n8n for telecom workflows aligned with TRAI and UCC.",
            "Automated 15+ production deployments and contributed to observability, "
            "access governance, database recovery, disaster recovery and ISO 27001 / "
            "SOC 2 audit support.",
        ],
    )
)
story.extend(
    experience(
        "DevOps Engineer | Vrinsoft Technology Pvt. Ltd.",
        "Jul 2025 - Oct 2025",
        [
            "Supported AWS infrastructure and deployments for 5+ production "
            "applications, including ECS, Auto Scaling and Docker workloads.",
            "Built Jenkins, GitHub Actions and GitLab CI/CD pipelines with automated "
            "build, test, deploy and rollback workflows; integrated SonarQube quality gates.",
        ],
    )
)
story.extend(
    experience(
        "DevOps Engineer | Sigma Solve, Inc.",
        "Dec 2023 - Jun 2025",
        [
            "Delivered DevOps solutions across 30+ client projects; managed 10+ "
            "production deployments and supported 10+ live applications.",
            "Designed CI/CD and release workflows for Python, Node.js, PHP, .NET, "
            "AI/ML and JavaScript applications; deployed FastAPI and distributed services.",
            "Configured Grafana, Prometheus, CloudWatch and New Relic; supported "
            "DevSecOps controls, SQL Server deployments, backup and production databases.",
        ],
    )
)

story.extend([PageBreak(), section("Selected Projects")])

projects = [
    (
        "BreezeStay - Rental Marketplace | Founder & Sole Engineer",
        "Next.js, TypeScript, Node.js, MongoDB, Tailwind CSS, Docker, AWS EC2, "
        "Terraform, JWT authentication, REST APIs",
        [
            "Founded and operate a zero-brokerage rental marketplace, independently "
            "owning product design, development, deployment and production support.",
            "Built the application, authentication, database, APIs, cloud infrastructure, "
            "CI/CD and monitoring; implemented role-based access, manual UPI or bank-transfer "
            "payment verification (no payment gateway) and responsive UI.",
        ],
    ),
    (
        "Drishti Enterprise - AWS Observability & Infrastructure Management",
        "Next.js, React, TypeScript, Tailwind CSS, AWS SDK v3, Server Actions, Docker, Zod",
        [
            "Built a full-stack platform for monitoring AWS EC2, RDS, CloudWatch and "
            "server health, with dashboards and automated alerting.",
            "Implemented server start, stop and reboot actions plus health monitoring "
            "to reduce manual AWS Console operations.",
        ],
    ),
    (
        "Sutra Monitor - Agent-Based Infrastructure Monitoring",
        "",
        ["Agent-based infrastructure monitoring project."],
    ),
    (
        "Multi-Model AI Infrastructure",
        "vLLM, CUDA, GPU infrastructure, Docker, Linux",
        [
            "Designed self-hosted Qwen, Llama, Gemma and Mistral inference, including "
            "concurrent multi-model serving for real-time and batch workloads.",
            "Benchmarked latency, throughput, GPU utilization and cost; tuned "
            "workload-specific routing and inference.",
        ],
    ),
    (
        "Django CI/CD Platform on AWS",
        "Django, Docker, Jenkins, SonarQube, AWS EC2, NGINX",
        [
            "Designed a secure three-tier AWS architecture and automated build, testing, "
            "code quality analysis and deployment using Jenkins and Docker.",
            "Reduced deployment time by approximately 50% through CI/CD automation.",
        ],
    ),
    (
        "Timetable Generation System",
        "Python, SQLite, Docker, HTML, CSS, JavaScript",
        [
            "Developed an automated timetable generation system for educational "
            "institutions, reducing manual scheduling through optimization algorithms.",
        ],
    ),
]
PROJECT_LINKS = {
    "BreezeStay": "https://breezestay.in",
    "Drishti": "https://drishti.breezestay.in",
    "Sutra Monitor": "https://sutra.breezestay.in",
}
for title, technologies, details in projects:
    story.append(paragraph(title, "ResumeProject"))
    link = next((u for k, u in PROJECT_LINKS.items() if title.startswith(k)), None)
    if technologies or link:
        markup = escape(technologies) if technologies else ""
        if link:
            markup += (" | " if markup else "") + f'<link href="{link}" color="#9f2f1c">{link.split("//")[1]}</link>'
        story.append(Paragraph(markup, styles["ResumeTech"]))
    story.extend(bullet(detail) for detail in details)

story.append(section("Certification"))
story.append(
    Paragraph(
        "<b>AWS Certified Solutions Architect - Associate (SAA-C03)</b> | "
        "Amazon Web Services (AWS) | Passed 5 December 2026 | English<br/>"
        f"Verification: <link href=\"{BADGE_URL}\" color=\"#5427A8\">{BADGE_URL}</link>",
        styles["ResumeBody"],
    )
)
story.append(section("Training & Education"))
story.append(
    paragraph(
        "AWS Academy Cloud Architecting - AWS Academy Graduate; "
        "AWS Cloud Technical Essentials - edX."
    )
)
story.append(
    paragraph(
        "Master of Computer Applications (MCA) | MIT World Peace University, Pune | 2022-2024"
    )
)
story.append(
    paragraph(
        "Bachelor of Computer Applications (BCA) | SP College, Mohanlal Sukhadia "
        "University, Udaipur | 2019-2022"
    )
)

document.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Generated {OUTPUT}")
