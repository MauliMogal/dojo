"""What GitHub and a reader would stumble over: tables that don't show, dead links, broken files.

build.py runs this at the end. On its own: python3 scripts/check_repo.py
"""
import csv
import io
import json
import re
import urllib.parse
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {'.git', '__pycache__', 'node_modules', 'out'}
BAR = re.compile(r'^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?\s*$')


def slug(title):
    """The address GitHub gives to a heading."""
    t = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', re.sub(r'<[^>]+>|[`*]', '', title)).strip().lower()
    return ''.join(c for c in t if c.isalnum() or c in ' -_').replace(' ', '-')


def without_code(text):
    return re.sub(r'^\s*```.*?^\s*```', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S | re.M)


def headings(path):
    seen, out = Counter(), set()
    text = path.read_text(encoding='utf-8')
    for h in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', without_code(text), re.M):
        s = slug(h)
        out.add(f'{s}-{seen[s]}' if seen[s] else s)
        seen[s] += 1
    return out | set(re.findall(r'(?:id|name)="([^"]+)"', text))


def check(root=ROOT):
    bad = []
    files = [p for p in root.rglob('*') if p.is_file() and not SKIP & set(p.relative_to(root).parts)]
    for p in files:
        name, ext = p.relative_to(root).as_posix(), p.suffix.lower()
        if ext == '.csv':  # GitHub shows a CSV as a table only when every row has the same number of cells
            rows = list(csv.reader(io.StringIO(p.read_text(encoding='utf-8'), newline=''), strict=True))
            if len({len(r) for r in rows}) > 1:
                bad.append(f'{name}: rows with different numbers of cells {sorted({len(r) for r in rows})}. Write it with caselib.write_csv')
            if p.stat().st_size > 512 * 1024:
                bad.append(f'{name}: over 512 KB. GitHub shows no table then. Make it an Excel file, or split it')
        elif ext == '.json':
            json.loads(p.read_text(encoding='utf-8'))
        elif ext == '.md':
            text = without_code(p.read_text(encoding='utf-8'))
            if len(re.findall(r'^\s*```', p.read_text(encoding='utf-8'), re.M)) % 2:
                bad.append(f'{name}: a code block is not closed')
            lines = text.split('\n')
            for i, l in enumerate(lines[1:], 1):
                if BAR.match(l) and '|' in lines[i - 1] and i > 1 and lines[i - 2].strip():
                    bad.append(f'{name}: line {i}: a table needs an empty line above it')
            if name.startswith('app/'):
                continue  # copies: their links are for the place they come from
            for m in re.finditer(r'!?\[[^\]]*\]\(\s*<?([^)>\s]+)>?[^)]*\)|(?:src|href)="([^"]+)"', re.sub(r'`[^`\n]*`', '', text)):
                url = m.group(1) or m.group(2)
                if re.match(r'(https?:|mailto:)', url):
                    continue
                path, _, anchor = url.partition('#')
                target = (p.parent / urllib.parse.unquote(path)).resolve() if path else p
                if not target.exists():
                    bad.append(f'{name}: dead link {url}')
                elif anchor and target.suffix == '.md' and anchor.lower() not in headings(target):
                    bad.append(f'{name}: no heading for {url}')
    return bad


if __name__ == '__main__':
    problems = check()
    print('\n'.join(problems) or 'nothing found')
    raise SystemExit(1 if problems else 0)
