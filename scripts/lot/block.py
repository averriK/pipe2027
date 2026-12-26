"""The block of one course in a Syllabus or Bibliography section, in the form of route.rules.md.

A fact is its class, the period it speaks of and its text with the citation. The block
is the name of the course in bold and then its facts without labels: a single fact is a
paragraph, and the facts of a listed class go as one list under one word. The period is
printed, on a line of its own, only when the course has facts of more than one.
"""
from itertools import groupby

LISTS = {"Objectives": "Objectives", "Examinations": "Examinations", "Grading": "Grading", "Topic": "Topics",
         "Required": "Required", "Mandatory": "Mandatory", "Recommended": "Recommended", "Optional": "Optional", "Listed": "Listed",
         "Resources": "Resources"}


def composeCourse(head, Facts):
    """Returns the lines of the block of the course `head` from its (class, period, text) facts."""
    Periods = list(dict.fromkeys(period for _, period, _ in Facts))
    OUT = [f"**{head}**"]
    for period in Periods:
        # A fact that holds for every period carries none.
        if period and len([x for x in Periods if x]) > 1:
            OUT += ["", period]
        Group = [(label, text) for label, x, text in Facts if x == period]
        for label, Items in groupby(Group, key=lambda x: x[0]):
            Texts = [text for _, text in Items]
            if label in LISTS:
                OUT += ["", LISTS[label], ""] + [f"- {x}" for x in Texts]
            else:
                OUT += [s for x in Texts for s in ("", x)]
    return OUT
