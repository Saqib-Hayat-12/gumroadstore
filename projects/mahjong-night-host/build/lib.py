# -*- coding: utf-8 -*-
"""Shared library: palette, book metadata, and the markdown parser."""
import re

# ---------------------------------------------------------------------------
# Brand palette: sophisticated American entertaining aesthetic
# Ivory, deep green, restrained red.
# ---------------------------------------------------------------------------
PALETTE = {
    "ivory":      "#FAF7F0",
    "ivory_card": "#F4EFE3",
    "paper":      "#FFFFFF",
    "green":      "#1F3A2E",   # deep green (primary)
    "green_dark": "#142820",
    "green_mid":  "#2E5C48",
    "red":        "#A32626",   # restrained brick red accent
    "red_soft":   "#9E4A44",
    "ink":        "#262826",   # near-black body text
    "muted":      "#6E6E66",   # captions / metadata
    "stone":      "#DFD8CE",   # borders / rules
}

# RGB tuples (0-255) for Pillow
RGB = {k: tuple(int(v.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)) for k, v in PALETTE.items()}

# ---------------------------------------------------------------------------
# Book metadata
# ---------------------------------------------------------------------------
META = {
    "title": "The Mahjong Night Host",
    "subtitle": "How to Plan, Set Up, and Host a Fun, Beautiful, Beginner-Friendly Mahjong Night",
    "author": "Mara Ellison",
    "publisher": "The Gathering Press",
    "year": "2026",
    "series_tag": "A HOST'S GUIDE TO AMERICAN MAHJONG",
    "version": "1.0",
}

# ---------------------------------------------------------------------------
# Markdown parser
# Produces a list of blocks: (type, payload)
#   types: chapter | section | subsection | para | bullet | number | check | quote | rule | table
#   table payload: (header_cells, [row_cells, ...])
# ---------------------------------------------------------------------------

def split_row(line):
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|'):
        s = s[:-1]
    return [c.strip() for c in s.split('|')]


def is_separator(line):
    s = line.strip()
    if '-' not in s:
        return False
    if '|' not in s and not s.startswith('|'):
        # allow a bare separator row like |---|---|
        pass
    return bool(re.match(r'^[\|\s:\-]+$', s)) and '-' in s


def looks_like_table_row(line):
    s = line.strip()
    return ('|' in s) and (s.startswith('|') or s.endswith('|') or ' | ' in s)


def parse_markdown(text):
    lines = text.split('\n')
    blocks = []
    i, n = 0, len(lines)
    while i < n:
        raw = lines[i]
        stripped = raw.strip()
        if stripped == '':
            i += 1
            continue
        if stripped == '---':
            blocks.append(('rule', ''))
            i += 1
            continue
        if stripped.startswith('## '):
            blocks.append(('chapter', stripped[3:].strip()))
            i += 1
            continue
        if stripped.startswith('### '):
            blocks.append(('section', stripped[4:].strip()))
            i += 1
            continue
        if stripped.startswith('#### '):
            blocks.append(('subsection', stripped[5:].strip()))
            i += 1
            continue
        if stripped.startswith('> '):
            q = []
            while i < n and lines[i].strip().startswith('>'):
                q.append(re.sub(r'^\s*>\s?', '', lines[i]).strip())
                i += 1
            blocks.append(('quote', ' '.join(q)))
            continue
        if looks_like_table_row(stripped) and i + 1 < n and is_separator(lines[i + 1]):
            header = split_row(lines[i])
            i += 2
            rows = []
            while i < n and looks_like_table_row(lines[i].strip()):
                rows.append(split_row(lines[i]))
                i += 1
            blocks.append(('table', (header, rows)))
            continue
        if stripped.startswith('- [ ] '):
            blocks.append(('check', stripped[6:].strip()))
            i += 1
            continue
        if stripped.startswith('- '):
            blocks.append(('bullet', stripped[2:].strip()))
            i += 1
            continue
        if re.match(r'^\d+\.\s', stripped):
            blocks.append(('number', re.sub(r'^\d+\.\s', '', stripped).strip()))
            i += 1
            continue
        # default paragraph
        blocks.append(('para', stripped))
        i += 1
    return blocks


def count_words(blocks):
    """Approximate word count of the manuscript body."""
    words = 0
    for typ, payload in blocks:
        if typ == 'table':
            header, rows = payload
            for cell in header + [c for r in rows for c in r]:
                words += len(cell.split())
        else:
            words += len(str(payload).split())
    return words
