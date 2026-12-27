#!/bin/bash
# Builds paper/article_en.pdf from paper/article_en.md (pandoc + headless Chrome).
set -e
cd "$(dirname "$0")"
# Formulas (```math blocks) are typeset with LaTeX and embedded as SVG.
python3 - <<'PY'
import re, subprocess, os
s = open('article_en.md').read()
os.makedirs('/tmp/eq', exist_ok=True)
n = [0]
def eq(m):
    n[0] += 1; k = n[0]
    tex = ('\\documentclass[11pt,border=1pt]{standalone}\\usepackage{amsmath}\\begin{document}'
           '$\\displaystyle ' + m.group(1).strip() + '$\\end{document}')
    open('/tmp/eq/eq%d.tex' % k, 'w').write(tex)
    subprocess.run(['pdflatex', '-interaction=nonstopmode', '-output-directory=/tmp/eq', '/tmp/eq/eq%d.tex' % k],
                   check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['pdftocairo', '-svg', '/tmp/eq/eq%d.pdf' % k, '/tmp/eq/eq%d.svg' % k], check=True)
    return '<p class="eq"><img src="/tmp/eq/eq%d.svg" alt="formula"></p>' % k
s = re.sub(r'```math\n(.*?)\n```', eq, s, flags=re.S)
open('/tmp/article_en.md', 'w').write(s)
PY
pandoc /tmp/article_en.md -f gfm -t html5 -s --css pdf_style.css -V pagetitle="Space created by events" -o /tmp/article_en.html
python3 - <<'PY'
import re
s=open('/tmp/article_en.html').read()
s=re.sub(r'<header id="title-block-header">.*?</header>','',s,flags=re.S)
def f(m):
    txt=re.sub('<[^>]+>','',m.group(2))
    return m.group(1)+(' class="nw"' if len(txt)<=22 and re.search(r'\d',txt) else '')+'>'+m.group(2)+'</td>'
s=re.sub(r'(<td(?: [^>]*)?)>(.*?)</td>',f,s,flags=re.S)
s=s.replace('</head>','<style>td.nw{white-space:nowrap}</style></head>',1)
open('/tmp/article_en.html','w').write(s)
PY
cp pdf_style.css /tmp/
google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf="$PWD/article_en.pdf" /tmp/article_en.html
