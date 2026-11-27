"""Check notebook syntax, local documentation links, and preserved import history."""
import ast
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors = []
notebooks = list(ROOT.rglob('*.ipynb'))
for path in notebooks:
    if '.venv' in path.parts or '.ipynb_checkpoints' in path.parts:
        continue
    nb = json.loads(path.read_text())
    if nb.get('nbformat') != 4:
        errors.append(f'{path.relative_to(ROOT)}: expected notebook format 4')
    for index, cell in enumerate(nb['cells']):
        if cell['cell_type'] != 'code':
            continue
        source = ''.join(cell.get('source', []))
        if source.lstrip().startswith(('%%html', '%%bash', '%%sh')):
            continue
        # IPython single-line magics and shell commands are valid notebook syntax.
        lines = [re.sub(r'^(\s*)[!%].*$', r'\1pass', line) for line in source.splitlines()]
        try:
            ast.parse('\n'.join(lines))
        except SyntaxError as error:
            errors.append(f'{path.relative_to(ROOT)} cell {index}: {error}')
for path in ROOT.rglob('*.md'):
    if '.venv' in path.parts or '.git' in path.parts:
        continue
    for target in re.findall(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)', path.read_text()):
        if target.startswith(('https://', 'http://', 'mailto:', '#', 'data:')):
            continue
        target = unquote(target.split('#')[0])
        if target and not (path.parent / target).exists():
            errors.append(f'{path.relative_to(ROOT)}: missing link {target}')
for entry in json.loads((ROOT / 'sources.json').read_text()):
    if not (ROOT / entry['module']).is_dir():
        errors.append(f'Missing module: {entry["module"]}')
    result = subprocess.run(['git', 'merge-base', '--is-ancestor', entry['imported_commit'], 'HEAD'], cwd=ROOT)
    if result.returncode:
        errors.append(f'Original history missing: {entry["repository"]}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'Checked notebook syntax, local Markdown links, and all imported Git histories ({len(notebooks)} notebooks).')
