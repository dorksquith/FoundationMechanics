"""Build one Colab-ready notebook per chapter from the chapter's 🐍 Optional Python box.

Run from the book folder after editing a chapter's Python examples:
    python3 tools/make_notebooks.py
The notebooks go in notebooks/; each chapter's Python box links to its notebook in Google Colab.
"""
import json, re, glob, os

REPO = 'dorksquith/FoundationMechanics'
TITLE = re.compile(r'^:{3,}\{admonition\} 🐍 \*\*Optional\*\* Python example\s*$')

def python_box(text):
    lines = text.split('\n')
    for i, ln in enumerate(lines):
        if TITLE.match(ln):
            fence = re.match(r'^(:+)', ln).group(1)
            for j in range(i + 1, len(lines)):
                if lines[j].strip() == fence:
                    return lines[i + 1:j]
    return None

def cells(lines):
    out, md, code, in_code = [], [], [], False
    def flush_md():
        t = '\n'.join(md).strip()
        if t: out.append({'cell_type': 'markdown', 'metadata': {}, 'source': t.splitlines(True)})
        md.clear()
    for ln in lines:
        if in_code:
            if ln.strip() == '```':
                out.append({'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': [],
                            'source': '\n'.join(code).splitlines(True)})
                code.clear(); in_code = False
            else: code.append(ln)
            continue
        if ln.startswith('```{code-cell}'):
            flush_md(); in_code = True; continue
        if re.match(r'^:+\{admonition\} (.*)$', ln):          # e.g. the Answer dropdown
            md.append('**' + re.match(r'^:+\{admonition\} (.*)$', ln).group(1) + ':**'); continue
        if re.match(r'^:(class|icon|label):', ln) or re.fullmatch(r':{3,}', ln.strip()):
            continue
        if 'colab.research.google.com' in ln:   # the link to this notebook itself
            continue
        md.append(ln)
    flush_md()
    return out

for path in sorted(glob.glob('[0-9][0-9]_*.md')):
    text = open(path).read()
    box = python_box(text)
    if not box: continue
    title = re.search(r'^# (.+)$', text, re.M).group(1)
    name = os.path.splitext(os.path.basename(path))[0]
    intro = {'cell_type': 'markdown', 'metadata': {}, 'source': [
        f'# {title}: optional Python examples\n', '\n',
        'From the Foundation Mechanics (F3207) notes: https://dorksquith.github.io/FoundationMechanics/\n', '\n',
        'Run a cell with **Shift + Enter**. You can change any number and run it again.']}
    nb = {'cells': [intro] + cells(box),
          'metadata': {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'},
                       'language_info': {'name': 'python'}},
          'nbformat': 4, 'nbformat_minor': 5}
    json.dump(nb, open(f'notebooks/{name}.ipynb', 'w'), indent=1, ensure_ascii=False)
    print('wrote', f'notebooks/{name}.ipynb', len(nb['cells']), 'cells')
