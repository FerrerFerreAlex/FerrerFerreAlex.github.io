#!/usr/bin/env python3
"""Generate talks.qmd (page grouped by type) and _talks.md (flat list used by the CV PDF).
Edit the lists below and run:  python3 -I tools/talks.py"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (date shown, sort key yyyymm, event, event url or '', place, title or '', extra markdown links)
INVITED = [
    ("7 Apr 2027", 202704, "School lecture, UKACM 2027", "", "Glasgow, UK", "", "(upcoming)"),
    ("20 Nov 2025", 202511, "Seminar, EPFL", "", "Lausanne, Switzerland", "Additive manufacturing constraints in topology optimization", "[Slides](https://docs.google.com/presentation/d/1gFIo5w3UtgUUAuMxwP1TGLxT-5K3Yp2Ukf3LVx3PHRY/edit)"),
    ("27–31 Oct 2025", 202510, "RICAM Special Semester, Workshop: Advanced techniques for design optimization in engineering applications", "https://www.ricam.oeaw.ac.at/specsem/specsem2025/workshop2/", "Linz, Austria", "Additive manufacturing constraints in topology optimization", "[Slides](https://docs.google.com/presentation/d/1aS2Vme8QyTtRc63Qqm7TtbFU1cNDdRnXeBhMcz80L1Y/edit)"),
    ("24–25 Mar 2025", 202503, "New Frontiers in Homogenization and Fractional Calculus, CRM", "https://www.crm.cat/school-on-new-frontiers-in-homogenization-and-fractional-calculus/", "Barcelona, Spain", "Dehomogenization in stress minimization problems", ""),
    ("30–31 Jan 2025", 202501, "1st GIMC–SEMNI joint workshop", "https://gimc.semni.org/", "Barcelona, Spain", "Dehomogenization of structures with spatially varying complex inclusions", ""),
    ("6–8 Mar 2024", 202403, "A 3 × 60 tour of optimal design", "https://membres-ljk.imag.fr/Charles.Dapogny/180.html", "Autrans, France", "Dehomogenization in stress minimization problems", ""),
    ("16 Mar 2023", 202303, "Research seminar, Institut für Analysis und Scientific Computing, TU Wien", "", "Vienna, Austria", "Structural optimization: past and recent advances", "[Slides](https://drive.google.com/file/d/1eFBE2yl7hyMDLKxNZjwQ3x-Lpyu9mnkR/view)"),
    ("14 Mar 2023", 202303, "Research seminar, Department of Mathematics, JKU Linz", "https://numa.jku.at/teaching/courses/2023s/research-seminar/", "Linz, Austria", "Structural optimization: past and recent advances", "[Slides](https://drive.google.com/file/d/1eFBE2yl7hyMDLKxNZjwQ3x-Lpyu9mnkR/view)"),
    ("8 Mar 2023", 202303, "Coffee seminar, PDE group, The Queen's College, University of Oxford", "", "Oxford, UK", "Structural optimization: past and recent advances", "[Slides](https://drive.google.com/file/d/1lyKv2ugW6rqGJzFOQpj4Bo8AsqNngIyb/view)"),
    ("7 Mar 2023", 202303, "Numerical Analysis Group, University of Oxford", "https://www.maths.ox.ac.uk/node/62251", "Oxford, UK", "Dehomogenization: a new technique for multi-scale topology optimization", "[Slides](https://drive.google.com/file/d/1Ns4IJ1goYpUYpOUVTrai8k_LXAWN2e2M/view)"),
    ("3 Nov 2021", 202111, "Keynote, MECOM 2021, Argentine Congress on Computational Mechanics", "", "online", "Stress minimization for lattice structures", "[Video](https://www.youtube.com/watch?v=byX-h1FdMdQ)"),
    ("Jan 2021", 202101, "WCCM-ECCOMAS 2020, invited talk in MS122", "", "online", "Stress minimization for lattice structures", ""),
    ("7 Dec 2018", 201812, "ANR SHAPO, Shape Optimization days", "http://www.velichkov.it/workshop_shapo.html", "Grenoble, France", "Connecting shape and topological derivatives with the SIMP method", ""),
    ("4 Dec 2018", 201812, "Seminar, Centre de Mathématiques Appliquées (CMAP), École Polytechnique", "", "Palaiseau, France", "A consistent relaxation of optimal design problems for coupling shape and topological derivatives: numerical aspects", ""),
    ("17 Nov 2017", 201711, "Applied Mathematics seminar, ETSI, Universidad de Castilla-La Mancha", "", "Ciudad Real, Spain", "SIMP-ALL: a generalized SIMP method based on topological and shape derivatives", ""),
    ("18 Oct 2017", 201710, "Seminar, UPC", "", "Castelldefels, Spain", "Multi-scale topological design of structural materials: an integrated approach", ""),
    ("1 Jun 2017", 201706, "Seminar, Faculdade de Ciências, Universidade de Lisboa", "", "Lisbon, Portugal", "Topological derivative for two-scale topology optimization", ""),
    ("23 Jun 2016", 201606, "Seminar, Laboratoire de Mathématiques d'Avignon", "", "Avignon, France", "An efficient tool for multi-scale material design and structural topology optimization", ""),
    ("25 Sep 2013", 201309, "Seminar, CIMNE", "", "Barcelona, Spain", "Hierarchical multiscale optimization of microstructure arrangement and macroscopic topology in computational material design", ""),
]

CONFERENCE = [
    ("27–30 Jun 2027", 202706, "COUPLED 2027, XII International Conference on Coupled Problems in Science and Engineering, invited session IS045", "https://coupled2027.cimne.com/", "Palma, Spain", "", "(upcoming)"),
    ("9–11 Sep 2025", 202509, "SIM-AM 2025, 5th International Conference on Simulation for Additive Manufacturing", "https://sim-am2025.cimne.com/", "Pavia, Italy", "Dehomogenization in stress minimization problems", ""),
    ("4–6 Jun 2025", 202506, "Math to Product (M2P 2025)", "", "Valencia, Spain", "PDE-constrained optimization using homogenization for topology optimization and phase-field fracture mechanics (invited session IS20)", ""),
    ("4–6 Sep 2024", 202409, "CMN 2024, Congress on Numerical Methods in Engineering", "https://www.ua.pt/en/cmn", "Aveiro, Portugal", "Optimization and dehomogenization of structures with spatially varying complex inclusions", ""),
    ("3–7 Jun 2024", 202406, "ECCOMAS 2024, 9th European Congress on Computational Methods in Applied Sciences and Engineering, invited talk in MS162", "https://eccomas2024.org/", "Lisbon, Portugal", "Dehomogenization in stress minimization", ""),
    ("25–28 Sep 2023", 202309, "EUCCO 2023, 6th European Conference on Computational Optimization", "", "Heidelberg, Germany", "Dehomogenization in stress minimization problems", "[Slides](https://drive.google.com/file/d/1YMopQeLL03l-CcYNzp3JlfblErLRTk1z/view)"),
    ("20–25 Aug 2023", 202308, "ICIAM 2023, 10th International Congress on Industrial and Applied Mathematics", "https://iciam2023.org/", "Tokyo, Japan", "Dehomogenization in stress minimization problems", ""),
    ("5–9 Jun 2023", 202306, "WCSMO-15, 15th World Congress of Structural and Multidisciplinary Optimization", "", "Cork, Ireland", "Dehomogenization in stress minimization problems", "[Slides](https://drive.google.com/file/d/1VpIRr_vq6RjuC4K0wNx7w8VITxvFZNcb/view)"),
    ("30 May–1 Jun 2023", 202305, "M2P 2023, Emerging Technologies in Computational Science for Industry, Sustainability and Innovation", "", "Taormina, Italy", "Dehomogenization in topology optimization", ""),
    ("12–14 Sep 2022", 202209, "CMN 2022, Congress on Numerical Methods in Engineering", "https://congress.cimne.com/cmn2022/eng/default.asp", "Las Palmas de Gran Canaria, Spain", "Stress minimization for lattice structures", ""),
    ("5–9 Jun 2022", 202206, "ECCOMAS 2022, 8th European Congress on Computational Methods in Applied Sciences and Engineering", "", "Oslo, Norway", "Stress minimization for lattice structures", "[Slides](https://drive.google.com/file/d/1fYE576FddAWcw8itx8tWDSZFs_JdoZof/view)"),
    ("7–9 Sep 2021", 202109, "COMPLAS 2021, International Conference on Computational Plasticity", "https://complas2021.cimne.com/", "Barcelona, Spain", "Stress minimization for lattice structures", ""),
    ("13–18 Jun 2021", 202106, "WCSMO-14, 14th World Congress of Structural and Multidisciplinary Optimization", "", "online", "Stress minimization for lattice structures", ""),
    ("May 2021", 202105, "SIAM Conference on Mathematical Aspects of Materials Science (MS21), MS58", "", "online", "", ""),
    ("Jan 2020", 202001, "Vercors 2020, workshop on shape and topology optimization", "", "Vercors, France", "Stress minimization for lattice structures (with P. Geoffroy-Donders and G. Allaire)", ""),
    ("1–3 Sep 2019", 201909, "SIM-AM 2019, 2nd International Conference on Simulation for Additive Manufacturing", "", "Pavia, Italy", "Stress minimization for lattice structures", ""),
    ("3 Jul 2019", 201907, "CMN 2019, Congress on Numerical Methods in Engineering", "", "Guimarães, Portugal", "SIMP-ALL: a generalized SIMP method based on the topological derivative concept", ""),
    ("3–5 Jul 2017", 201707, "CMN 2017, Congress on Numerical Methods in Engineering", "", "Valencia, Spain", "Computational design of structures and materials: from micro-scale to macro-scale", ""),
    ("8–9 Jun 2017", 201706, "JOFA 2017, Journées Optimisation de Formes et Applications", "", "Limoges, France", "A consistent relaxation of optimal design problems for coupling shape and topological derivatives", ""),
    ("5–9 Jun 2017", 201706, "WCSMO-12, 12th World Congress of Structural and Multidisciplinary Optimization", "", "Braunschweig, Germany", "A generalized SIMP method based on topological and shape derivatives", ""),
    ("5–10 Jun 2016", 201606, "ECCOMAS 2016, 7th European Congress on Computational Methods in Applied Sciences and Engineering", "", "Crete, Greece", "Numerical tools for multi-scale material design and structural topology optimization", ""),
    ("23–25 May 2016", 201605, "Conference in honour of P. Ladevèze's 70th birthday", "", "Cachan, France", "Multi-scale topological design: a vademecum-based approach", ""),
    ("1–3 Sep 2015", 201509, "COMPLAS 2015, XIII International Conference on Computational Plasticity", "", "Barcelona, Spain", "An efficient tool for multi-scale material design and structural topology optimization; Computational design of engineering materials", ""),
    ("29 Jun–2 Jul 2015", 201507, "CMN 2015, Congress on Numerical Methods in Engineering", "", "Lisbon, Portugal", "On multi-scale structural topology optimization and material design", ""),
    ("2–4 Feb 2015", 201502, "CSMA–SEMNI workshop", "", "Biarritz, France", "Towards real-time analysis in multi-scale computational design of engineering materials", ""),
    ("20–25 Jul 2014", 201407, "WCCM XI – ECCM V – ECFD VI", "", "Barcelona, Spain", "On macro/microstructure optimization techniques in multiscale computational material design", ""),
    ("Sep 2013", 201309, "COMPLAS 2013, XII International Conference on Computational Plasticity", "", "Barcelona, Spain", "Hierarchical multiscale optimization of microstructure arrangement and macroscopic topology in computational material design", ""),
]

POSTERS = [
    ("8–10 Dec 2021", 202112, "Rencontre en Calcul des Variations (GDR CALVA)", "", "Nancy, France", "Stress minimization for lattice structures", ""),
    ("Oct 2019", 201910, "New trends in PDE-constrained optimization, RICAM Special Semester", "", "Linz, Austria", "Stress minimization for lattice structures (with G. Allaire)", ""),
    ("Oct 2019", 201910, "JOFA 2019, Journées Optimisation de Formes et Applications", "", "Paris, France", "Stress minimization for lattice structures (with G. Allaire)", ""),
    ("4 Jul 2017", 201707, "CMN 2017, Congress on Numerical Methods in Engineering", "", "Valencia, Spain", "", ""),
]

ORGANIZED = [
    ("14–16 Jun 2027", 202706, "ADMOS 2027, XIII International Conference on Adaptive Modeling and Simulation", "https://admos2027.cimne.com/", "Barcelona, Spain", "Mini-symposium, with M. Giacomini and J. Príncipe (upcoming)", ""),
    ("1–3 Jul 2026", 202607, "CMN 2026, Congress on Numerical Methods in Engineering", "", "Gijón, Spain", "Thematic session TS-030: New trends in shape and topology optimization, with E. Nadal and J. Martínez-Frutos; thematic session TS027: Optimal control, with J. J. Muñoz", ""),
    ("5–9 Jul 2027", 202707, "ESMC 2027, European Solid Mechanics Conference", "", "Louvain-la-Neuve, Belgium", "Mini-symposium on shape and topology optimization, with F. Jouve (upcoming)", ""),
    ("23–25 Sep 2026", 202609, "HyperTop 2026 workshop", "https://hypertop.cimne.com/", "CIMNE, Barcelona", "Co-organizer, with A. Laurain, E. Comellas, J. Príncipe, R. Rubio and J. C. Bellido", ""),
    ("9–11 Sep 2025", 202509, "SIM-AM 2025", "https://sim-am2025.cimne.com/", "Pavia, Italy", "Invited session IS17: New applications of topology optimization in the context of additive manufacturing, with F. Auricchio and B. Bogosel", ""),
    ("8–10 Jul 2025", 202507, "MATCOMP 2025, XVI Congreso Nacional de Materiales Compuestos", "https://matcomp2025.cimne.com/", "Barcelona, Spain", "Scientific committee", ""),
    ("7–11 Jul 2025", 202507, "ESMC 2025, 12th European Solid Mechanics Conference", "https://esmc2025.sciencesconf.org/", "Lyon, France", "Mini-symposium 7.6 on shape and topology optimization, with F. Jouve", ""),
    ("9–11 Jun 2025", 202506, "ADMOS 2025, XII International Conference on Adaptive Modeling and Simulation", "https://admos2025.cimne.com/", "Barcelona, Spain", "Mini-symposium: Advances in geometrical model generation based on shape and topology optimization tools, with J. J. Ródenas, E. Nadal, O. Navarro and J. Martínez-Frutos", ""),
    ("4–6 Jun 2025", 202506, "M2P 2025", "", "Valencia, Spain", "Session co-organizer", ""),
    ("4–6 Sep 2024", 202409, "CMN 2024", "https://www.ua.pt/en/cmn", "Aveiro, Portugal", "Session TS16: Recent advances in shape and topology optimization, with J. Martínez-Frutos", ""),
    ("2024", 202401, "Math-SOMMa Junior Meeting, CRM", "", "Barcelona, Spain", "Organizing committee", ""),
    ("26–28 Jul 2023", 202307, "SIM-AM 2023", "https://sim-am2023.cimne.com/", "Munich, Germany", "Mini-symposium: Advanced methods and innovative technologies for the optimal design of structures and materials, with M. Giacomini, S. Perotto and N. Ferro", ""),
    ("30 May–1 Jun 2023", 202305, "M2P 2023", "", "Taormina, Italy", "Invited session: Recent advances in shape and topology optimization, joint with F. Jouve", ""),
    ("May 2021", 202105, "SIAM MS21", "", "online", "Mini-symposium MS58: Shape, topology and material optimization, with S. Amstutz", ""),
    ("3–4 Dec 2019", 201912, "PGMO Days 2019", "", "EDF Lab Paris-Saclay, France", "Session on shape optimization", ""),
    ("1–3 Jul 2019", 201907, "CMN 2019", "", "Guimarães, Portugal", "Symposium: Recent advances in shape and topology optimization", ""),
]

# (date, key, event, url, place, title, presenter)
GROUP = [
    ("1 Jul 2026", 202607, "ICMAMS 2026, 5th International Conference on Mechanics of Advanced Materials and Structures", "", "Toulouse, France", "Geometric control of anisotropy in periodic microstructures via area-preserving lattice deformation", "G. Mendonça Nunes, with F. Otero"),
    ("5 Jun 2025", 202506, "CFRAC 2025, Computational Modelling of Fracture and Failure of Materials and Structures", "", "Porto, Portugal", "Enhanced phase-field model: parametrization of void inclusion for material degradation", "G. Villalta, with F. Otero"),
    ("19–24 Jul 2026", 202607, "WCCM-ECCOMAS 2026", "https://wccm-eccomas2026.org/", "Munich, Germany", "Orientation-dependent degradation for anisotropic phase-field fracture", "G. Villalta, with F. Otero"),
    ("19–24 Jul 2026", 202607, "WCCM-ECCOMAS 2026", "https://wccm-eccomas2026.org/", "Munich, Germany", "EIFEM as a new preconditioning technique for large scale lattice simulation and optimization", "R. Rubio, with J. A. Hernández and P. Antolín"),
    ("19–24 Jul 2026", 202607, "WCCM-ECCOMAS 2026", "https://wccm-eccomas2026.org/", "Munich, Germany", "Topology optimization with approximated constraints on multi-interface stiffness matrices", "J. A. Torres, with F. Otero"),
    ("1–3 Jul 2026", 202607, "CMN 2026", "https://cmn2026.semni.org/", "Gijón, Spain", "Anisotropy in phase-field fracture via homogenized orientation-dependent degradation", "G. Villalta, with F. Otero"),
    ("3 Jun 2026", 202606, "Jornada CIMNE–CEAM", "", "", "", "J. A. Torres"),
    ("26–28 Jul 2023", 202307, "SIM-AM 2023, in our mini-symposium", "https://sim-am2023.cimne.com/", "Munich, Germany", "Additive manufacturing constraints in topology optimization through anisotropic perimeter", "J. A. Torres"),
    ("18–22 Jan 2027", 202701, "VIII Congreso de Jóvenes Investigadores, RSME", "", "Zaragoza, Spain", "A regularized particle method for the perimeter functional with a Wasserstein gradient flow implementation", "A. A. Méndez Hernández (upcoming)"),
    ("23–25 Sep 2026", 202609, "HyperTop 2026 (poster)", "https://hypertop.cimne.com/", "CIMNE, Barcelona", "A mollified approach to the minimal compliance problem. Topology optimization with an optimal transport flavor", "A. A. Méndez Hernández, with I. Romero"),
    ("28 May 2026", 202605, "EMMC 2026, European Mechanics of Materials Conference", "", "", "Isotropic phase-field models: linking degradation to microstructural homogenisation", "G. Villalta, with F. Otero"),
    ("27–31 Oct 2025", 202510, "RICAM Special Semester workshop (poster)", "https://www.ricam.oeaw.ac.at/specsem/specsem2025/workshop2/", "Linz, Austria", "Additive manufacturing constraints in topology optimization", "J. A. Torres"),
    ("8–10 Jul 2025", 202507, "MATCOMP 2025", "https://matcomp2025.cimne.com/", "Barcelona, Spain", "Definition of shell-like reduced-order models for studying laminated composite structures with discontinuities", "F. Turon, with F. Otero and X. Martínez"),
    ("8–10 Jul 2025", 202507, "MATCOMP 2025", "https://matcomp2025.cimne.com/", "Barcelona, Spain", "Non-linear filtering for local minimum length and overhang control in topology optimization", "J. A. Torres, with M. Esmail and F. Otero"),
    ("9–11 Jun 2025", 202506, "ADMOS 2025", "https://admos2025.cimne.com/", "Barcelona, Spain", "Local perimeter and non-linear filtering for controlling minimum length and overhang in topology optimization", "J. A. Torres, with M. Esmail and F. Otero"),
    ("4–6 Jun 2025", 202506, "M2P 2025", "", "Valencia, Spain", "Preconditioning iterative solvers via reduced-order modelling for the simulation of lattice structures", "R. Rubio, with J. A. Hernández"),
    ("25–28 May 2025", 202505, "COUPLED 2025, ECCOMAS thematic conference", "", "Villasimius, Italy", "Local perimeter and non-linear filtering for minimum length and overhang control in topology optimization", "J. A. Torres, with M. Esmail and F. Otero"),
    ("30–31 Jan 2025", 202501, "1st GIMC–SEMNI joint workshop", "https://gimc.semni.org/", "Barcelona, Spain", "Definition of shell-like reduced-order models compatible with classical shell theories", "F. Turon, with F. Otero and X. Martínez"),
    ("22 Jan 2025", 202501, "LaCàN seminar, UPC", "", "Barcelona, Spain", "Preconditioning iterative solvers via reduced-order modelling", "R. Rubio"),
    ("4–6 Sep 2024", 202409, "CMN 2024", "https://www.ua.pt/en/cmn", "Aveiro, Portugal", "Preconditioning iterative solvers via reduced-order modelling for the simulation of lattice structures", "R. Rubio, with J. A. Hernández"),
    ("4–6 Sep 2024", 202409, "CMN 2024", "https://www.ua.pt/en/cmn", "Aveiro, Portugal", "Topological derivative in constrained optimization problems via the null-space algorithm", "J. A. Torres, with F. Otero"),
    ("4–6 Sep 2024", 202409, "CMN 2024", "https://www.ua.pt/en/cmn", "Aveiro, Portugal", "Phase-field damage models via homogenization", "G. Villalta, with F. Otero"),
    ("11 Jul 2024", 202407, "AMADE Days", "", "Girona, Spain", "Topology optimization with additive manufacturing constraints", "J. A. Torres, with F. Otero"),
    ("3–7 Jun 2024", 202406, "ECCOMAS 2024", "https://eccomas2024.org/", "Lisbon, Portugal", "Length scales and overhang control for level set and density approaches via perimeter minimization", "J. A. Torres, with F. Otero"),
    ("9 May 2024", 202405, "NewFrac 2024 conference, FEUP", "", "Porto, Portugal", "Phase-field damage models via homogenization", "G. Villalta, with F. Otero"),
    ("2023", 202301, "MATCOMP 2023", "", "Gijón, Spain", "Analysis of composite beams using reduced-order modelling", "R. Rubio, with J. A. Hernández and X. Martínez"),
    ("5–9 Jun 2022", 202206, "ECCOMAS 2022", "", "Oslo, Norway", "", "A. Fabra"),
]

INDUSTRY = [
    ("11 Mar 2025", 202503, "Secpho, the Catalan photonics and deep-tech cluster", "", "", "Design of CubeSats with topology optimization", "[Video](https://www.youtube.com/watch?v=N3NHclIc6kE)"),
    ("Sep 2025", 202509, "AVIC delegation visit to UPC", "", "Terrassa, Spain", "Design of lightweight structures", ""),
    ("27 Nov 2024", 202411, "Visit of the AVIC Shenyang Aerodynamics Research Institute to CIMNE", "", "Barcelona, Spain", "Design of advanced materials and structures for aerospace and aeronautical industries", ""),
    ("24 Oct 2024", 202410, "Presentation to AVIC INTL, EETAC-UPC", "", "Castelldefels, Spain", "Design of lightweight structures", ""),
    ("27 Oct 2017", 201710, "Seminar at Altair Engineering", "https://www.altair.com.es/", "Barcelona, Spain", "New perspectives in topology optimization", ""),
]


def ev(name, url):
    return f"[{name}]({url})" if url else name


def line(d, k, name, url, place, title, extra, presenter=None):
    s = f"- **{d}** · {ev(name, url)}"
    if place:
        s += f", {place}"
    s += "."
    if title:
        s += f" *{title}*."
    if presenter:
        s += f" Presented by {presenter}."
    if extra:
        s += f" {extra}"
    return s


def section(rows, group=False):
    rows = sorted(rows, key=lambda r: -r[1])
    out, year = [], None
    for r in rows:
        y = str(r[1])[:4]
        if y != year:
            out.append(f"\n**{y}**\n")
            year = y
        if group:
            d, k, n, u, p, t, pres = r
            out.append(line(d, k, n, u, p, t, "", pres))
        else:
            out.append(line(*r))
    return "\n".join(out) + "\n"


n_talks = sum(1 for r in INVITED + CONFERENCE if "upcoming" not in r[-1])
page = f"""---
title: "Talks"
description: "Invited talks, conference talks, posters and sessions organized by Alex Ferrer since 2013, with slides and videos."
toc: true
toc-location: right
toc-title: "On this page"
---

Invited talks and seminars, conference talks, posters, the sessions I have organized, and talks given by members of the group. Slides and videos are linked when available. {n_talks} talks since 2013.

## Invited talks and seminars
{section(INVITED)}
## Conference talks
{section(CONFERENCE)}
## Posters
{section(POSTERS)}
## Mini-symposia, sessions and workshops organized
{section(ORGANIZED)}
## Talks by the group
Talks presented by PhD students and postdocs of the group on joint work.
{section(GROUP, group=True)}
## Industry and outreach
{section(INDUSTRY)}"""
open(os.path.join(ROOT, "talks.qmd"), "w").write(page)

# flat list for the CV PDF (own talks only)
flat = sorted(INVITED + CONFERENCE + POSTERS, key=lambda r: -r[1])
open(os.path.join(ROOT, "_talks.md"), "w").write("\n".join(line(*r) for r in flat) + "\n")
print("talks.qmd and _talks.md written:", n_talks, "talks")
