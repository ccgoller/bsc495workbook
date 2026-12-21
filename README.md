# BSC Fungal Genomics Lab

This repository contains the Quarto book source for **BSC 495: The Hidden World's Code — A Hands-On Fungal Genomics Lab** by Carlos C. Goller, adapted from the Myco-Ed curriculum.

## Project overview

The book is organized as a modular, course-based undergraduate research experience (CURE) in fungal biology and genomics, covering:

- Fungal sampling and isolation
- Phenotypic assays
- DNA sequencing workflows
- Sample submission
- Introductory genomic analyses

Core project configuration is in [`_quarto.yml`](./_quarto.yml), where the book structure, chapter order, and output formats are defined.

## Accessibility & Audio Features

- **WCAG 2.2 AA design** across light and dark modes with NC State Bio-Indigo (`#4156A1`), Genomic Green (`#007a5d` / `#00684f`), and **Roboto / Roboto Mono** typography.
- **Listen toolbar** on every workbook page powered by the browser Web Speech API (Play/Pause/Resume, Stop, Previous/Next section, speed, voice selector, progress bar, and Deep Reader Mode sync).
- **Enhanced Glossary** with 52 terms, A–Z jump navigation, live search/category filter, polite status announcements, and contextual "Return to chapter" links.
- **Peer-reviewed citations** verified in [`references.bib`](./references.bib) (35 entries) and cited across chapters, glossary terms, and slide decks.

## Module slides & PDF exports

Each module (0–7) includes a branded RevealJS HTML slide deck, a slide deck PDF (`pdf/moduleN-slides.pdf`), and a workbook module PDF (`pdf/moduleN.pdf`), all styled with Bio-Indigo/Genomic Green, `BSC495logo-transparent.png`, and Roboto typography.

| Module | Topic | Slides (HTML) | Slides PDF | Module PDF |
|---|---|---|---|---|
| 0 | Getting Started & Data Management | `module0-slides.html` | `pdf/module0-slides.pdf` | `pdf/module0.pdf` |
| 1 | Fungal Sampling | `module1-slides.html` | `pdf/module1-slides.pdf` | `pdf/module1.pdf` |
| 2 | Fungal Isolation | `module2-slides.html` | `pdf/module2-slides.pdf` | `pdf/module2.pdf` |
| 3 | Phenotypic Assays | `module3-slides.html` | `pdf/module3-slides.pdf` | `pdf/module3.pdf` |
| 4 | DNA Sequencing | `module4-slides.html` | `pdf/module4-slides.pdf` | `pdf/module4.pdf` |
| 5 | Tissue Preparation | `module5-slides.html` | `pdf/module5-slides.pdf` | `pdf/module5.pdf` |
| 6 | Sample Submission | `module6-slides.html` | `pdf/module6-slides.pdf` | `pdf/module6.pdf` |
| 7 | Genomic Analyses | `module7-slides.html` | `pdf/module7-slides.pdf` | `pdf/module7.pdf` |

## Repository structure

- `index.qmd` — preface and module resource matrix
- `intro.qmd` — introduction
- `module0.qmd` to `module7.qmd` — course modules
- `module0-slides.qmd` to `module7-slides.qmd` — RevealJS slide decks
- `pdf/` — exported slide and module PDFs
- `scripts/export_pdfs.py` — Playwright Chromium PDF exporter
- `summary.qmd` — summary chapter
- `about.qmd` — author page
- `references.qmd` / `references.bib` — references (cite with `[@key]`)
- `glossary.qmd` — searchable glossary of 52 key terms
- `custom-head.html` / `custom-scripts.html` / `slides-a11y.html` — fonts, ARIA enhancements, Listen toolbar, glossary filter
- `ncstate-light.scss` / `ncstate-dark.scss` / `module-slides.css` — branded accessible themes
- `_quarto.yml` — Quarto book configuration
- `.github/workflows/` — GitHub Actions workflows for rendering and deployment

## Prerequisites

- [Quarto](https://quarto.org/docs/get-started/)
- Python 3 + `playwright` + Chromium (for regenerating branded PDF exports)
- Local `Roboto` fonts (recommended for offline PDF generation: `fonts-roboto`)

## Build locally

From the repository root:

```bash
# 1. Render all 8 module slide decks
for n in 0 1 2 3 4 5 6 7; do quarto render "module${n}-slides.qmd"; done

# 2. Render the HTML workbook into _book/
quarto render --to html

# 3. Export all 16 branded PDFs (slides + module workbooks) into pdf/ and _book/pdf/
python3 scripts/export_pdfs.py
```

Preview while editing:

```bash
quarto preview
```

## Publish / deployment

Deployment is managed by a single workflow at `.github/workflows/publish.yml`.
It renders the Quarto book and module slide decks, copies branded assets and exported PDFs into `_book/`, verifies all links and artifacts, and publishes `_book/` to GitHub Pages on pushes to `main` (and via manual dispatch).

## Source curriculum

- Myco-Ed curriculum: https://myco-ed.github.io/myco-ed/
- Workbook source cited in the book intro: https://dx.doi.org/10.17504/protocols.io.rm7vzqd5xvx1/v1
