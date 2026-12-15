"""Collect per-page Uncertain readings + verification stats into Transcription_CPB/issues_by_page.md.
Usage: python -I compile_issues.py <Transcription_CPB dir>"""
import sys, re, glob, os

d = sys.argv[1]
summary, logic, sections = [], [], []
for f in sorted(glob.glob(os.path.join(d, 'CPB-*.md'))):
    name = os.path.basename(f)[:-3]
    t = open(f, encoding='utf-8').read()
    conf = re.search(r'- Confidence:\s*(.+)', t)
    verified = 'Verified by:' in t
    unc = re.search(r'## Uncertain readings\s*\n(.*?)(?=\n## |\Z)', t, re.S)
    rows = [l for l in (unc.group(1) if unc else '').splitlines()
            if l.startswith('|') and not re.match(r'\|\s*#\s*\|', l) and not re.match(r'\|[-\s|]+\|$', l)]
    ver = re.search(r'## Verification notes\s*\n(.*?)(?=\n## |\Z)', t, re.S)
    changes = [l for l in (ver.group(1) if ver else '').splitlines() if l.lstrip().startswith('- ')
               and not re.match(r'\s*- (Remaining doubts|No changes)', l)]
    summary.append(f'| [{name}]({name}.md) | {conf.group(1).strip() if conf else "?"} | {len(changes)} | {len(rows)} | {"yes" if verified else "**no**"} |')
    for r in rows:
        cells = [c.strip() for c in r.strip('|').split('|')]
        if cells and cells[-1].lower().startswith('logic'):
            logic.append(f'| {name} | ' + ' | '.join(cells[1:4]) + ' |')
    sections.append(f'### [{name}]({name}.md)\n\n' + ('| # | Where | As transcribed | Alternatives / reason | Type |\n|---|---|---|---|---|\n' + '\n'.join(rows) if rows else 'None.') + '\n')

out = ['# Issues by page (generated)', '',
       'Generated from each page file\'s **Uncertain readings** and **Verification notes**. Edit the page files, not this one; regenerate with `python compile_issues.py .` from this folder.', '',
       '| Page | Confidence (after check) | Checker notes | Open doubts | Verified |', '|---|---|---|---|---|', *summary, '',
       '## Possible logical / factual slips in the notes', '',
       'Transcribed as written; flagged for the author to confirm.', '',
       '| Page | Where | As written | Note |', '|---|---|---|---|', *logic, '',
       '## All open doubts, by page', '', *sections]
open(os.path.join(d, 'issues_by_page.md'), 'w', encoding='utf-8').write('\n'.join(out))
assert len(summary) == 63, len(summary)
print(len(summary), 'pages,', len(logic), 'logic flags,', sum(s.count('\n|') for s in sections), 'rows')
