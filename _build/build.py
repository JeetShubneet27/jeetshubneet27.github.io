"""Academic-style multipage site, built into ./site."""
import html, os, datetime
from scopus_pubs import S, CH, BEST

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
e = html.escape
EMAIL = "jeetshubneet27@gmail.com"
ORCID = "https://orcid.org/0009-0004-9748-380X"
SCOPUS = "https://www.scopus.com/authid/detail.uri?authorId=60161177100"
GITHUB = "https://github.com/JeetShubneet27"
LINKEDIN = "https://www.linkedin.com/in/shubneet"
SITE = "https://jeetshubneet27.github.io/shubneet.github.io/"
PAGES = [("index.html", "About"), ("research.html", "Research"), ("publications.html", "Publications"),
         ("experience.html", "Experience"), ("projects.html", "Projects"), ("contact.html", "Contact")]

PATENTS = [
 ("Distributed neuromorphic computing for urban management and predictive maintenance in smart cities", "202511085018"),
 ("Adaptive IoT system for disaster prediction and dynamic response", "202511059516"),
 ("Automated smart parcel delivery system", "202511059529"),
 ("Multimodal urban incident prediction and early warning system", "202611002065"),
 ("Adaptive biofeedback and environmental control system", "202511112392"),
 ("Holographic interface for remote medical diagnosis in rural India", "202511062716"),
 ("Context-aware federated learning for privacy-preserving IoT adaptation", "202611002039"),
 ("Personalized health monitoring using IoT biometrics and behavioral analysis", "202511131124"),
 ("Multimodal smart urban energy grid optimization and fault prevention", "202511132524"),
 ("Self-mutating neural firewall with randomized activation pathways", "202511132529"),
 ("Federated learning wearable IoT system for chronic disease management", "202611002039"),
]

def authors(au):
    return ", ".join("<b>Shubneet</b>" if x.strip() == "Shubneet" else e(x.strip()) for x in au.split(","))

SHORT = {"Lecture Notes in Networks and Systems": "Springer LNNS", "Communications in Computer and Information Science": "Springer CCIS", "Lecture Notes in Electrical Engineering": "Springer LNEE", "IEEE": "IEEE", "CRC Press": "CRC Press", "IGI Global": "IGI Global"}

def cite(p, tags=True):
    t, au, series, book, pages, year, doi, tg = p
    dt = f' data-tags="{e("|".join(tg))}"' if tags else ""
    return (f'<li{dt}><a class="ct" href="https://doi.org/{e(doi)}">{e(t)}</a>'
            f'<div class="ca">{authors(au)}</div><div class="cv">{e(SHORT.get(series, series))}, {year}</div></li>')

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Academic homepage of an AI and machine learning researcher with pages for research, publications, experience, projects and contact. Clean white layout with serif headings, a profile column and a year-by-year publication list. A researcher homepage or academic CV site.">
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="Shubneet, AI/ML Researcher">
<meta property="og:description" content="AI/ML researcher at the CVIT Lab, National Central University, Taiwan. Best Paper Award, ICICC-2026.">
<meta property="og:image" content="{site}photo.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%231f4e8c%22/%3E%3Ctext x=%2216%22 y=%2223%22 font-family=%22Georgia,serif%22 font-size=%2220%22 font-weight=%22600%22 fill=%22white%22 text-anchor=%22middle%22%3ES%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css?v=6">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="me" href="./">Shubneet</a>
<button class="menu" id="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main">{nav}</nav>
</div></header>
<main id="main" class="wrap">
"""
FOOT = f"""</main>
<footer class="foot"><div class="wrap"><span>Shubneet</span><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}">LinkedIn</a><a href="{SCOPUS}">Scopus</a><span class="upd">Last updated {datetime.date.today():%B %Y}</span></div></footer>
<script src="site.js?v=6"></script>
</body>
</html>
"""

def page(fname, title, desc, body):
    nav = "".join(f'<a href="{"./" if f == "index.html" else f}"' + (' aria-current="page"' if f == fname else "") + f'>{n}</a>' for f, n in PAGES)
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(HEAD.format(title=e(title), desc=e(desc), nav=nav, site=SITE) + body + FOOT)

def ptitle(t, lede=""):
    return f'<header class="ph"><h1>{t}</h1>' + (f'<p class="lede">{lede}</p>' if lede else "") + '</header>'

# ---------- About: profile banner + highlight tiles ----------
about = f"""
<section class="hero">
<img class="photo" src="photo.jpg" width="190" height="190" alt="Shubneet">
<div class="hero-t">
<h1 class="name">Shubneet</h1>
<p class="role">AI/ML Researcher &nbsp;|&nbsp; Research Intern, CVIT Lab, National Central University, Taiwan</p>
<p class="intro">I build and evaluate machine learning models that people can rely on: models that make good decisions, explain themselves, and know when not to trust their own output.</p>
<div class="btns"><a class="btn pri" href="mailto:{EMAIL}">Email</a>
<a class="btn" href="{LINKEDIN}">LinkedIn</a>
<a class="btn" href="{SCOPUS}">Scopus</a>
<a class="btn" href="{ORCID}">ORCID</a>
<a class="btn" href="{GITHUB}">GitHub</a></div>
</div>
</section>

<section class="bio">
<p>I came to Taiwan through TEEP, an international research exchange, to work at the CVIT Lab of National Central University on deep learning for computer vision. At home I am a final-year B.E. student in Computer Science and Engineering (AI/ML) at Chandigarh University.</p>
<p>Most of my work asks one question in different settings: can we trust what the model does? I have studied it through reinforcement learning for medical decisions, fast explanations for small on-device models, and calibration when the data shifts.</p>
</section>

<section class="edu">
<h2 class="kicker">Education</h2>
<div class="edu-row"><div><h3>B.E. Computer Science and Engineering, specialisation in AI/ML</h3><p class="where">Chandigarh University, India</p></div><span class="when">Expected June 2027</span></div>
</section>
"""
page("index.html", "Shubneet", "Shubneet, AI/ML researcher: reinforcement learning, explainable and trustworthy machine learning, computer vision.", about)

# ---------- Research: current work + illustrated theme cards ----------
G = {
 "rl": '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="20" fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="94 32"/><path d="M50 18l2 12-11-4z" fill="currentColor"/><circle cx="32" cy="32" r="6" fill="currentColor"/></svg>',
 "fed": '<svg viewBox="0 0 64 64" aria-hidden="true"><g stroke="currentColor" stroke-width="2.5"><line x1="32" y1="32" x2="12" y2="14"/><line x1="32" y1="32" x2="52" y2="14"/><line x1="32" y1="32" x2="12" y2="50"/><line x1="32" y1="32" x2="52" y2="50"/></g><circle cx="32" cy="32" r="8" fill="currentColor"/><g fill="none" stroke="currentColor" stroke-width="3"><circle cx="12" cy="14" r="5"/><circle cx="52" cy="14" r="5"/><circle cx="12" cy="50" r="5"/><circle cx="52" cy="50" r="5"/></g></svg>',
 "trust": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M6 32s10-16 26-16 26 16 26 16-10 16-26 16S6 32 6 32z" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="32" cy="32" r="8" fill="currentColor"/></svg>',
 "sec": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 6l20 8v16c0 14-9 23-20 28C21 53 12 44 12 30V14z" fill="none" stroke="currentColor" stroke-width="3"/><path d="M23 32l7 7 12-14" fill="none" stroke="currentColor" stroke-width="3.5"/></svg>',
}
themes = [
 ("rl", "Reinforcement learning", "Agents that learn decisions from data: treatment strategies for chronic disease, multi-agent and federated RL across IoT networks, self-healing edge systems, and navigation policies that can be explained.", "RL"),
 ("fed", "Federated learning", "Training across hospitals, sensors and devices without pooling raw data: medical images, disaster response, urban mobility and intrusion detection on small IoT hardware.", "Federated"),
 ("trust", "Trustworthy AI", "Models a domain expert can check: clinician-validated mental-health screening, explainable fraud detection and autonomous vehicles, fairness and bias detection.", "Trustworthy AI"),
 ("sec", "AI for security", "Phishing detection, threat intelligence for smart-city networks, anomaly detection in sensor networks and blockchain identity.", "Security"),
]
rb = '<header class="ph"><h1>Research</h1></header>'
rb += """<section class="focus">
<div class="focus-t">
<p class="label">Now</p>
<h2>Vision architectures at the CVIT Lab</h2>
<p>Deep learning research on CNN and Vision Transformer (ViT) architectures at National Central University, Taiwan. The project scope is confidential under lab policy until publication.</p>
<p class="label">Running thread</p>
<h2>When can a model be trusted?</h2>
<p>Explanations fast enough to run on a microcontroller, confidence scores that stay honest when the data shifts, and decision policies a clinician could inspect.</p>
</div>
<figure class="fig"><canvas id="tok" aria-label="An image drawn as a grid of patch tokens; tokens near the pointer are highlighted"></canvas><figcaption>How a Vision Transformer sees an image: a grid of patch tokens.</figcaption></figure>
</section>
<h2 class="kicker">Themes</h2><div class="themes">"""
for k, t, txt, tag in themes:
    rb += f'<article class="theme th-{k}"><div class="glyph">{G[k]}</div><h3>{e(t)}</h3><p>{e(txt)}</p><a href="publications.html#{tag.lower().replace(" ", "-")}">Papers on {e(t.lower() if k != "trust" else "trustworthy AI")}</a></article>'
rb += '</div>'
page("research.html", "Research", "Research themes of Shubneet: reinforcement learning, federated learning, trustworthy AI, AI for security, computer vision.", rb)

# ---------- Publications: sidebar filters + featured paper + list ----------
topics = ["All", "Vision", "RL", "Federated", "Trustworthy AI", "NLP and GenAI", "Health", "Environment", "Security", "Efficient ML", "Robotics", "Education"]
best = next(p for p in S if p[6] == BEST)
pb = '<header class="ph"><h1>Publications</h1><p class="lede">Papers and book chapters indexed in Scopus, and published patent applications.</p></header>'
pb += '<div class="toolbar"><label for="q" class="vh">Search publications</label><input class="search" id="q" type="search" placeholder="Search title or author"><label for="topic" class="vh">Topic</label><select id="topic" class="search sel">' + "".join(f'<option value="{e(t)}" data-slug="{t.lower().replace(" ", "-")}">{e("All topics" if t == "All" else t)}</option>' for t in topics) + '</select></div>'
pb += f'<div class="featured"><p class="fl">Best Paper Award, ICICC-2026</p><a class="ft" href="https://doi.org/{e(best[6])}">{e(best[0])}</a><p class="fa">{authors(best[1])}</p><p class="fv">Springer LNNS, {best[5]}</p></div>'
pb += '<div id="publist">'
for y in sorted({p[5] for p in S}, reverse=True):
    pb += f'<section class="yr"><h2>{y}</h2><ol class="cites">' + "".join(cite(p) for p in S if p[5] == y and p[6] != BEST) + '</ol></section>'
pb += '</div><p class="empty" id="empty" hidden>No publications match. Clear the search or choose All.</p>'
pb += '<h2 class="sub">Book chapters</h2><ol class="cites">' + "".join(cite(p, False) for p in CH) + '</ol>'
pb += '<details class="pat"><summary>Patent applications, Indian Patent Office</summary><ol class="patents">' + "".join(f'<li><span>{e(t)}</span><span class="pn">{e(n)}</span></li>' for t, n in PATENTS) + '</ol></details>'
page("publications.html", "Publications", "Publications, book chapters and patent applications by Shubneet.", pb)

# ---------- Experience: timeline + side cards ----------
xb = '<header class="ph"><h1>Experience</h1></header><div class="xlayout"><ol class="timeline">'
roles = [
 ("Aug 2026 – present", "Research Intern", "CVIT Lab, National Central University, Taiwan", ["Selected for TEEP, a competitive international research exchange.", "Deep learning research on CNN and Vision Transformer architectures; project scope confidential under lab policy.", "Second author of CSC-ViT, accepted at Ubi-Media 2027, Japan."], True),
 ("Dec 2025 – Feb 2026", "Data Annotator Intern", "PaladinAI, DeepGaze project", ["Collected and curated over 6,000 real-world video samples for DeepGaze, a deepfake detection model for AI security and intelligence.", "Organised large training datasets with consistent labels and metadata, and ran quality checks for law-enforcement and enterprise use."], False),
 ("Apr 2025", "Research and Analysis Intern", "Kraf Technologies", ["Led market research and competitor analysis for pricing and positioning.", "Designed product policies and recommended new features."], False),
]
for when, t, where, pts, now in roles:
    xb += f'<li class="{"now" if now else ""}"><span class="when">{e(when)}</span><h3>{e(t)}</h3><p class="where">{e(where)}</p>' + (('<ul>' + "".join(f"<li>{e(x)}</li>" for x in pts) + '</ul>') if pts else "") + '</li>'
xb += """</ol><aside class="xside">
<section class="card" id="honours"><h2>Honours</h2><dl><dt>Best Paper Award</dt><dd>ICICC-2026, Springer, 2026</dd><dt>Winner, Data Sense 2025</dt><dd>CIS, Chandigarh University</dd></dl></section>
</aside></div>"""
page("experience.html", "Experience", "Experience and honours of Shubneet.", xb)

# ---------- Projects: result cards + skill clusters ----------
projects = [
 ("Fast explainability for TinyML and edge models", "Python, PyTorch, Shapley values, KernelSHAP", "350–1,800×", "faster than KernelSHAP and exact Shapley, at 0.86 Spearman correlation with ground truth",
  "Benchmarked exact Shapley enumeration, KernelSHAP and an original amortised explainer network for real-time, on-device explanations. KernelSHAP turned out slower than exact enumeration when there are few features, a practical result for TinyML deployment."),
 ("Calibration and uncertainty under distribution shift", "Python, PyTorch", "3–5×", "lower calibration error with isotonic and Platt scaling than temperature scaling",
  "Compared temperature scaling, Platt scaling, isotonic regression and deep ensembles on three tabular datasets under synthetic covariate shift at four severity levels. Deep ensembles alone did not replace explicit calibration."),
 ("Reinforcement learning for chronic disease treatment", "Python, reinforcement learning, simulation", "~57%", "better than a random-action baseline, with stable convergence",
  "An RL agent that learns treatment strategies for glucose, blood pressure and heart rate in a simulated patient environment."),
 ("Earthquake risk prediction platform", "Python, USGS API, Random Forest, DBSCAN, Streamlit, Folium", "95%", "accuracy with Random Forest and Gradient Boosting",
  "Region-based risk assessment from USGS data with DBSCAN clustering, an early-warning component and an interactive map dashboard."),
]
jb = '<header class="ph"><h1>Projects</h1></header><div class="pgrid">'
for i, (t, stack, big, cap, d) in enumerate(projects):
    jb += f'<article class="pcard pc{i}"><div class="pm"><span class="big">{e(big)}</span><span class="cap">{e(cap)}</span></div><div class="pb"><h3>{e(t)}</h3><p>{e(d)}</p><p class="stack">{e(stack)}</p></div></article>'
jb += '</div>'
skills = [("Languages", ["Python", "SQL", "R"]), ("Machine learning", ["PyTorch", "TensorFlow", "scikit-learn", "Reinforcement learning", "BERT", "spaCy"]),
          ("Analytics", ["EDA", "Data cleaning", "Visualisation", "Statistics"]), ("Tools", ["pandas", "NumPy", "Streamlit", "Power BI", "Tableau", "Excel", "Git"])]
jb += '<div class="sk"><section><h2 class="kicker">Skills</h2>' + "".join(f'<div class="skrow"><span class="skl">{e(k)}</span><span class="tags">' + "".join(f"<span>{e(x)}</span>" for x in v) + '</span></div>' for k, v in skills) + '</section>'
jb += '<section><h2 class="kicker">Certifications</h2><ul class="certs"><li>Google Data Analytics</li><li>Python for Everybody</li><li>The Structured Query Language (SQL)</li><li>Microsoft AI and ML Engineering</li></ul></section></div>'
page("projects.html", "Projects", "Research projects, skills and certifications of Shubneet.", jb)

# ---------- Contact: one focused card ----------
cb = f"""<section class="contact">
<h1>Get in touch</h1>
<p>Questions about my work, or interested in collaborating? Email is the fastest way to reach me.</p>
<p class="mail"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<div class="btns center"><button class="btn pri" id="copy" type="button">Copy email</button><a class="btn" href="{LINKEDIN}">LinkedIn</a></div>
<div class="ids"><a href="{SCOPUS}"><b>Scopus</b>60161177100</a><a href="{ORCID}"><b>ORCID</b>0009-0004-9748-380X</a><a href="{GITHUB}"><b>GitHub</b>JeetShubneet27</a></div>
<p class="muted small">CVIT Lab, National Central University, Taoyuan, Taiwan</p>
</section>"""
page("contact.html", "Contact", "Contact Shubneet.", cb)
print("ok")
