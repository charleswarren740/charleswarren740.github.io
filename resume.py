"""Build the two résumé PDFs from one source.

    python tools/resume.py

Writes .dsh/scratch/resume-site.html and resume-personal.html. Print them with
Edge (see README): the site copy omits the phone number, the personal copy
keeps it. Regenerate after any edit so the two versions never drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".dsh" / "scratch"

NAME = "Charles Warren"
EMAIL = "charleswarren740@gmail.com"
PHONE = "(727) 600-7957"
LINKEDIN = "linkedin.com/in/charles-warren-007396230"
LOCATION = "Tampa, FL"

CSS = """
@page { size: Letter; margin: 0.45in 0.6in; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font: 9.6pt/1.28 "IBM Plex Sans", Arial, Helvetica, sans-serif; color: #111; }
.name { font-size: 19pt; font-weight: 600; letter-spacing: -0.01em; margin: 0; }
.contact { font-size: 8.9pt; color: #333; margin-top: 2pt; }
h2 { font-size: 9pt; font-weight: 600; text-transform: uppercase; letter-spacing: 0.07em;
     margin: 8pt 0 3pt; padding-bottom: 2pt; border-bottom: 0.7pt solid #111; }
p { margin: 2.5pt 0 0; }
ul { margin: 1.5pt 0 0; padding-left: 11pt; }
li { margin: 0 0 1.5pt; }
.row { display: flex; justify-content: space-between; align-items: baseline; gap: 10pt; margin-top: 4.5pt; }
.role { font-weight: 600; }
.meta { font-size: 8.9pt; color: #333; white-space: nowrap; }
.keep { break-inside: avoid; }
"""

SUMMARY = (
    "Mechanical engineering student at the University of South Florida, graduating December 2026, with "
    "hands-on experience in mechanical design, machining, rapid prototyping and electromechanical "
    "integration. Comfortable taking a part from CAD through fabrication and test, and building the "
    "controls, instrumentation and data systems around it."
)

EDUCATION = [
    ("University of South Florida — B.S. Mechanical Engineering", "Expected December 2026"),
    ("St. Petersburg College — A.A. in Engineering", "Graduated May 2023"),
]

CERTIFICATION = ("Certified SolidWorks Associate (CSWA), Dassault Systèmes", "2023")

SKILLS = [
    ("CAD &amp; Design", "SolidWorks (CSWA), part and assembly modelling, engineering drawings, dimensional tolerancing, mechanical design"),
    ("Manufacturing", "CNC machining, manual lathe and mill, 3D printing (FDM, Bambu Lab), rapid prototyping, fabrication and assembly"),
    ("Engineering", "engineering calculations, materials selection, design for manufacturability, test methods"),
    ("Electromechanical", "Arduino (C++), motor control, closed-loop control, sensor integration, hardware–software integration"),
    ("Software", "MATLAB, Microsoft Excel, technical documentation and lab reporting"),
]

CAPSTONE = [
    "Seven-person capstone. Software lead for the Arduino-based control and data-acquisition system, and responsible for assembly and the safety enclosure.",
    "Wrote Arduino C++ firmware driving a brushless DC motor through a 15 A-rated driver, using speed feedback from the driver's PG output to close the loop on shaft speed and hold setpoint under load.",
    "Integrated an inline load cell through an HX711 amplifier for live load measurement, and added differential hall-effect sensing that detects specimen failure and stops the test autonomously.",
    "Designed a TFT operator interface (GUIslice) showing live rpm, load and cycle count, and built the laser-cut acrylic safety enclosure with hall-effect interlocks and a hard-wired E-stop.",
    "Wrote the PC logging application that exports a CSV of cycles, average rpm, average load and elapsed time, and used it to run a specimen to failure. Built to a $1,000 budget.",
]

OTHER_PROJECTS = [
    ("6-Speed Transmission", "Personal project",
     ["3D-printed and assembled a six-speed transmission from an open-source CAD model, building to the model's fits and printed tolerances."]),
    ("Pendulum Clock", "Personal project",
     ["Designed, 3D-printed and assembled a pendulum clock with a readable face that held time to the second while swinging, iterating printed pivot and escapement clearances."]),
    ("10 ft × 12 ft Gambrel-Roof Shed", "Personal project",
     ["Designed and built a full-size gambrel-roof shed from the ground up with no prefabricated components, managing structural planning, material selection, procurement and construction."]),
]

EXPERIENCE = [
    ("Walmart — Retail Associate", "2023–Present",
     ["Provide customer service and resolve problems efficiently in a fast-paced environment.",
      "Collaborate with co-workers to maintain workflow efficiency and product presentation."]),
    ("Publix Supermarkets — Customer Service Associate", "2020–2023",
     ["Delivered customer support while maintaining professionalism and service standards."]),
]


def page(include_phone: bool) -> str:
    contact = [LOCATION, EMAIL]
    if include_phone:
        contact.append(PHONE)
    contact.append(LINKEDIN)

    parts = [
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">',
        f"<title>{NAME} — Résumé</title><style>{CSS}</style></head><body>",
        f'<h1 class="name">{NAME}</h1>',
        '<p class="contact">' + " · ".join(contact) + "</p>",
        "<h2>Summary</h2>",
        f"<p>{SUMMARY}</p>",
        "<h2>Education</h2>",
    ]
    for school, when in EDUCATION:
        parts.append(
            f'<div class="row keep"><span class="role">{school}</span>'
            f'<span class="meta">{when}</span></div>'
        )

    parts.append("<h2>Certification</h2>")
    parts.append(
        f'<div class="row keep"><span class="role">{CERTIFICATION[0]}</span>'
        f'<span class="meta">{CERTIFICATION[1]}</span></div>'
    )

    parts.append("<h2>Technical Skills</h2><ul>")
    for label, detail in SKILLS:
        parts.append(f"<li><strong>{label}:</strong> {detail}</li>")
    parts.append("</ul>")

    parts.append("<h2>Engineering Projects</h2>")
    parts.append(
        '<div class="row"><span class="role">Rotating-Bending Fatigue Testing Machine — Senior Capstone</span>'
        '<span class="meta">Two semesters</span></div><ul>'
    )
    for item in CAPSTONE:
        parts.append(f"<li>{item}</li>")
    parts.append("</ul>")

    for title, when, bullets in OTHER_PROJECTS:
        parts.append(
            f'<div class="row keep"><span class="role">{title}</span>'
            f'<span class="meta">{when}</span></div><ul>'
        )
        for b in bullets:
            parts.append(f"<li>{b}</li>")
        parts.append("</ul>")

    parts.append("<h2>Professional Experience</h2>")
    for title, when, bullets in EXPERIENCE:
        parts.append(
            f'<div class="row keep"><span class="role">{title}</span>'
            f'<span class="meta">{when}</span></div><ul>'
        )
        for b in bullets:
            parts.append(f"<li>{b}</li>")
        parts.append("</ul>")

    parts.append("</body></html>")
    return "".join(parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    site = OUT / "resume-site.html"
    personal = OUT / "resume-personal.html"
    site.write_text(page(include_phone=False), encoding="utf-8")
    personal.write_text(page(include_phone=True), encoding="utf-8")
    assert PHONE not in site.read_text(encoding="utf-8"), "phone leaked into the site copy"
    print(f"site     {site}")
    print(f"personal {personal}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
