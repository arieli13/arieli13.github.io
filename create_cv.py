#!/usr/bin/env python3
"""Generate Ariel Rodriguez's two-page academic CV as CV.pdf."""

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer
from pathlib import Path

OUTPUT = "CV.pdf"
FONT_DIR = Path(__file__).resolve().parent / "fonts"

for name, filename in {
    "CVSans": "bchr8a",
    "CVSans-Bold": "bchb8a",
    "CVSans-Italic": "bchri8a",
    "CVSans-BoldItalic": "bchbi8a",
}.items():
    face = pdfmetrics.EmbeddedType1Face(
        str(FONT_DIR / f"{filename}.afm"),
        str(FONT_DIR / f"{filename}.pfb"),
    )
    pdfmetrics.registerTypeFace(face)
    pdfmetrics.registerFont(pdfmetrics.Font(name, face.name, "WinAnsiEncoding"))

pdfmetrics.registerFontFamily(
    "CVSans",
    normal="CVSans",
    bold="CVSans-Bold",
    italic="CVSans-Italic",
    boldItalic="CVSans-BoldItalic",
)

body = ParagraphStyle("Body", fontName="CVSans", fontSize=8.5, leading=11.2, spaceAfter=4)
name_style = ParagraphStyle("Name", parent=body, fontSize=22, leading=25, spaceAfter=7)
contact = ParagraphStyle("Contact", parent=body, fontSize=8.5, leading=11.5, spaceAfter=13)
section_style = ParagraphStyle("Section", parent=body, fontSize=12.5, leading=14.5, spaceBefore=12, spaceAfter=2)
role = ParagraphStyle("Role", parent=body, fontName="CVSans-Bold", spaceAfter=1)
meta = ParagraphStyle("Meta", parent=body, spaceAfter=3)
bullet = ParagraphStyle("Bullet", parent=body, leftIndent=10, firstLineIndent=-8, spaceAfter=1)
publication = ParagraphStyle("Publication", parent=body, leftIndent=14, firstLineIndent=-14, spaceAfter=5)
note = ParagraphStyle("Note", parent=body, fontSize=8.5, leading=11.2)


def small_caps(text, large, small):
    words = []
    for word in text.split():
        words.append(f"<font size='{large}'>{word[0]}</font><font size='{small}'>{word[1:]}</font>")
    return " ".join(words)


def section(title):
    return [
        Paragraph(small_caps(title.upper(), 12.5, 10), section_style),
        HRFlowable(width="100%", thickness=.55, color=colors.HexColor("#27347a"), spaceAfter=4),
    ]


def bullets(items):
    return [Paragraph("- &nbsp;" + item, bullet) for item in items]


def position(title, organization, dates, location, items):
    return KeepTogether([
        Paragraph(f"{title} – <i>{organization}</i>", role),
        Paragraph(f"{dates} &nbsp;|&nbsp; {location}", meta),
        *bullets(items),
        Spacer(1, 6),
    ])


story = [
    Paragraph(small_caps("ARIEL RODRIGUEZ", 22, 17.6), name_style),
    Paragraph(
        "Webpage: <link href='https://arieli13.github.io' color='#00538b'>arieli13.github.io</link>"
        " &nbsp;|&nbsp; Email: <link href='mailto:arieli13.10@gmail.com' color='#00538b'>arieli13.10@gmail.com</link>"
        " &nbsp;|&nbsp; LinkedIn: <link href='https://www.linkedin.com/in/arieli13' color='#00538b'>linkedin.com/in/arieli13</link>",
        contact,
    ),
]

story += section("Education")
story += [Paragraph(item, body) for item in [
    "2022 – 2026: <b>Technical University of Dresden</b>, Ph.D. Candidate in Imitation Learning for Surgical Robotics",
    "2019 – 2021: <b>Technical University of Dresden</b>, M.Sc. in Computational Modeling and Simulation",
    "2014 – 2018: <b>Costa Rica Institute of Technology</b>, B.Sc. in Computer Science and Software Engineering",
]]

story += section("Work Experience")
story += [
    position("Robot Learning Researcher (PhD Candidate)", "National Center for Tumour Diseases Dresden", "2022 – Present", "Dresden, Germany", [
        "Develop Deep Learning policies for robotic task automation, focusing on imitation learning, multimodal policies, generative action modeling, and evaluation in simulation and on physical hardware.",
        "Co-developed data-efficient mixture-of-experts policies for long-horizon bowel grasping and retraction using supervised phase-based routing and unsupervised latent-aligned skill discovery; published at RSS 2026 and IROS 2026.",
        "Co-designed an open-source platform for autonomous laparoscopic robotics using UR5e and Franka Emika manipulators; designed its robot-agnostic analytical Remote Center of Motion controller and contributed to ROS teleoperation, stereo vision, demonstration recording, and policy deployment. Published at IROS 2026",
        "Co-built infrastructure used to collect 150+ synchronized in vivo demonstrations of endoscope guidance and tissue manipulation for NVIDIA’s Open-H-Embodiment initiative.",
        "Investigate behavioral cloning, diffusion and flow-matching policies, and VLAs across simulation benchmarks.",
        "Design environments in NVIDIA IsaacSim to train reinforcement learning policies.",
    ]),
    position("Computer Vision Research Assistant", "Technical University of Dresden", "2021 – 2022", "Dresden, Germany", [
        "Trained 3D convolutional neural networks to segment vascular structures in volumetric CT scans of plants.",
        "Developed supporting image-processing algorithms using PyTorch and optimized application code for 3D analysis.",
    ]),
    position("Data Scientist", "SimMachines", "2018 – 2021", "Heredia, Costa Rica", [
        "Developed machine-learning solutions using data mining, feature engineering, and model optimization for business applications.",
        "Automated data-preprocessing pipelines used for model development and evaluation.",
    ]),
    position("Research Intern", "Integrated Group for Engineering Research, Universidade da Coruña", "Feb. 2018 – Jul. 2018", "A Coruña, Spain", [
        "Developed deep regression models that learned continuously from sequential robot-interaction data and evaluated online learning under limited data and compute; Horizon 2020 subproject published at IEEE IWOBI 2019.",
    ]),
]

projects = [
    ('Reinforcement Learning for Surgical Robotics: Solving the "Liver Lifting" task in Simulation', "Master’s thesis · Co-supervised · 2026", "Trained and evaluated PPO policies for autonomous liver lifting with a simulated da Vinci Research Kit manipulator in NVIDIA Isaac Lab. Compared vision-only and vision-with-proprioception policies under camera and lighting variations."),
    ("Imitation Learning by fine-tuning Vision-Language-Action (VLA) model for Thread-in-Hole Task", "Master’s thesis · Supervised · 2025", "Adapted the Octo VLA model to simulated thread-in-hole manipulation in LapGym; built a dataset and evaluated RGB and RGB-D variants, language conditioning, inference performance, and generalization."),
    ("Vision-based Imitation Learning for Pick and Place Automation", "Master’s thesis · Supervised · 2025", "Trained and deployed an Action Chunking with Transformers policy for laparoscopic pick-and-place using a UR5e under Remote Center of Motion constraints and stereo endoscopic observations."),
    ("Offline Reinforcement Learning Applied to Robotics to Automate Peg Transfer Surgical Training Task", "Master’s thesis · Supervised · 2023", "Studied Offline reinforcement learning for peg-transfer tasks in NVIDIA Isaac Sim, from single-arm manipulation to collaborative transfer with two Franka Emika robots."),
]
project_flows = []
for title, subtitle, description in projects:
    project_flows.append(KeepTogether([
        Paragraph(f"<b>{title}</b> &nbsp;|&nbsp; <i>{subtitle}</i>", body),
        Paragraph("- &nbsp;" + description, bullet),
        Spacer(1, 4),
    ]))
story += section("Research Projects Supervision")
story += project_flows

publications = [
    "<b>A. Rodriguez*</b>, C. Li*, L. Mazza, et al. “LAR-MoE: Latent-Aligned Routing for Mixture of Experts in Robotic Imitation Learning.” Accepted at <i>IEEE/RSJ IROS</i>, 2026.",
    "L. Mazza*, <b>A. Rodriguez*</b>, R. Younis, et al. “Supervised Mixture-of-Experts for Surgical Grasping and Retraction.” Accepted at <i>Robotics: Science and Systems (RSS)</i>, 2026.",
    "<b>A. Rodriguez*</b>, L. Mazza*, M. Lelis*, et al. “An Open-Source Robotics Research Platform for Autonomous Laparoscopic Surgery.” Accepted at <i>IEEE/RSJ IROS</i>, 2026.",
    "N. Nelson, J. T. Chen, J. Haworth, et al., including <b>A. Rodriguez</b>. “Open-H-Embodiment: A Large-Scale Dataset for Enabling Foundation Models in Medical Robotics.” Preprint, 2026.",
    "K. Wang*, <b>A. Rodriguez*</b>, M. Pfeiffer, et al. “Exploring Video Recognition Models for Force Estimation in Small Bowel Surgical Retractions.” <i>International Journal of Computer Assisted Radiology and Surgery</i>, 2026.",
    "<b>A. Rodriguez-Jimenez</b>, J. Becerra-Permuy, F. Bellas-Bouza, and E. Arias-Méndez. “Deep Learning Application to Learn Models in Cognitive Robotics.” <i>IEEE IWOBI</i>, 2019, pp. 15–20.",
]
pub_flows = [Paragraph(f"{number}. &nbsp;{text}", publication) for number, text in enumerate(publications, 1)]
story.append(KeepTogether(section("Selected Publications") + [pub_flows[0]]))
story += pub_flows[1:]
story.append(Paragraph("* Equal contribution", note))

story += section("Summer Schools")
story += bullets([
    "<b>Mediterranean Machine Learning Summer School</b>, supported by Google DeepMind, 2025.",
    "<b>Summer School in Surgical Robotics</b>, LIRMM, Montpellier, 2023.",
    "<b>Summer School on Common Sense in Surgical Robotics</b>, Altair Robotics Laboratory, Verona, 2022.",
])

skills = [
    "<b>Languages:</b> English (C1), German (B1), Spanish (Native)",
    "<b>Programming Languages:</b> Python, C++, Java",
    "<b>Machine Learning &amp; AI:</b> Reinforcement Learning, Imitation Learning, Deep Learning, VLAs, Experimental Design",
    "<b>Tools &amp; Infrastructure:</b> Pytorch, Git, NVIDIA IsaacSim, ROS, ROS2",
    "<b>Robotics Engineering:</b> Motion Planning, Real-Time Control, Sensor Fusion, Forward &amp; Inverse Kinematics",
]
skill_flows = [Paragraph(item, body) for item in skills]
story.append(KeepTogether(section("Skills") + skill_flows))

document = SimpleDocTemplate(
    OUTPUT,
    pagesize=letter,
    leftMargin=.60 * inch,
    rightMargin=.60 * inch,
    topMargin=.56 * inch,
    bottomMargin=.56 * inch,
    title="Ariel Rodriguez: CV",
    author="Ariel Rodriguez",
    subject="Curriculum Vitae",
)
document.build(story)
print(f"Created {OUTPUT}")
