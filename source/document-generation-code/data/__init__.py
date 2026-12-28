# -*- coding: utf-8 -*-
"""Combined dataset for The Wedding Photographer's Difficult Conversations Kit."""
from .guide_data import PRODUCT_META, DISCLAIMER_TEXT, QUICK_START_SECTIONS
from .templates_part1 import CATEGORIES_PART1
from .templates_part2 import CATEGORIES_PART2
from .templates_part3 import CATEGORIES_PART3

ALL_CATEGORIES = CATEGORIES_PART1 + CATEGORIES_PART2 + CATEGORIES_PART3

def get_all_templates():
    items = []
    for cat in ALL_CATEGORIES:
        for t in cat["templates"]:
            items.append((cat, t))
    return items

__all__ = [
    "PRODUCT_META",
    "DISCLAIMER_TEXT",
    "QUICK_START_SECTIONS",
    "ALL_CATEGORIES",
    "get_all_templates",
]
