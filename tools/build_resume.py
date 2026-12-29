"""Build assets/resume/dadi-ishimwe.pdf from _data/resume.yml and _projects/.

Usage: pip install reportlab pyyaml && python3 tools/build_resume.py
Run it after every edit to _data/resume.yml so the PDF and About page match.
"""
from pathlib import Path
from xml.sax.saxutils import escape

import yaml
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate

ROOT = Path(__file__).resolve().parent.parent
r = yaml.safe_load((ROOT / "_data/resume.yml").read_text())

GREY = colors.HexColor("#555555")
body = ParagraphStyle("body", fontName="Helvetica", fontSize=8.6, leading=11, spaceAfter=2)
name = ParagraphStyle("name", parent=body, fontName="Helvetica-Bold", fontSize=18, leading=22)
muted = ParagraphStyle("muted", parent=body, textColor=GREY, spaceAfter=2)
h2 = ParagraphStyle("h2", parent=body, fontName="Helvetica-Bold", fontSize=11.5, leading=14, spaceBefore=5, spaceAfter=2)
h3 = ParagraphStyle("h3", parent=body, fontName="Helvetica-Bold", fontSize=9.5, spaceBefore=3, spaceAfter=0)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=10, bulletIndent=1, spaceAfter=1)


def p(text, style=body, **kw):
    return Paragraph(escape(str(text)), style, **kw)


def labelled(label, text):
    return Paragraph(f"<b>{escape(label)}</b> — {escape(text)}", body)


def link(url, label=None):
    label = label or url.split("://")[-1].removeprefix("www.").rstrip("/")
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def project(slug):
    front = (ROOT / f"_projects/{slug}.md").read_text().split("---", 2)[1]
    return yaml.safe_load(front)


def dates(job):
    if job["start"] == job["end"]:
        return job["start"]
    return f"{job['start']} – {'Present' if job['end'] == 'present' else job['end']}"


contact = [link(f"mailto:{r['email']}", r["email"])] + [link(l["url"]) for l in r["links"]]
story = [
    p(r["name"], name),
    p(r["tagline"]),
    p(f"{r['role']} · {r['location']}", muted),
    Paragraph(" · ".join(contact), muted),
    HRFlowable(width="100%", color=GREY, thickness=0.6, spaceBefore=3, spaceAfter=2),
    p("Summary", h2),
    p(r["summary"]),
    p("Experience", h2),
]
for job in r["experience"]:
    story.append(KeepTogether([
        p(job["title"], h3),
        p(f"{job['company']} · {job['location']} · {dates(job)}", muted),
        *[p(b, bullet, bulletText="•") for b in job["bullets"]],
    ]))

projects = [project(s) for s in r["selected_project_slugs"]]
sections = {
    "Selected projects": [labelled(x["title"], x["summary"]) for x in projects],
    "Open source": [labelled(x["name"], x["summary"]) for x in r["open_source"]],
    "Education": [
        labelled(x["institution"], f"{x['credential']} ({x['start']}–{x['end']})") for x in r["education"]
    ],
    "Certifications": [p("; ".join(c["name"] for c in r["certifications"]))],
    "Skills": [labelled(k.capitalize(), ", ".join(v)) for k, v in r["skills"].items()],
    "Languages": [p("; ".join(f"{x['name']} ({x['level']})" for x in r["languages"]))],
}
for title, items in sections.items():
    story += [KeepTogether([p(title, h2), items[0]]), *items[1:]]

out = ROOT / r["pdf"].lstrip("/")
SimpleDocTemplate(
    str(out), pagesize=A4, title=f"{r['name']} — Resume", author=r["name"],
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=11 * mm, bottomMargin=10 * mm,
).build(story)
print(f"Wrote {out.relative_to(ROOT)}")
