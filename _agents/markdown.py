"""Writes every page a second time as Markdown, next to its HTML page: guides/x.html and guides/x.md.

People copy it for their AI agent (button on each page, _static/agents.js), and agents read it.
Run after the HTML build: python _agents/markdown.py HTML_DIR
"""
import pathlib
import re
import subprocess
import sys
import tempfile

SITE = 'https://docs.mailsac.com/en/latest/'
ROOT = pathlib.Path(__file__).resolve().parent.parent


def clean(text, page):
    text = re.sub(r'<a id="[^"]*"></a>\n*', '', text)
    text = text.replace('<br/>', ' ')
    text = re.sub(r'^(#+ .*?)\s*\[¶\]\([^)]*\)$', r'\1', text, flags=re.M)
    folder = pathlib.PurePosixPath(page).parent

    def absolute(match):
        target = match.group(1)
        if re.match(r'[a-z]+:|#', target):
            return match.group(0)
        path, _, _ = target.partition('#')
        parts = []
        for part in (folder / path).parts:
            if part == '..':
                parts = parts[:-1]
            elif part != '.':
                parts.append(part)
        return '](' + SITE + '/'.join(parts) + ')'

    text = re.sub(r'(!\[[^\]]*\])\((?![a-z]+:)(?:[^)\s]*/)?([^)\s/]+)\)', r'\1(' + SITE + r'_images/\2)', text)
    text = re.sub(r'\]\(([^)\s]+)\)', absolute, text)
    # tables: single spaces instead of columns padded with blanks
    text = re.sub(r'^\|.*\|$', lambda row: re.sub(r' {2,}', ' ', re.sub(r'-{4,}', '---', row.group(0))), text, flags=re.M)
    return re.sub(r'\n{3,}', '\n\n', text).strip() + '\n'


def main(html):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, '-m', 'sphinx', '-q', '-b', 'markdown', str(ROOT), tmp], check=True)
        count = 0
        for source in pathlib.Path(tmp).rglob('*.md'):
            page = source.relative_to(tmp).as_posix()
            target = pathlib.Path(html) / page
            if not target.with_suffix('.html').exists():
                continue
            target.write_text(clean(source.read_text(encoding='utf-8'), page), encoding='utf-8')
            count += 1
    print(count, 'pages as Markdown')


main(sys.argv[1])
