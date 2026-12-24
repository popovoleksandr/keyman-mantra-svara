#!/usr/bin/env python3
"""Build the Mantra Svara Devanagari and Mantra Svara Bengali fonts.

The Hindi and Bengali keyboards type the svara marks of the transliteration
after Devanagari and Bengali letters: U+0302, U+030C and U+030D, and U+0331
for the kampa. No font of these scripts has those marks, and a program draws a
letter and its marks with one font, so the marks must be in the font of the
letters.

These fonts are Noto Serif Devanagari and Noto Serif Bengali with the four
marks added. The marks are drawn as in Gentium Plus, so they look as they do
in the transliteration. They stand over and under the letter where Noto puts
the Vedic udātta (U+0951) and anudātta (U+0952), the marks above at one height
for the whole line, clear of the vowel signs.

Usage: make-indic-font.py <folder with NotoSerif*.ttf> <folder with GentiumPlus-*.ttf> <output folder>

Needs fontTools. Noto is a trademark of Google and the SIL Open Font License
keeps the name Gentium for the original, which is why the results have a name
of their own.
"""

import copy
import sys
from pathlib import Path

from fontTools.otlLib.builder import (
    buildAnchor,
    buildCoverage,
    buildLookup,
    buildMark2Record,
    buildMarkArray,
    buildSingleSubstSubtable,
)
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables as ot

VERSION = "1.000"
MAKER = "Oleksandr Popov (Ananta Rāma dāsa)"
URL = "https://github.com/popovoleksandr/keyman-mantra-svara"
CHANGES = "Svara marks from Gentium Plus copyright (c) 2003-2023 SIL International. Changes for Mantra Svara copyright (c) 2026 Oleksandr Popov"
# The scripts, the names of their fonts and the start of their Unicode blocks.
# The blocks are laid out alike: candrabindu, anusvāra and visarga are the
# characters 1 to 3, the vowels start at 5 and the vowel signs at 0x3E.
SCRIPTS = {
    "Devanagari": ("Mantra Svara Devanagari", 0x900),
    "Bengali": ("Mantra Svara Bengali", 0x980),
}
CANDRABINDU, ANUSVARA, VISARGA = 1, 2, 3
VOWELS = [CANDRABINDU, *range(0x05, 0x15), *range(0x3E, 0x4D)]
STYLES = ["Regular", "Bold"]

# The marks the keyboards type, and the Vedic sign whose place each one takes.
UDATTA, ANUDATTA = 0x951, 0x952
ABOVE = [0x302, 0x30C, 0x30D]
BELOW = [0x331]
# The second mark of two (dīrgha-udātta, atinīca) stands this far above the
# first, in parts of the height of a mark.
STACK = 0.35
# The marks above stand this far above the tallest vowel, in parts of the em.
CLEAR = 0.03


def height_of(font, sign):
    """How far above its drawing the font puts a Vedic sign on most letters."""
    heights = {}
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for st in lookup.SubTable:
            st = getattr(st, "ExtSubTable", st)
            if isinstance(st, ot.MarkBasePos) and sign in st.MarkCoverage.glyphs:
                mark = st.MarkArray.MarkRecord[st.MarkCoverage.glyphs.index(sign)]
                for record in st.BaseArray.BaseRecord:
                    anchor = record.BaseAnchor[mark.Class]
                    if anchor is not None:
                        dy = anchor.YCoordinate - mark.MarkAnchor.YCoordinate
                        heights[dy] = heights.get(dy, 0) + 1
    return max(heights, key=heights.get)


def add_glyphs(font, source, block):
    """Copy the marks from Gentium Plus, in the size they have there next to
    letters of the same point size, to the place of the Vedic signs.

    Noto Devanagari puts the thin udātta beside a vowel sign that stands above
    the letter. A circumflex is too wide for that, so the marks above go higher,
    over the tallest vowel, and stand at that height on every letter."""
    glyf, hmtx, cmap = font["glyf"], font["hmtx"], font.getBestCmap()
    em = font["head"].unitsPerEm
    scale = em / source["head"].unitsPerEm
    tallest = max(glyf[cmap[block + c]].yMax for c in VOWELS if block + c in cmap)
    foot = glyf[cmap[UDATTA]].yMin + height_of(font, cmap[UDATTA])
    lift = max(0, round(tallest + CLEAR * em - foot))
    drawn, names = source.getGlyphSet(), source.getBestCmap()
    new = {}
    for codes, sign, above in ((ABOVE, UDATTA, True), (BELOW, ANUDATTA, False)):
        ref = glyf[cmap[sign]]
        for code in codes:
            name = f"uni{code:04X}"
            assert name not in font.getGlyphOrder(), name
            box = source["glyf"][names[code]]
            dx = (ref.xMin + ref.xMax) / 2 - scale * (box.xMin + box.xMax) / 2
            dy = ref.yMin - scale * box.yMin + lift if above else ref.yMax - scale * box.yMax
            outline = DecomposingRecordingPen(drawn)
            drawn[names[code]].draw(outline)
            pen = TTGlyphPen(None)
            outline.replay(TransformPen(pen, (scale, 0, 0, scale, dx, dy)))
            glyph = pen.glyph()
            glyph.recalcBounds(glyf)
            glyf[name] = glyph
            hmtx[name] = (0, glyph.xMin)
            if "vmtx" in font:  # a font with vertical metrics has them for every glyph
                font["vmtx"][name] = font["vmtx"][cmap[sign]]
            new[name] = cmap[sign]
            for table in font["cmap"].tables:
                if table.isUnicode():
                    table.cmap[code] = name
    return new


def as_the_vedic_signs(font, new):
    """Wherever the font places udātta or anudātta on a letter, it now places
    the new marks the same way: they have the same middle as the Vedic sign.

    Where the font moves udātta aside for another mark above the letter, the new
    marks are left out: they stand above that mark, in their place over the letter."""
    gdef = font["GDEF"].table
    glyf, count = font["glyf"], 0
    above = {name for name in new if glyf[name].yMin > 0}
    for name in new:
        gdef.GlyphClassDef.classDefs[name] = 3  # a mark
    if getattr(gdef, "MarkGlyphSetsDef", None):
        for coverage in gdef.MarkGlyphSetsDef.Coverage:
            coverage.glyphs += [n for n, sign in new.items() if sign in coverage.glyphs and n not in above]
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for st in lookup.SubTable:
            st = getattr(st, "ExtSubTable", st)
            if isinstance(st, (ot.MarkBasePos, ot.MarkLigPos)):
                pairs = [(st.MarkCoverage, st.MarkArray)]
            elif isinstance(st, ot.MarkMarkPos):
                pairs = [(st.Mark1Coverage, st.Mark1Array)]
                # Something stands on the Vedic sign: it stands as far above the new mark.
                for name, sign in new.items():
                    if sign in st.Mark2Coverage.glyphs:
                        record = copy.deepcopy(st.Mark2Array.Mark2Record[st.Mark2Coverage.glyphs.index(sign)])
                        for anchor in record.Mark2Anchor:
                            if anchor is not None:
                                anchor.YCoordinate += glyf[name].yMax - glyf[sign].yMax
                        st.Mark2Coverage.glyphs.append(name)
                        st.Mark2Array.Mark2Record.append(record)
                        st.Mark2Array.Mark2Count = len(st.Mark2Array.Mark2Record)
            else:
                continue
            for coverage, array in pairs:
                for name, sign in new.items():
                    if sign in coverage.glyphs and not (isinstance(st, ot.MarkMarkPos) and name in above):
                        # The new glyphs are the last of the font, so the list stays in order.
                        coverage.glyphs.append(name)
                        array.MarkRecord.append(copy.deepcopy(array.MarkRecord[coverage.glyphs.index(sign)]))
                        array.MarkCount = len(array.MarkRecord)
                        count += 1
    assert count, "the font places no Vedic signs"


def stack(font, new):
    """Two marks above one letter: the second stands on the first."""
    glyf, gpos = font["glyf"], font["GPOS"].table
    order = font.getReverseGlyphMap(rebuild=True)
    marks = sorted((name for name in new if glyf[name].yMin > 0), key=order.__getitem__)
    foot, top = {}, {}
    for name in marks:
        glyph = glyf[name]
        middle = round((glyph.xMin + glyph.xMax) / 2)
        foot[name] = buildAnchor(middle, glyph.yMin)
        top[name] = buildAnchor(middle, round(glyph.yMax + STACK * (glyph.yMax - glyph.yMin)))
    st = ot.MarkMarkPos()
    st.Format = 1
    st.ClassCount = 1
    st.Mark1Coverage = buildCoverage(marks, order)
    st.Mark1Array = buildMarkArray({name: (0, foot[name]) for name in marks}, order)
    st.Mark2Coverage = buildCoverage(marks, order)
    st.Mark2Array = ot.Mark2Array()
    st.Mark2Array.Mark2Record = [buildMark2Record([top[name]]) for name in marks]
    st.Mark2Array.Mark2Count = len(marks)
    lookups = gpos.LookupList.Lookup
    lookups.append(buildLookup([st]))
    gpos.LookupList.LookupCount = len(lookups)
    # It is the last lookup, so it has the last word about the second mark.
    used = 0
    for record in gpos.FeatureList.FeatureRecord:
        if record.FeatureTag in ("abvm", "mark", "mkmk"):
            record.Feature.LookupListIndex.append(len(lookups) - 1)
            record.Feature.LookupCount = len(record.Feature.LookupListIndex)
            used += 1
    assert used, "no feature for marks above"


def over_the_letter(font, new, block):
    """The keyboards type the svara after visarga and anusvāra, as the scripts
    ask. Noto then leaves a svara above a visarga, which takes a place of its
    own in the line (so does the Bengali anusvāra). Here the svara goes to the
    letter, as in the transliteration: before a svara the font takes a twin of
    the visarga that is a mark, and looks past it for the letter."""
    glyf, hmtx, cmap = font["glyf"], font["hmtx"], font.getBestCmap()
    twins = {}
    for code in (block + ANUSVARA, block + VISARGA):
        name = cmap[code]
        if font["GDEF"].table.GlyphClassDef.classDefs.get(name) == 3:
            continue  # a mark already, as the Devanagari anusvāra is
        twin = name + ".svara"
        glyf[twin] = copy.deepcopy(glyf[name])
        hmtx[twin] = hmtx[name]
        if "vmtx" in font:
            font["vmtx"][twin] = font["vmtx"][name]
        font["GDEF"].table.GlyphClassDef.classDefs[twin] = 3
        twins[name] = twin
    order = font.getReverseGlyphMap(rebuild=True)
    gsub = font["GSUB"].table
    lookups = gsub.LookupList.Lookup
    lookups.append(buildLookup([buildSingleSubstSubtable(twins)]))
    use = ot.SubstLookupRecord()
    use.SequenceIndex, use.LookupListIndex = 0, len(lookups) - 1
    st = ot.ChainContextSubst()
    st.Format = 3
    st.BacktrackGlyphCount, st.BacktrackCoverage = 0, []
    st.InputGlyphCount, st.InputCoverage = 1, [buildCoverage(sorted(twins, key=order.__getitem__), order)]
    st.LookAheadGlyphCount, st.LookAheadCoverage = 1, [buildCoverage(sorted(new, key=order.__getitem__), order)]
    st.SubstCount, st.SubstLookupRecord = 1, [use]
    lookups.append(buildLookup([st]))
    gsub.LookupList.LookupCount = len(lookups)
    # The svara is not part of the syllable of the visarga. Of the features of
    # these fonts, rclt is the one that programs apply across syllables.
    used = 0
    for record in gsub.FeatureList.FeatureRecord:
        if record.FeatureTag == "rclt":
            record.Feature.LookupListIndex.append(len(lookups) - 1)
            record.Feature.LookupCount = len(record.Feature.LookupListIndex)
            used += 1
    assert used, "no rclt feature"


def rename(font, family, style, source_name):
    """Give the font its own name and say in it where it comes from."""
    names = font["name"]
    new = {
        1: family if style == "Regular" else f"{family} {style}",
        2: "Regular",
        3: f"{MAKER}: {family} {style} {VERSION}",
        4: f"{family} {style}",
        5: f"Version {VERSION}",
        6: family.replace(" ", "") + "-" + style,
        8: MAKER,
        10: f"{source_name} with the svara marks of the transliteration (U+0302, U+030C, U+030D, U+0331), "
            "drawn as in Gentium Plus, for the Mantra Svara keyboards.",
        11: URL,
        16: family,
        17: style,
    }
    if style == "Bold":
        new[1], new[2] = family, "Bold"
    if style in ("Regular", "Bold"):
        new[4] = family if style == "Regular" else f"{family} {style}"
    for record in list(names.names):
        where = (record.nameID, record.platformID, record.platEncID, record.langID)
        if record.nameID in new:
            names.setName(new[record.nameID], *where)
        elif record.nameID == 0:
            names.setName(f"{record.toUnicode()}. {CHANGES}", *where)
        elif record.nameID in (7, 9, 12):  # the trademark and the designers of the original
            names.names.remove(record)
    for name_id in (16, 17):  # Regular and Bold need no separate family name
        names.names = [r for r in names.names if r.nameID != name_id]
    font["head"].fontRevision = float(VERSION)
    font["OS/2"].achVendID = "NONE"


def build(noto, gentium, target, family, style, block):
    # The date of the original is kept, so the same input gives the same files.
    font = TTFont(noto, recalcTimestamp=False)
    source_name = f"{font['name'].getDebugName(1)} {font['name'].getDebugName(5).split(';')[0].replace('Version ', '')}"
    new = add_glyphs(font, TTFont(gentium), block)
    as_the_vedic_signs(font, new)
    stack(font, new)
    over_the_letter(font, new, block)
    rename(font, family, style, source_name)
    for tag in ("DSIG", "hdmx", "LTSH", "VDMX"):  # they describe the glyphs of the original only
        if tag in font:
            del font[tag]
    font.save(target)
    return source_name


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    noto, gentium, target = (Path(a) for a in sys.argv[1:])
    target.mkdir(parents=True, exist_ok=True)
    for script, (family, block) in SCRIPTS.items():
        for style in STYLES:
            out = target / f"{family.replace(' ', '')}-{style}.ttf"
            source = build(noto / f"NotoSerif{script}-{style}.ttf", gentium / f"GentiumPlus-{style}.ttf", out, family, style, block)
            print(f"{out.name}: {source} with {len(ABOVE) + len(BELOW)} svara marks")


if __name__ == "__main__":
    main()
