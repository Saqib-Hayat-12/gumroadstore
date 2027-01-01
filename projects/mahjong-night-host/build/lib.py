# -*- coding: utf-8 -*-
"""Shared library: palette, book metadata, and the markdown parser.

The author and self-publishing imprint have been approved by the owner.
"""
import re

PALETTE = {
    "ivory":      "#FAF7F0",
    "ivory_card": "#F4EFE3",
    "paper":      "#FFFFFF",
    "green":      "#1F3A2E",
    "green_dark": "#142820",
    "green_mid":  "#2E5C48",
    "red":        "#A32626",
    "red_soft":   "#9E4A44",
    "ink":        "#262826",
    "muted":      "#6E6E66",
    "stone":      "#DFD8CE",
}

RGB = {k: tuple(int(v.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)) for k, v in PALETTE.items()}

META = {
    "title": "The Mahjong Night Host",
    "subtitle": "How to Plan, Set Up, and Host a Fun, Beautiful, Beginner-Friendly Mahjong Night",
    "author": "Saqib Hayat",
    "publisher": "Independently published",
    "year": "2026",
    "series_tag": "A HOST'S GUIDE TO AMERICAN MAHJONG",
    "version": "1.0",
}

def split_row(line):
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|'):
        s = s[:-1]
    return [c.strip() for c in s.split('|')]

def is_separator(line):
    s = line.strip()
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
            items = []
            while i < n and re.match(r'^\d+\.\s', lines[i].strip()):
                items.append(re.sub(r'^\d+\.\s', '', lines[i].strip()).strip())
                i += 1
            blocks.append(('number_list', items))
            continue
        blocks.append(('para', stripped))
        i += 1
    return blocks

def count_words(blocks):
    words = 0
    for typ, payload in blocks:
        if typ == 'table':
            header, rows = payload
            for cell in header + [c for r in rows for c in r]:
                words += len(cell.split())
        elif typ == 'number_list':
            words += sum(len(item.split()) for item in payload)
        else:
            words += len(str(payload).split())
    return words

# ---------------------------------------------------------------------------
# Inline markup: **bold** + *italic*
# Splits on bold first; then bold-safe italics on the remaining text.
# ---------------------------------------------------------------------------
def inline_parts(text):
    out = []
    for part in re.split(r'(\*\*.+?\*\*)', text):
        if len(part) > 4 and part.startswith('**') and part.endswith('**'):
            out.append(('bold', part[2:-2]))
        else:
            for bit in re.split(r'(\*[^*]+?\*)', part):
                if len(bit) > 2 and bit.startswith('*') and bit.endswith('*'):
                    out.append(('italic', bit[1:-1]))
                elif bit:
                    out.append(('text', bit))
    return out
