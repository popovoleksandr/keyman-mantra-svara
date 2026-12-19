#!/usr/bin/env python3
"""Build the Mantra Svara fonts from Gentium Plus.

Mantra Svara is Gentium Plus with one addition: a raised digit that follows a
letter (o⁴, ā²⁰) is drawn above that letter, the way the note numbers of Sāma
Veda gāna are printed. The text itself stays o⁴, so it can be copied and
searched, and any other font shows it as o⁴.

Usage: make-font.py <folder with GentiumPlus-*.ttf> <output folder>

Needs fontTools. The SIL Open Font License asks a changed font to carry
another name than Gentium, which is why the result is called Mantra Svara.
"""

import math
import sys
import unicodedata
from pathlib import Path

from fontTools.otlLib.builder import (
    buildAnchor,
    buildCoverage,
    buildLookup,
    buildMark2Record,
    buildMarkArray,
    buildMarkBasePosSubtable,
    buildSingleSubstSubtable,
)
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables as ot

FAMILY = "Mantra Svara"
VERSION = "0.100"
MAKER = "Oleksandr Popov (Ananta Rāma dāsa)"
URL = "https://github.com/popovoleksandr/keyman-mantra-svara"
DESCRIPTION = (
    "Gentium Plus 6.200 by SIL International with one addition: a raised digit "
    "after a letter (o⁴) is drawn above that letter, for the note numbers of "
    "Sāma Veda gāna."
)
CHANGES = "Changes for Mantra Svara copyright (c) 2026 Oleksandr Popov"
STYLES = {"Regular": "Regular", "Italic": "Italic", "Bold": "Bold", "BoldItalic": "Bold Italic"}

# ⁰¹²³⁴⁵⁶⁷⁸⁹, the characters the keyboards type for a note number.
RAISED = [0x2070, 0xB9, 0xB2, 0xB3, 0x2074, 0x2075, 0x2076, 0x2077, 0x2078, 0x2079]

# The numbers are smaller than the font's raised digits, as in the mantra book.
SCALE = 0.62
# A number stands this far above the place where the font would put a mark.
# Over small letters the place is the same for o, i and ā (see level), so that
# the numbers of a line stand at one height; taller letters push it up.
GAP = 70
# Small letters with a mark above, and such marks typed after a letter.
SMALL = "āīūēōёї"
SMALL_MARKS = [0x304, 0x307, 0x308, 0x303]
# A number of up to this many digits is centred over its letter.
GROUP = 4
# The x of the letter's middle in a mark glyph, as in Gentium's own marks: where
# marks are not positioned at all, the number still lands over the letter before.
AX = -515


def above(font):
    """Gentium's own data for marks above: the mark-to-base and the
    mark-to-mark lookups that place U+0302."""
    mark = font.getBestCmap()[0x302]
    base = stack = None
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for st in lookup.SubTable:
            if isinstance(st, ot.MarkBasePos) and mark in st.MarkCoverage.glyphs:
                base = (lookup, st)
            if isinstance(st, ot.MarkMarkPos) and mark in st.Mark1Coverage.glyphs:
                stack = (lookup, st)
    assert base and stack, "no lookups for marks above"
    return base, stack


def level(font):
    """The height up to which a letter counts as small: the highest place for a
    second mark on a small letter that already has one."""
    (_, to_base), (_, to_mark) = above(font)
    cmap = font.getBestCmap()
    heights = []
    for char in SMALL:
        name = cmap.get(ord(char))
        if name in to_base.BaseCoverage.glyphs:
            record = to_base.BaseArray.BaseRecord[to_base.BaseCoverage.glyphs.index(name)]
            heights.append(record.BaseAnchor[0].YCoordinate)
    for code in SMALL_MARKS:
        name = cmap.get(code)
        if name in to_mark.Mark2Coverage.glyphs:
            record = to_mark.Mark2Array.Mark2Record[to_mark.Mark2Coverage.glyphs.index(name)]
            heights.append(record.Mark2Anchor[0].YCoordinate)
    return max(heights)


def letters(font, covered):
    """The glyphs a note number may stand above: every letter that Gentium can
    put a mark on, with its alternate forms."""
    is_letter = {
        name
        for code, name in font.getBestCmap().items()
        if unicodedata.category(chr(code)).startswith("L")
    }
    return [g for g in covered if g in is_letter or g.split(".")[0] in is_letter]


def add_digits(font, slant, tall):
    """Add the digit glyphs: for each digit one for the first place of a number
    of 1, 2, 3 or 4 digits, and one for every later place."""
    glyf, hmtx, glyphs = font["glyf"], font["hmtx"], font.getGlyphSet()
    sources = [font.getBestCmap()[code] for code in RAISED]
    boxes = [glyf[name] for name in sources]
    middle = sum((g.xMin + g.xMax) / 2 for g in boxes) / len(boxes)
    half_up = sum((g.yMin + g.yMax) / 2 for g in boxes) / len(boxes)
    foot = max(g.yMin for g in boxes)  # round digits dip a little below it
    width = round(hmtx[sources[0]][0] * SCALE)
    dy = tall + GAP - SCALE * foot
    # An italic digit leans, so its middle is to the right of its foot.
    lean = SCALE * (half_up - foot) * slant

    first = [[] for _ in range(GROUP)]  # first[n - 1]: first digit of n digits
    later = []
    left = {}
    for source in sources:
        for kind in [*range(1, GROUP + 1), "next"]:
            name = f"{source}.above{kind}"
            left[name] = AX - (1 if kind == "next" else kind) * width / 2
            pen = TTGlyphPen(None)
            move = left[name] + width / 2 + lean - SCALE * middle
            glyphs[source].draw(TransformPen(pen, (SCALE, 0, 0, SCALE, move, dy)))
            glyph = pen.glyph()
            glyph.recalcBounds(glyf)
            glyf[name] = glyph
            hmtx[name] = (0, glyph.xMin)
            (later if kind == "next" else first[kind - 1]).append(name)
    return sources, first, later, left, width


def add_substitutions(font, bases, sources, first, later):
    """A raised digit after a letter becomes a digit above it."""
    gsub = font["GSUB"].table
    lookups = gsub.LookupList.Lookup
    order = font.getReverseGlyphMap(rebuild=True)

    def add(lookup):
        lookups.append(lookup)
        return len(lookups) - 1

    def single(mapping):
        return add(buildLookup([buildSingleSubstSubtable(mapping)]))

    def chain(before, glyphs, after, target):
        st = ot.ChainContextSubst()
        st.Format = 3
        st.BacktrackCoverage = [buildCoverage(c, order) for c in before]
        st.BacktrackGlyphCount = len(before)
        st.InputCoverage = [buildCoverage(glyphs, order)]
        st.InputGlyphCount = 1
        st.LookAheadCoverage = [buildCoverage(c, order) for c in after]
        st.LookAheadGlyphCount = len(after)
        record = ot.SubstLookupRecord()
        record.SequenceIndex = 0
        record.LookupListIndex = target
        st.SubstLookupRecord = [record]
        st.SubstCount = 1
        return st

    raise_it = single(dict(zip(sources, first[0])))
    make_later = single(dict(zip(first[0], later)))
    make_first = [single(dict(zip(first[0], first[n]))) for n in range(1, GROUP)]

    # Marks are skipped, so the digit may follow a letter with marks, and once
    # the first digit is a mark the next one sees the same letter before it.
    after_letter = add(buildLookup([chain([bases], sources, [], raise_it)], flags=0x0008))
    # Every digit after the first follows the digit before it.
    after_digit = add(buildLookup([chain([first[0] + later], first[0], [], make_later)]))
    # The first digit is moved left by half of the digits that follow it.
    centred = add(
        buildLookup(
            [chain([], first[0], [later] * n, make_first[n - 1]) for n in range(GROUP - 1, 0, -1)]
        )
    )

    features = [r.Feature for r in gsub.FeatureList.FeatureRecord if r.FeatureTag == "ccmp"]
    assert features, "no ccmp feature"
    for feature in features:
        feature.LookupListIndex += [after_letter, after_digit, centred]
        feature.LookupCount = len(feature.LookupListIndex)


def lifted(x, y, slant, tall, top=None):
    """Where a number goes above a place for marks: at one height above small
    letters, a little above the place on tall ones, and clear of the ink."""
    new = max(y, tall) + GAP
    if top is not None:
        new = max(new, top + GAP)
    return buildAnchor(round(x + (new - y) * slant), new)


def add_positions(font, slant, tall, bases, first, later, left, width):
    """Place the first digit above its letter or above the marks on it, and
    every later digit to the right of the digit before."""
    (base_lookup, to_base), (stack_lookup, to_mark) = above(font)
    gpos, gdef, glyf = font["GPOS"].table, font["GDEF"].table, font["glyf"]
    lookups = gpos.LookupList.Lookup
    order = font.getReverseGlyphMap(rebuild=True)
    firsts = [name for group in first for name in group]
    by_id = order.__getitem__
    foot = tall + GAP  # where the digits stand in their own glyphs

    for name in firsts + later:
        gdef.GlyphClassDef.classDefs[name] = 3  # a mark

    def add(lookup):
        lookups.append(lookup)
        return len(lookups) - 1

    def anchor(st_anchor):
        return st_anchor.XCoordinate, st_anchor.YCoordinate

    # 1. Above the letter.
    covered = to_base.BaseCoverage.glyphs
    mark_class = to_base.MarkArray.MarkRecord[
        to_base.MarkCoverage.glyphs.index(font.getBestCmap()[0x302])
    ].Class
    places = {}
    for name in bases:
        x, y = anchor(to_base.BaseArray.BaseRecord[covered.index(name)].BaseAnchor[mark_class])
        glyph = glyf[name]
        top = glyph.yMax if glyph.numberOfContours else None
        places[name] = {0: lifted(x, y, slant, tall, top)}
    marks = {name: (0, buildAnchor(AX, foot)) for name in firsts}
    on_letter = add(
        buildLookup([buildMarkBasePosSubtable(marks, places, order)], flags=base_lookup.LookupFlag)
    )

    # 2. Above the marks that are above the letter. Marks below are skipped,
    #    which needs a set of marks: Gentium's marks above and the digits.
    marks_above = ot.Coverage()
    marks_above.glyphs = sorted(
        set(gdef.MarkGlyphSetsDef.Coverage[stack_lookup.MarkFilteringSet].glyphs) | set(firsts),
        key=by_id,
    )
    gdef.MarkGlyphSetsDef.Coverage.append(marks_above)
    gdef.MarkGlyphSetsDef.MarkSetCount = len(gdef.MarkGlyphSetsDef.Coverage)

    def mark_to_mark(upper, lower):
        st = ot.MarkMarkPos()
        st.Format = 1
        st.ClassCount = 1
        st.Mark1Coverage = buildCoverage(upper, order)
        st.Mark1Array = buildMarkArray({name: (0, a) for name, a in upper.items()}, order)
        st.Mark2Coverage = buildCoverage(lower, order)
        st.Mark2Array = ot.Mark2Array()
        st.Mark2Array.Mark2Record = [
            buildMark2Record([lower[name]]) for name in sorted(lower, key=by_id)
        ]
        st.Mark2Array.Mark2Count = len(lower)
        return st

    tops = {}
    for name, record in zip(to_mark.Mark2Coverage.glyphs, to_mark.Mark2Array.Mark2Record):
        tops[name] = lifted(*anchor(record.Mark2Anchor[0]), slant, tall)
    on_mark = add(
        buildLookup(
            [mark_to_mark({name: buildAnchor(AX, foot) for name in firsts}, tops)],
            flags=0x0010,
            markFilterSet=len(gdef.MarkGlyphSetsDef.Coverage) - 1,
        )
    )

    # 3. To the right of the digit before.
    starts = {name: buildAnchor(round(left[name]), foot) for name in later}
    ends = {name: buildAnchor(round(left[name] + width), foot) for name in firsts + later}
    in_row = add(buildLookup([mark_to_mark(starts, ends)]))

    for record in gpos.FeatureList.FeatureRecord:
        new = {"mark": [on_letter], "mkmk": [on_mark, in_row]}.get(record.FeatureTag)
        if new:
            record.Feature.LookupListIndex += new
            record.Feature.LookupCount = len(record.Feature.LookupListIndex)


def rename(font, style):
    """Give the font its own name, as the licence of Gentium Plus asks, and say
    in it where it comes from."""
    names = font["name"]
    full = FAMILY if style == "Regular" else f"{FAMILY} {style}"
    new = {
        1: FAMILY,
        3: f"{MAKER}: {FAMILY} {style} {VERSION}",
        4: full,
        5: f"Version {VERSION}",
        6: FAMILY.replace(" ", "") + "-" + style.replace(" ", ""),
        8: MAKER,
        10: DESCRIPTION,
        11: URL,
    }
    for record in list(names.names):
        where = (record.nameID, record.platformID, record.platEncID, record.langID)
        if record.nameID in new:
            names.setName(new[record.nameID], *where)
        elif record.nameID == 0:
            names.setName(f"{record.toUnicode()}. {CHANGES}", *where)
        elif record.nameID == 7:  # the Gentium trademark is not this font's
            names.names.remove(record)
    font["head"].fontRevision = float(VERSION)
    font["OS/2"].achVendID = "NONE"


def build(source, target, style):
    # The date of the original is kept, so the same input gives the same files.
    font = TTFont(source, recalcTimestamp=False)
    slant = math.tan(math.radians(-font["post"].italicAngle))
    (_, to_base), _ = above(font)
    bases = letters(font, to_base.BaseCoverage.glyphs)
    tall = level(font)
    sources, first, later, left, width = add_digits(font, slant, tall)
    add_substitutions(font, bases, sources, first, later)
    add_positions(font, slant, tall, bases, first, later, left, width)
    rename(font, style)
    # SIL's TypeTuner table describes the glyphs of the original font only.
    if "Silt" in font:
        del font["Silt"]
    font.save(target)
    return len(bases)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    target.mkdir(parents=True, exist_ok=True)
    for file_style, style in STYLES.items():
        out = target / f"{FAMILY.replace(' ', '')}-{file_style}.ttf"
        count = build(source / f"GentiumPlus-{file_style}.ttf", out, style)
        print(f"{out.name}: numbers go above {count} letter glyphs")


if __name__ == "__main__":
    main()
