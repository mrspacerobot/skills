---
name: ereader-research-book
description: Research a topic and build an offline e-reader book (e-ink EPUB, colour EPUB, PDF) that explains the main sources with worked examples, diagrams and tested code.
---

# E-reader research book

Turn a research topic into a book the user reads on an e-ink reader (a Boox), often offline (on a plane). The book explains the important sources in plain words, adds worked examples, diagrams and runnable code, and works with no network.

Deliverables, in this order: `<Title>-eink.epub` (the main one), `<Title>.epub` (colour), `<Title>.pdf` (A4, for a browser), `<slug>-code.zip` (if there is code).

## 0. Settle the scope

Ask at most one question, only if the answer changes what you build:

- **Depth:** a short prep guide (5 to 10 chapters, about 40 pages on a 7-inch screen) or a full book (15 to 20 chapters, 150 to 350 pages).
- **Reader:** their background and main language for code examples.

Default: full book, e-ink EPUB first, examples in Python. Keep examples generic. Never describe the user's employer, clients or internal projects in detail; use an invented running example instead.

## 1. Research

- Find primary sources: papers, official engineering posts, docs and specs, plus one or two strong practitioner articles. Search for anything about the current state of the field; don't rely on memory.
- Open (fetch) every page you take a fact, number or date from. Note title, author, date and URL.
- **Copyright:** never copy articles. Explain each source in your own words. At most one quote per source, under 15 words. Don't mirror an article's structure.

## 2. Outline

- Parts, then chapters. One invented running example across the book so patterns can be compared.
- Each chapter: the point in its first sentence; the source explained; a worked example; failure cases; "In practice" bullets; "Read next".
- Front matter: "About this guide" (unnumbered). Back matter: Source notes, examples appendix, glossary, full code listings.

## 3. Writing

Plain words, sentences under 25 words, paragraphs of at most 3 sentences, numbers with units, no filler or recaps. Tables for items compared on several attributes; numbered lists for straight steps; diagrams for flows, architectures and state machines.

## 4. Code examples

- Runnable and tested: stdlib where possible; run every example (`python3 -I file.py`) on the oldest Python you support (3.11) and paste the real output into the chapter.
- Deterministic: a seeded stand-in model so examples run without API keys; optionally a `--live` flag with a real API adapter.
- **E-ink width:** reformat Python with `black --line-length 60`; split long strings and SQL into short concatenated pieces; put comments on their own lines. Avoid f-strings with backslashes inside braces (breaks 3.11).

## 5. Diagrams

- Generate SVG from a script with one consistent palette; render PNG at 2x (`rsvg-convert` or a headless browser).
- Make greyscale copies for the e-ink edition: `convert in.png -colorspace Gray -level 0%,100%,0.75 out.png`.
- Never rely on colour alone: use solid vs dashed lines, different markers and direct labels, so charts still read in grey.
- Look at every rendered diagram (a contact sheet with `montage`) and fix overlapping labels before building.

## 6. Offline first

- **No link may need a network.** Rewrite every external link to an in-book anchor `[label](#src-id)` that jumps to a *Source notes* chapter. Each note summarises, in your own words, what the source says and what the book uses from it, then prints the URL as plain text for later.
- No remote images, fonts or scripts.
- Add a short note on saving originals for personal reading (arXiv PDFs are free; send-to-device for web pages).

## 7. Build

Tools: `pandoc`, `weasyprint`, `imagemagick`, `pip install --break-system-packages epubcheck black`.

EPUB (colour), from `metadata.yaml` (title, subtitle, date, lang; no rights line) and chapter files:

```bash
pandoc metadata.yaml chapters/*.md -o book.epub --toc --toc-depth=2 \
  --number-sections --split-level=1 --css book.css \
  --epub-cover-image=images/cover.png --highlight-style=tango \
  --epub-title-page=true
```

- Front and back matter headings get `{.unnumbered}`; part headings `# Part I — Name {.unnumbered .part}`.
- Don't type numbers into headings (`## 1. Foo`) when `--number-sections` is on: the TOC shows them twice.
- Use plain bullets, not `- [ ]` task lists: checkboxes render on their own line in many readers.

E-ink edition: same command with greyscale images, the gray cover, Python re-wrapped to 60 columns, `--highlight-style=monochrome`, and `assets/eink.css` after `book.css`.

PDF for a browser: `pandoc ... -s -o book.html --toc --number-sections` with the cover as `--include-before-body`, then `weasyprint book.html book.pdf -s assets/print.css`. The last rules in `print.css` matter: pandoc's hanging-indent CSS shifts every code line about 5em right in WeasyPrint.

## 8. Check before delivering

- `java -jar <epubcheck.jar> book.epub`: 0 errors and 0 warnings for both EPUBs (it also catches broken `#src-` anchors).
- Render the e-ink chapters at 7-inch size with WeasyPrint (`@page { size: 107mm 142mm; margin: 5mm } html { font-size: 11pt }`) and look at the code-heavy and table-heavy pages.
- Run every example again from the zip; check facts and dates against the opened sources.
- Count pages at 7-inch and 10.3-inch (157 x 210 mm, 12pt) sizes to tell the user.

## 9. Deliver

Send the e-ink EPUB first, then the colour EPUB, PDF and code zip. In two or three sentences: what the book covers, page counts on 7-inch and 10.3-inch screens, and that it reads fully offline. Offer one follow-up (a chapter on a gap, or a short prep guide on one part).

## When a Claude Doc is the source

A doc's markdown export drops diagram widgets and leaves a text placeholder (`*Diagram: ...*` followed by the diagram's label words). Take a screenshot of each widget, delete the placeholder block, and insert the image in its place before building. `--shift-heading-level-by=-1` turns the doc's title heading into the book title.
