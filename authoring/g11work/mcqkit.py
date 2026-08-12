# -*- coding: utf-8 -*-
"""Helper for writing chapter MCQs: correct answer first, options shuffled deterministically."""
import random

class Bank:
    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.items = []
        self._group = None

    def group(self, name):
        self._group = name

    def m(self, q, correct, *wrong):
        opts = [correct] + list(wrong)
        assert len(opts) == 4, q
        idx = list(range(4)); self.rng.shuffle(idx)
        item = {"q": q, "opts": [opts[i] for i in idx], "ans": idx.index(0)}
        if self._group:
            item["group"] = self._group; self._group = None
        self.items.append(item)
