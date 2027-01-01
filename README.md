<p align="center">
  <img src="BSC495logo-transparent.png" alt="BSC 495: The Hidden World's Code course logo" width="180">
</p>

<h1 align="center">BSC 495: The Hidden World's Code</h1>

<p align="center">
  <strong>A Hands-On Fungal Genomics Lab</strong><br>
  A Quarto workbook for a course-based undergraduate research experience (CURE) at NC State University.
</p>

<p align="center">
  <a href="https://ccgoller.github.io/bsc495workbook/">Read the workbook</a> ·
  <a href="https://github.com/ccgoller/bsc495workbook/issues">Report an issue</a> ·
  <a href="https://myco-ed.github.io/myco-ed/">Myco-Ed curriculum</a>
</p>

---

## Overview

This repository contains the source for the BSC 495 workbook by Carlos C. Goller, adapted from the [Myco-Ed](https://myco-ed.github.io/myco-ed/) curriculum. Students collect, isolate, characterize, and sequence fungi, then analyze the resulting genomic data.

Topics covered:

- Fungal sampling and isolation
- Phenotypic assays
- Tissue preparation and DNA sequencing workflows
- Sample submission
- Introductory genomic analyses

## Modules

Each module has a workbook chapter, a RevealJS slide deck, and PDF exports.

| Module | Topic | Slides | Slides PDF | Module PDF |
|:--:|---|---|---|---|
| 0 | Getting Started & Data Management | `module0-slides.html` | `pdf/module0-slides.pdf` | `pdf/module0.pdf` |
| 1 | Fungal Sampling | `module1-slides.html` | `pdf/module1-slides.pdf` | `pdf/module1.pdf` |
| 2 | Fungal Isolation | `module2-slides.html` | `pdf/module2-slides.pdf` | `pdf/module2.pdf` |
| 3 | Phenotypic Assays | `module3-slides.html` | `pdf/module3-slides.pdf` | `pdf/module3.pdf` |
| 4 | DNA Sequencing | `module4-slides.html` | `pdf/module4-slides.pdf` | `pdf/module4.pdf` |
| 5 | Tissue Preparation | `module5-slides.html` | `pdf/module5-slides.pdf` | `pdf/module5.pdf` |
| 6 | Sample Submission | `module6-slides.html` | `pdf/module6-slides.pdf` | `pdf/module6.pdf` |
| 7 | Genomic Analyses | `module7-slides.html` | `pdf/module7-slides.pdf` | `pdf/module7.pdf` |

## Accessibility

- WCAG 2.2 AA-oriented design in light and dark modes, using Roboto / Roboto Mono.
- "Listen" toolbar on workbook pages (Web Speech API): play/pause, stop, section navigation, speed, and voice selection.
- Searchable glossary of key terms with A–Z navigation and polite status announcements.
- Alt text on images and descriptive link text throughout.
- Exported PDFs are tagged (headings, lists, table headers, image alt text, document language) and carry heading bookmarks.
- Peer-reviewed citations managed in [`references.bib`](./references.bib).

## Repository structure

```text
.
├── index.qmd, intro.qmd        Preface and introduction
├── module0–7.qmd               Workbook modules
├── module0–7-slides.qmd        RevealJS slide decks
├── summary.qmd, about.qmd      Summary and author pages
├── glossary.qmd                Glossary
├── references.qmd / .bib       References (cite with [@key])
├── _quarto.yml                 Book configuration
├── ncstate-*.scss, *.css       Branded themes
├── custom-*.html, slides-a11y.html   Fonts, ARIA, Listen toolbar, glossary filter
├── images/, media/             Figures and intro video
├── pdf/                        Exported slide and module PDFs
├── scripts/export_pdfs.py      Playwright PDF exporter
└── .github/workflows/          Build and deployment
```

## Getting started

**Prerequisites:** [Quarto](https://quarto.org/docs/get-started/), Python 3 with `playwright` and Chromium (for PDF export), and optionally `fonts-roboto` for offline PDF generation.

```bash
# 1. Render the module slide decks
for n in 0 1 2 3 4 5 6 7; do quarto render "module${n}-slides.qmd"; done

# 2. Render the HTML workbook into _book/
quarto render --to html

# 3. Export the 16 PDFs into pdf/ and _book/pdf/
python3 scripts/export_pdfs.py
```

The exporter stops with an error if Chromium cannot load Roboto / Roboto Mono (no network and no local copy), so PDFs are never silently produced in a fallback font. Pass `--allow-font-fallback` to export anyway.

Live preview while editing:

```bash
quarto preview
```

## Deployment

`.github/workflows/publish.yml` renders the book and slide decks, copies assets and PDFs into `_book/`, verifies artifacts, and publishes to GitHub Pages on pushes to `main` (or manual dispatch).

## Source curriculum

- Myco-Ed curriculum: <https://myco-ed.github.io/myco-ed/>
- Myco-Ed protocols: <https://dx.doi.org/10.17504/protocols.io.rm7vzqd5xvx1/v1>

## License

Content is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
