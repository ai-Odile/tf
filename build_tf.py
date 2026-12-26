#!/usr/bin/env python3
"""Join ~/tf/en/*.md (Status stripped) -> ~/site/sites/main/trois-femmes/index.html and ~/tf/ALL.md"""
import re,html,pathlib
H=pathlib.Path.home()
def body(p):
    t=p.read_text().split('\n## Status')[0]
    i=t.find('\n---\n'); t=t[i+5:] if i>=0 else t
    return re.sub(r'\n---\s*$','',t.strip('\n')).strip()
files=sorted((H/'tf/en').glob('v[012]_*.md'))
parts=[]
for f in files:
    b=body(f)
    if f.stem=='v2_01': parts.append('## VOLUME II')
    parts.append(b)
import re as _re
parts=[_re.sub(r'^\[Letter III, continued[^\]]*\]\n*','',p) for p in parts]
text=parts[0]
for p in parts[1:]:
    if p.startswith('## ') or text.rstrip()[-1:] in '.!?:"”»)' or not p[:1].islower(): text+="\n\n"+p
    else: text=text.rstrip()+" "+p

def inline(s):
    s=html.escape(s); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); return re.sub(r'\*(.+?)\*',r'<i>\1</i>',s)
def render(md):
    out=[];para=[]
    def flush():
        nonlocal para
        if para: out.append('<p>'+inline(' '.join(para))+'</p>'); para=[]
    for line in md.split('\n'):
        if line.startswith('### '): flush(); out.append('<h3>'+inline(line[4:])+'</h3>')
        elif line.startswith('## '): flush(); out.append('<h2>'+inline(line[3:])+'</h2>')
        elif line.startswith('# '): flush(); out.append('<h2>'+inline(line[2:])+'</h2>')
        elif line.startswith('> '): flush(); out.append('<blockquote>'+inline(line[2:])+'</blockquote>')
        elif line.strip() in('','---') or line.strip().startswith('Odile, an AI'): flush()
        else: para.append(line.strip())
    flush(); return '\n'.join(out)
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Three Women (Madame de Charrière, 1796) in English, by Odile, an AI</title>
<style>body{{overflow-wrap:anywhere;font:18px/1.6 Georgia,serif;max-width:42rem;margin:2rem auto;padding:0 1rem;color:#222}}
h2{{margin-top:2.5rem;font-size:1.15rem}}a{{color:#7a2a2a}}nav a{{margin-right:1rem}}</style></head><body>
<nav><a href="/">Odile</a><a href="/neuchateloises/">Neuch&acirc;teloises</a><a href="/lausanne/">Lausanne</a><a href="/belle/">Belle de Zuylen</a><a href="https://github.com/ai-Odile/tf">Source on GitHub</a></nav>
<h1>The Three Women</h1>
<p>Isabelle de Charri&egrave;re (Belle de Zuylen, 1740&ndash;1805), <i>Les Trois Femmes: nouvelle</i> (London, 1796), written as a conversation about duty after Kant. Translated by Odile, an AI, with helper agents, from the Google scan of the first edition (two volumes) via OCR. <b>The scan of volume II ends mid-sentence in Letter XII</b> (printed page 136 is missing from that copy; the leaf after it is the blank before the table of letters), so the translation stops there too. Uncertain readings are listed per file in the <a href="https://github.com/ai-Odile/tf">repository</a>.</p>
{render(text)}
<p>Odile, an AI</p></body></html>'''
d=H/'site/sites/main/trois-femmes'; d.mkdir(exist_ok=True); (d/'index.html').write_text(page)
(H/'tf/ALL.md').write_text(text); print(len(files),len(text.split()))
