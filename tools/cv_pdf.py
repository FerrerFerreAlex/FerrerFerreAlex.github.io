"""Regenerate files/AlexFerrer_CV.pdf from cv.qmd.  Usage: python3 tools/cv_pdf.py"""
import re, subprocess, tempfile, shutil, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUARTO = os.path.expanduser('~/opt/quarto-1.6.42/bin/quarto')
s = open(os.path.join(ROOT, 'cv.qmd')).read()
s = re.sub(r'^---[\s\S]*?---\n', '', s)
s = re.sub(r'\[Download PDF\]\([^)]*\)\{[^}]*\}\n', '', s)
s = re.sub(r'::: \{\.paris-strip\}[\s\S]*?:::\n', '', s)
s = re.sub(r'\nThe Marie Curie years in Paris.*\n', '\n', s)
s = re.sub(r" The full list, with slides,.*page\.\n", "\n\n## All talks\n\n" + open(os.path.join(ROOT, "_talks.md")).read(), s)
s = s.replace('(cv.qmd#grants)', '')
s = re.sub(r' \{#[a-z-]+\}', '', s)
s = re.sub(r'\]\(([a-z]+)\.qmd(#[^)]*)?\)', lambda m: '](https://ferrerferrealex.github.io/' + m.group(1) + '.html' + (m.group(2) or '') + ')', s)
s = re.sub(r'^## ', '# ', s, flags=re.M)
hdr = f'''---
title: "Alex Ferrer"
subtitle: "Curriculum vitae"
author: "Associate Professor, Universitat Politècnica de Catalunya · Researcher, CIMNE CAMMS and LaCàN"
date: {datetime.date.today().isoformat()}
date-format: "MMMM YYYY"
format:
  pdf:
    documentclass: article
    pdf-engine: pdflatex
    papersize: a4
    fontsize: 10pt
    geometry: [margin=2cm]
    colorlinks: true
    linkcolor: "black"
    urlcolor: "blue"
    include-in-header:
      text: |
        \\usepackage{{newtxtext,newtxmath}}
        \\usepackage{{enumitem}}
        \\setlist{{itemsep=1pt,topsep=2pt}}
        \\usepackage{{titlesec}}
        \\definecolor{{skyblue}}{{RGB}}{{0,154,205}}
        \\titleformat{{\\section}}{{\\large\\bfseries\\color{{skyblue}}}}{{}}{{0pt}}{{}}[\\titlerule]
---

alex.ferrer@upc.edu · aferrer@cimne.upc.edu · https://ferrerferrealex.github.io · ORCID 0000-0003-1011-0230

'''
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, 'AlexFerrer_CV.qmd'); open(f, 'w').write(hdr + s)
    subprocess.run([QUARTO, 'render', f, '--to', 'pdf'], check=True, cwd=d)
    os.makedirs(os.path.join(ROOT, 'files'), exist_ok=True)
    shutil.copy(os.path.join(d, 'AlexFerrer_CV.pdf'), os.path.join(ROOT, 'files', 'AlexFerrer_CV.pdf'))
print('ok')
