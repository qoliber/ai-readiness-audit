#!/usr/bin/env python3
"""Builds GitHub wiki pages from a docs/ folder.

    build-wiki.py <docs-dir> <output-dir> <repository-blob-url>

docs/README.md becomes Home, other pages become flat wiki pages named after their file
(installation.md -> Installation, modules/README.md -> Modules), links between pages become wiki
links, links that leave docs/ point at the repository, images are copied to images/, and a sidebar
and a footer are added.
"""
import os
import re
import shutil
import sys

ORDER = ['Home', 'Overview', 'Installation', 'Configuration', 'Usage', 'Troubleshooting', 'Developer', 'Modules']
TITLES = {'Developer': 'Developer guide'}


def page_name(relative: str) -> str:
    relative = relative.replace(os.sep, '/')
    if relative == 'README.md':
        return 'Home'
    directory, file = os.path.split(relative)
    stem = file[:-3]
    if stem == 'README':
        return directory.split('/')[-1].capitalize()
    return stem if directory else stem.capitalize()


def main(docs: str, output: str, blob: str) -> None:
    os.makedirs(output, exist_ok=True)
    pages = {}
    for directory, _, files in os.walk(docs):
        for file in files:
            path = os.path.join(directory, file)
            relative = os.path.relpath(path, docs)
            if file.endswith('.md'):
                pages[relative.replace(os.sep, '/')] = page_name(relative)
            elif '/images/' in '/' + relative.replace(os.sep, '/'):
                os.makedirs(os.path.join(output, 'images'), exist_ok=True)
                shutil.copy2(path, os.path.join(output, 'images', file))

    def rewrite(text: str, source: str) -> str:
        base = os.path.dirname(source)

        def link(match: re.Match) -> str:
            label, target = match.group(1), match.group(2)
            if re.match(r'^[a-z]+:', target) or target.startswith('#'):
                return match.group(0)
            path, _, anchor = target.partition('#')
            resolved = os.path.normpath(os.path.join(base, path)).replace(os.sep, '/')
            if path.endswith(('.png', '.jpg', '.gif', '.svg')):
                return f'{label}(images/{os.path.basename(path)})'
            if resolved in pages:
                return f'{label}({pages[resolved]}' + (f'#{anchor}' if anchor else '') + ')'
            return f'{label}({blob}' + os.path.normpath(os.path.join('docs', base, path)).replace(os.sep, '/') + (f'#{anchor}' if anchor else '') + ')'

        return re.sub(r'(!?\[[^\]]*\])\(([^)\s]+)\)', link, text)

    for relative, name in pages.items():
        with open(os.path.join(docs, relative), encoding='utf-8') as handle:
            text = rewrite(handle.read(), relative)
        with open(os.path.join(output, name + '.md'), 'w', encoding='utf-8') as handle:
            handle.write(text)

    names = sorted(set(pages.values()), key=lambda n: (ORDER.index(n) if n in ORDER else len(ORDER), n))
    sidebar = ['**[Home](Home)**', '']
    for name in names:
        if name == 'Home':
            continue
        title = TITLES.get(name, name.replace('-', ' ') if name[0].isupper() else name)
        indent = '' if name in ORDER else '  '
        sidebar.append(f'{indent}- [{title}]({name})')
    with open(os.path.join(output, '_Sidebar.md'), 'w', encoding='utf-8') as handle:
        handle.write('\n'.join(sidebar) + '\n')
    with open(os.path.join(output, '_Footer.md'), 'w', encoding='utf-8') as handle:
        handle.write(f'Built from [`docs/`]({blob}docs) of the repository. Edit the pages there; changes made here are replaced.\n')


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
