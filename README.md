# RU APA7 LaTeX Thesis Template

> A LaTeX template for a B.Sc./M.Sc. thesis, final project report or Ph.D. dissertation at Reykjavik University, in English or Icelandic, built on the CTAN **apa7** document class (APA 7th edition), LuaLaTeX and Biber. Its layout is APA 7 inside the structure of RU's official LaTeX template, as the Department of Engineering's APA theses on Skemman set it out. It carries the fixes and conventions worked out while writing a real RU MSc thesis with it, so the next student does not have to rediscover them.

> **Overleaf:** [open the template on Overleaf (view-only)](https://www.overleaf.com/project/6ae7825b51a7ed93c6de0f17/share#b99a11a863d8fc92251d2133a9a910e44e4aa193971f5453), then use **Make a copy** to start your own thesis.

> **Disclaimer.** This template was made by Fannar Örn Maximus Hermannsson in 2026, while writing an MSc thesis in Project Management at RU, and is shared as-is for other students. It is **not official Reykjavik University material** and is not endorsed by the university or any department. Always check the current [rules on submission of final theses](https://www.ru.is/en/about-ru/rules/rules-on-submission-of-final-theses-at-ru) and your department's own instructions before submitting. Found a problem? [Open an issue](https://github.com/fannarmaximus/RU-APA7-LaTeX-Thesis-Template/issues).

## Layout: APA 7, RU's LaTeX template and the APA theses on Skemman

The layout mixes three sources:

1. **APA 7**, as RU library sets it out for final theses in its [APA template](https://bokasafn.ru.is/c.php?g=987114&p=11213264) ("APA sniðmát fyrir lokaritgerðir", a Word document) and its [APA guide](https://bokasafn.ru.is/apa/heim). APA 7 decides the citations and references and how the text, notes and tables are set.
2. **RU's official LaTeX template** ([Overleaf](https://www.overleaf.com/latex/templates/reykjavik-university-project-report-and-thesis-template/fcwvcgnstrjs); Joseph T. Foley and Marcel Kyas), the Department of Engineering's template, which cites in IEEE style. It decides the structure of the thesis: the front-matter order, the page numbering, single spacing, numbered headings and chapters on new pages.
3. **The Department of Engineering's APA theses on [Skemman](https://skemman.is)**, which put APA citations inside the official template's layout. On 8 November 2026 the template's author surveyed 37 recent engineering master's theses on Skemman, from November 2025 to October 2026; four of them cite in APA. Those four, with the theses set on the official template, settle what the two templates leave open: the heading style, the page header, the captions, the contents page's leaders and the abstract's heading.

**This layout has not been confirmed by the Department of Engineering.** Check your department's thesis rules before you submit. Every choice taken from the official template or the theses on Skemman has a switch in `preamble/config.tex` that gives APA 7's own instead, and the `apa-titlepage` test configuration builds that plain APA layout.

### Where each layout choice comes from

| Layout | This template | Source | APA 7's own instead |
|---|---|---|---|
| Citations and reference list | APA 7, through biblatex-apa | APA 7 | |
| Paragraphs | 0.5 in first-line indent, justified | APA 7 (both RU templates indent too) | |
| Notes | *Note.* (Icelandic *Skýring.*) after the figure or table, flush left | APA 7; the Icelandic label from RU library | |
| Tables | horizontal rules only; numbers aligned on the decimal point; no leading zero for values that cannot exceed 1; statistics in italics | APA 7 | |
| Contents page | lists the front pages as well as the chapters | RU library's APA template | |
| Front pages | title page, inside cover, signature and library-permission pages in the wording of RU library's 2025 front pages | RU library | |
| Front-matter order | title, inside cover, signature, library permission, dedication, contents, lists, abbreviations, glossary, symbols, abstracts, preface, acknowledgments, declarations | official LaTeX template | |
| Page numbers | roman in the front matter, arabic from Chapter 1 | official LaTeX template | |
| Line spacing | single | official LaTeX template | `\renewcommand{\RUspacing}{double}` |
| Heading numbers | 1, 1.1, 1.1.1 | official LaTeX template | `\RUnumberedheadingsfalse` |
| Chapters | each on a new page, a right-hand page in print, with blank backs where needed | official LaTeX template | `\RUchapterbreaksfalse`; `\RUblankversofalse` drops the blank backs for a PDF-only copy |
| Headings | "Chapter 1" (Icelandic "Kafli") over the chapter's title, 24 pt bold, flush left, also for the contents, lists, references and appendices; sections 17 pt and 14 pt bold, flush left | APA theses on Skemman | `\renewcommand{\RUheadings}{apa}` |
| Page header | the chapter's number and title on the left, the page number on the right | APA theses on Skemman | `\renewcommand{\RUpageheader}{shorttitle}` (APA's professional paper) or `{number}` (APA's student paper) |
| Captions | "Figure 2.1: Title", numbered within the chapter; a figure's caption below it, a table's above it | APA theses on Skemman (51 of 68 table captions measured in theses on the official template also sit above) | `\renewcommand{\RUcaptions}{apa}` |
| Contents leaders, abstract heading | dotted leaders on the contents page's chapter lines; "Abstract" flush left under the centred title block | APA theses on Skemman | `\renewcommand{\RUheadings}{apa}` |
| Lists of figures and tables | each on its own page | RU library's APA template and the theses on Skemman | `\RUlistpage*` in `main.tex` sets two on one page |
| Font | TeX Gyre Termes 12 pt, a Times New Roman equivalent, with matching math | this template; APA 7 accepts Times New Roman 12 pt | another font in `preamble/packages.tex` |
| Floats | a figure or table stays in its chapter, on the page of its first mention or the next | this template, as the department's LaTeX theses place them | `\RUfloatbarriersfalse` |
| First paragraph after a heading | indented, as every paragraph | APA 7 | |
| Heading height | every chapter-level heading 40 pt down its page: chapters, references, appendices, front-matter pages, the contents page and the lists | APA theses on Skemman ("a little way down the page"), made even | `\renewcommand{\RUheadings}{apa}` |
| Hyphenation | no word that begins with a capital is split; in English no break leaves fewer than three letters (be-cause, ex-amine) | this template, for readability | |
| Table text | small; footnote size only for a table that would not otherwise fit one page | this template, for readability | |
| Lists | a set the text names as a set numbered; labels such as RQ1 bold in the margin, no bullet; paragraph-length items as bold run-in paragraphs | this template, for readability | |

### RU's two templates and this one, side by side

| | RU library's APA template | RU's official LaTeX template | This template |
|---|---|---|---|
| Format | Word (.docx) | LaTeX: memoir class, LuaLaTeX | LaTeX: apa7 class, LuaLaTeX |
| References | APA 7 | IEEE (APA optional) | APA 7 (biblatex-apa) |
| Front-matter order | title, inside cover, abstract, preface, contents, figures, tables | title, inside cover, contents, figures, tables, symbols, abstract, acknowledgments | the official order, with optional pages where they fit: signature, library permission, dedication, contents, figures, tables, abbreviations, glossary, symbols, both abstracts, preface, acknowledgments, declarations |
| Contents page | lists the front pages | starts at the first chapter | lists the front pages, as APA, with dotted leaders on the chapter and front-page lines, as the APA theses on Skemman |
| Lists of figures and tables | figures first, each on its own page | figures first | figures first, each on its own page |
| Abstract page | heading and text | title, author and date above the abstract | title, author and date centred above the abstract, the heading "Abstract" flush left, as the APA theses on Skemman |
| Page numbers | arabic from the abstract | roman in the front matter, arabic from Chapter 1 | roman in the front matter, arabic from Chapter 1 |
| Page header | page number | no running head | the chapter's number and title and the page number, as the APA theses on Skemman; `\RUpageheader{shorttitle}` for APA's running head, `{number}` for the page number only |
| Line spacing | double | single | single; `\RUspacing{double}` for APA's double spacing |
| Paragraphs | 0.5 in first-line indent | first-line indent | 0.5 in first-line indent, as APA 7 |
| Headings | APA levels, unnumbered (numbering allowed) | numbered chapters ("Chapter 2"), with parts | as the APA theses on Skemman: "Chapter 1" over the chapter's title, 24 pt bold, flush left, also for the contents, lists, references and appendices; sections 17 pt and 14 pt bold, numbered 1.1 and 1.1.1; `\RUheadings{apa}` for APA's centred levels, `\RUnumberedheadingsfalse` for unnumbered |
| Chapters | run on | each starts on a new right-hand page | each starts on a new page, a right-hand page in print; `\RUchapterbreaksfalse` to run on |
| Figure and table captions | number and title above, note below | caption below (tables mostly above) | "Figure 2.1: Title", numbered within the chapter: a figure's caption below it, a table's above it, the note after the figure or table; `\RUcaptions{apa}` for APA's number and title above both |
| Font | Arial 11 pt (six fonts allowed) | STIX Two | TeX Gyre Termes 12 pt (a Times New Roman equivalent), with matching math |
| Printing | not covered | empty pages so each part starts on the right | copyright page on the back of the title page; every other front-matter part, each abstract and Chapter 1 on a right-hand page, with empty backs where needed (`\RUblankversotrue`, the default) |

## Builds

A GitHub Actions workflow builds the template and every test configuration on each push to `main`. It fails on any LaTeX error, overfull box, figure or table too tall for its page, or missing glyph, and only when everything passes does it replace the single release with the new PDF: [latest-main](https://github.com/fannarmaximus/RU-APA7-LaTeX-Thesis-Template/releases/tag/latest-main). Compiled PDFs are not stored in the repository.

## Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| TeX Distribution | TeX Live 2023+ / MacTeX 2023+ | Full install (needs `apa7`, `biblatex-apa`, `acronym`, `hyphen-icelandic`) |
| Compiler | **LuaLaTeX** | Required for `fontspec` font loading. Not pdfLaTeX. |
| Bibliography | **Biber** | Required by `biblatex-apa` |
| Build Tool | **Latexmk** + `make` (recommended) | Automates multi-pass compilation and the quality gates |
| Python 3 | any | Only for the quality gates in `scripts/` and the tests in `tests/` |

```bash
lualatex --version && biber --version && latexmk --version
kpsewhich apa7.cls acronym.sty
```

## Build

```bash
make            # build main.pdf, fail on any overfull box, missing glyph or unresolved reference, then print the layout report
make pdf        # build only
make check      # re-run the gates against the last log, then the layout report
make test       # unit tests + build every configuration in tests/variants/
make presubmit  # list \todo items and placeholder text left in the thesis
make clean      # remove auxiliary files
make distclean  # remove everything generated, including main.pdf and .build/
```

`make` puts intermediates in `.build/` and leaves `main.pdf` at the root. Plain `latexmk` (or `latexmk -pvc` for watch mode) also works and reads `latexmkrc`.

### Overleaf

Open the [template on Overleaf (view-only)](https://www.overleaf.com/project/6ae7825b51a7ed93c6de0f17/share#b99a11a863d8fc92251d2133a9a910e44e4aa193971f5453) and choose **Make a copy** in the project menu to get your own editable project, or upload a zip of this repository as a new project. Set **Menu → Compiler → LuaLaTeX**: the template loads OpenType fonts and needs LuaLaTeX. If the compiler is left on Overleaf's default, pdfLaTeX, the template's `latexmkrc` still runs LuaLaTeX; a build with Overleaf's own compile command on TeX Live 2026, Overleaf's current version, gave the same clean PDF either way. Overleaf drops dot-files, so the empty `figures/` folder does not appear until you add a figure. Overleaf reads `latexmkrc`; the `Makefile` and `scripts/` are for local builds and CI only. Check the Overleaf log for `Overfull` lines by hand, since the gates do not run there. Overleaf reads `latexmkrc` (no leading dot) from the project root; it is the same file the local build uses. Overleaf compiles on Linux, where file names are case-sensitive: `make test` checks that every `\input`, `\includegraphics` and similar reference matches its file's case exactly. A full build takes about 14 seconds on a laptop, which is over the free plan's [10-second compile limit](https://docs.overleaf.com/getting-started/free-and-premium-plans/plan-limits). Reykjavik University [provides Overleaf premium features to all students, faculty and staff](https://www.overleaf.com/edu/reykjavik): add and verify your `@ru.is` address in your Overleaf account, and the compile limit becomes 240 seconds.

## Configuration

Two files to edit for every thesis, and two for your own additions:

| File | What goes there |
|---|---|
| `preamble/config.tex` | The **shape** of the document: language, document type, paper, apa7 mode, which optional pages appear, cover PDF |
| `preamble/metadata.tex` | The **names**: title, author, dates (graduation month and year; the year alone for the copyright line), degree, program, department, supervisors/examiner/committee, ORCID, ISBN/ISSN; overrides of the template's labels |
| `preamble/packages.tex` | Your packages, fonts and `.bib` files; numbered headings |
| `preamble/macros.tex` | Your own commands |

The template itself is the document class `ruthesis.cls`, which loads apa7 and adds everything this README describes. You do not need to edit it.

Switches in `preamble/config.tex`:

| Switch | Values | Effect |
|---|---|---|
| `\RUlanguage` | `english` (default), `icelandic` | Main language of headings, lists, labels, bibliography strings and PDF language; the other language's abstract comes second |
| `\RUdocumentType` | `thesis` (default), `dissertation`, `report` | Wording on the title and signature pages; `dissertation` prints a thesis committee instead of supervisors + examiner and the ISBN/ISSN lines |
| `\RUpaper` | `a4paper` (default), `b5paper` | Paper size (B5 for printed dissertations) |
| `\RUapamode` | `man` (default), `doc` | apa7's manuscript mode or its document mode; the page header is set by `\RUpageheader` |
| `\RUspacing` | `single` (default), `double` | Line spacing of the text: single as RU's official LaTeX template, or double as APA's manuscript format and RU library's APA Word template |
| `\RUnumberedheadings…` | true/false | Headings numbered 1, 1.1, 1.1.1 as in RU's official template (default), or unnumbered APA headings |
| `\RUchapterbreaks…` | true/false | Each chapter, the references and each appendix start on a new page, a right-hand page in print (default), or chapters run on as in an APA paper |
| `\RUfloatbarriers…` | true/false | Each figure or table stays in its chapter (default: a barrier before each chapter, none before a section, which left pages half empty), or floats move freely |
| `\RUsecondabstract…` | true/false | Abstract in the other language (RU rules ask for both) |
| `\RUsignaturepages…` | true/false | Signature and library-permission pages for a bound copy |
| `\RUblankverso…` | true/false | Double-sided print (default): every front-matter part, each abstract and Chapter 1 start on a right-hand page, with a blank back where needed; false for a PDF-only submission |
| `\RUdedication…`, `\RUacknowledgments…`, `\RUpreface…`, `\RUcoi…`, `\RUaidisclosure…`, `\RUglossary…`, `\RUsymbols…` | true/false | Each optional front-matter page |
| `\RUcclicense…` | true/false | Creative Commons BY-NC-ND statement on the copyright page, as in the official RU template |
| `\RUpageheader` | `chapter` (default), `shorttitle`, `number` | The page header: the chapter's number and title on the left and the page number on the right, from Chapter 1 on, as the APA theses on Skemman (a chapter's first page, the references and each appendix's first page show the number only; the front matter shows the number only); APA's running head, the short title in capitals on every page; or the page number only. Replaces the older true/false `\RUrunninghead` |
| `\RUcaptions` | `department` (default), `apa` | "Figure 2.1: Title", bold label, numbered within the chapter, as the APA theses on Skemman: a figure's caption below the figure and a table's above the table, any note after the figure or table; or APA's bold number and italic title above both, numbered through the thesis. For `department`, write `\caption` after a figure's image and before a table's tabular; for `apa`, before both. `make unit` checks it |
| `\RUheadings` | `department` (default), `apa` | Headings as the APA theses on Skemman: a chapter opens with "Chapter 1" (Icelandic "Kafli") over its title, 24 pt bold, flush left, a little way down its page, and the contents, lists, references and appendices ("Appendix A" over its title) take that style; sections 17 pt and 14 pt bold, flush left; dotted leaders on the contents page's chapter lines; the abstract's heading flush left. Or APA 7's heading levels, level 1 centred |
| `\RUapatitlepage…` | true/false | Plain APA manuscript title page instead of the RU title page |
| `\RUtodolist…` | true/false | A list of every open `\todo{}` after the front matter (drafts) |
| `\RUlogo` | `tikz` (default), `file`, `none` | The RU logo on the title page: the TikZ drawing the official RU template ships, the cropped official artwork from RU Help as `figures/ru-logo.pdf`, or none |
| `\RUcoverPDF` | path or empty | RU's printed cover PDF as page 1 of the electronic copy |

Every optional page is on by default, so a new thesis shows them all; each of your own pages carries a blue note (`\RUoptionalpage{...}` in its file) saying it is optional and which switch leaves it out; delete that line on the pages you keep, and `make presubmit` lists any left in. Every switch is exercised by a configuration under `tests/variants/`, and `make test` (and CI) builds each of them: `icelandic`, `phd-dissertation`, `report-bsc`, `apa-titlepage`, `minimal`, `doc-mode-todos` and `logo-cover` (logo from a file, a cover PDF, no acknowledgments; placeholder PDFs stand in for the real artwork). A variant file holds only overrides, inserted into the current `config.tex`. `invalid-value` checks that a mistyped switch value stops the build with a clear message instead of falling back silently.

### Icelandic

Set `\RUlanguage` to `icelandic`. babel then localizes Contents, the lists, References and Appendix (Efnisyfirlit, Myndaskrá, Töfluskrá, Heimildir, Viðauki); `ruthesis.cls` holds the template's own headings and labels in both languages; `icelandic-apa.lbx` supplies the APA-specific bibliography strings biblatex-apa lacks for Icelandic and prints dates in Icelandic order.

The first two pages follow [RU library's official 2025 front pages](https://bokasafn.ru.is/verkfraedi/lokaverkefni) word for word, in both languages: the degree line ("MSc ritgerð í gervigreind og máltækni"), the labels Leiðbeinandi: / Prófdómari:, the sentence "Þessi 30 ECTS eininga lokaritgerð við tölvunarfræðideild í Háskólanum í Reykjavík uppfyllir hluta af kröfum til MSc-gráðu í …", and "Allur réttur áskilinn". In `metadata.tex` give the department as it follows *við* and the programme as it follows *í*.

Where the other Icelandic labels come from. Each is attested in an Icelandic thesis, template or guideline, or built only from official RU terms:

| Label | Source |
|---|---|
| Útdráttur, Efnisyfirlit, Viðauki, Höfundaréttur | An RU MSc thesis in Icelandic, Department of Engineering, 2024 ([Skemman](https://skemman.is/bitstream/1946/47665/1/MSc_Ritger%C3%B0-9.pdf)) |
| Doktorsnefnd, and the dissertation sentence | RU's Icelandic rules on doctoral studies ([rannsóknarnám](https://www.ru.is/visindin/rannsoknir/rannsoknarnam)) use doktorsnefnd, doktorsritgerð and doktorsgráða; the sentence puts those terms into the official BSc/MSc pattern |
| Þakkir, Skammstafanir | University of Iceland MSc thesis, 2014 ([Skemman](https://skemman.is/bitstream/1946/17516/1/sveinbjorn_oskarsson_msc_2014.pdf)) and HÍ's engineering thesis template ([Overleaf](https://www.overleaf.com/latex/templates/bs-verkefni-taeknifraedinam-haskoli-islands/yhdmxbsqsmsj)) |
| Formáli | University of Iceland MS thesis, 2025 ([Skemman](https://skemman.is/bitstream/1946/50018/4/%C3%81h%C3%A6ttust%C3%BDring%20vi%C3%B0%20%C3%BAtlagningu%20steypu%20%C3%AD%20br%C3%BAardekkjum%20-%20Hver%20eru%20%C3%A1hrifin.pdf)) |
| Orðalisti (glossary) | An RU BSc final report, Department of Computer Science, 2012 ([Skemman](https://skemman.is/bitstream/1946/14153/1/Vefskr%C3%A1ningarst%C3%B6%C3%B0%20-%20Lokask%C3%BDrsla.pdf)) |
| Breytuheiti (list of symbols) | HÍ's engineering thesis template ([Overleaf](https://www.overleaf.com/latex/templates/verkefni-taeknifraedinam-haskoli-islands/drkmfhsznkxc)), which offers it for the list of variables. The RU Icelandic theses checked have no list of symbols, so there is no RU precedent; "Táknaskrá" is the alternative |
| Yfirlýsing um notkun gervigreindar | [RU's guidelines on AI in study](https://www.ru.is/hr/starfsemi/stefnur-og-samthykktir/leidbeinandi-vidmid-um-notkun-gervigreindar-i-nami-og-kennslu-fyrir-kennara-og-nemendur-hr) ask students to "gera grein fyrir" their AI use and speak of a "yfirlýsing" |
| Yfirlýsing um hagsmunatengsl | "Hagsmunatengsl" is the term of [RU's code of conduct](https://www.ru.is/namid/reglur/sidareglur) (rule 7); the phrase is Læknablaðið's author requirement "Yfirlýsing um hagsmunatengsl höfunda" ([Læknablaðið](https://www.laeknabladid.is/fragangur-greina/fyrir-hofunda)) |
| Myndaskrá, Töfluskrá, Heimildir | babel's Icelandic names |

The template's author, a native Icelandic speaker, reviewed all of these labels and the inside-cover sentence on 1 November 2026 and confirmed them; "Breytuheiti" and babel's list names were kept by that review. `\renewcommand` any of them in `metadata.tex` if your department prefers other terms. Dates in the reference list follow [RU library's Icelandic APA guide](https://bokasafn.ru.is/apa/vefsidur): "(2020, 15. október)" after the author and "Sótt 12. ágúst 2020, af" for retrieval dates. The library-permission text stays in English because it is the library's own wording.

## What the template handles for you

These are the technical issues a real thesis hit with `apa7` + LuaLaTeX, fixed here at the source:

- **RU front pages**: the first two pages reproduce RU library's official 2025 front pages (title page; inside cover with supervisor, examiner, submission sentence and copyright line) in English or Icelandic, plus the signature and library-permission pages for bound copies, with the RU logo drawn in TikZ (`rulogo.sty`). The class sets these pages from `metadata.tex`, so a correction to RU's wording reaches a thesis by updating `ruthesis.cls`.
- **Double-sided page flow**: for printing, the copyright page is on the back of the title page (the inside cover, as on RU's front pages and in RU's official template). Every other front-matter part, each abstract and Chapter 1 start on a right-hand page, so a one-page part such as the signature page, the library-permission page, the dedication or an abstract has an empty back. Right-hand means an odd physical page, counted from the cover when there is one. PDF page labels run A, B on the cover, roman from the title page and arabic from Chapter 1, with no label repeated. `\RUblankversofalse` drops the empty pages for a PDF-only copy.
- **Cross-references**: `\cref` names what it points to, capitalized as APA writes it ("Table 1", "Appendix A") and in Icelandic in an Icelandic thesis ("Tafla 1", "Viðauki A", "Jafna (1)", "Mynd 1 og Tafla 1"). cleveref prints the name in the nominative only, so where Icelandic needs another case write the word and `\ref`: `í töflu~\ref{tab:x}`; cleveref loads at the end of the preamble, after every package that defines a label type. `\appref` prints "Appendix" alone when there is only one, as apa7's heading does.
- **Straight quotes**: type `"..."` and csquotes prints curly quotes, in Icelandic passages too (babel's Icelandic `"` shorthand is off).
- **Front-matter pages are self-contained**: `main.tex` reads each page through `\RUfrontpage` or `\RUlistpage`, which read it inside a group. A page that sets single spacing or its own paragraph spacing keeps it to itself. Before this, the copyright and library-permission pages' settings ran on to the end of the document, and the body came out single-spaced with block paragraphs in manuscript mode.
- **Text and headings**: the layout of the official LaTeX template and the APA theses on Skemman: single-spaced text, numbered headings (1, 1.1, 1.1.1) with apa7's single-spacing heading space, each chapter on a new page, a right-hand page in print, and the chapter's number and title in the page header, and chapter-style headings (`\RUheadings`), with APA's 0.5 in first-line indent (APA 7 §2.24; apa7 sets it only in its own title page, which the RU title page replaces). apa7's manuscript mode spaces headings for double-spaced text, a fifth of a line above and below, which set single-spaced headings tight against the text; at single spacing the class takes apa7's own document-mode heading space. `\RUspacing{double}`, `\RUnumberedheadingsfalse`, `\RUchapterbreaksfalse` `\RUpageheader{shorttitle}` and `\RUheadings{apa}` give APA's manuscript layout instead; the `apa-titlepage` test configuration builds it.
- **Front matter in RU's order**: as in RU's official LaTeX thesis template, the title and copyright pages come first, then the signature, library-permission and dedication pages, the contents and the lists (figures before tables, then abbreviations, glossary and symbols), then the abstracts and the prose pages (preface, acknowledgments, declarations). As APA has it, the contents page lists every front-matter page that has a heading, and each is a PDF bookmark.
- **Acronyms** via the `acronym` package: `\ac{KPI}` expands at first use and abbreviates after; the List of Abbreviations is generated from the same definitions, lists only what the text uses, and `\acresetall` makes Chapter 1 the first use after the front matter.
- **Appendix numbering**: `apa7` leaves appendix subsections counting from the last body chapter (`6.1` under Appendix A). A hook on `\appendix` in `ruthesis.cls` makes them read `A.1`, `B.1`, so `main.tex` needs nothing but `\appendix`. apa7 also restarts the table and figure counters in every appendix while hyperref names link targets by the bare number, so Table B1 and Table D1 shared one target and the List of Tables sent both to one page; the targets now carry the appendix letter.
- **Cross-references that cannot go stale**: `\secref{sct:3.2}` for `§3.2` and `\appref{app:survey}` for `Appendix A`, both clickable; `cleveref` for everything else.
- **Reference list** set ragged right as APA 7 has it, so a long URL no longer stretches a justified line; URLs break instead of overflowing; same-year works whose author lists differ are told apart by naming enough authors (`uniquelist=minyear`, APA 7 §8.18); Zotero `annotation` notes are stripped; Better BibTeX newspaper and magazine articles print APA-style full dates with no `[newspaper]` descriptor.
- **Icelandic**: `babel` has Icelandic as a secondary language, so the útdráttur hyphenates correctly, and the title page has an optional Icelandic title line.
- **Sans-serif font fix**: the original RU logo package reset `\sffamily` to a font that does not exist under LuaLaTeX, so every `\textsf` silently fell back to Latin Modern Roman. Removed.
- **Unicode symbols** pasted into text (☐ ☑ → ≤ ≥ ± ≈ …) render instead of disappearing as hollow boxes.
- **Long tables**: `longtable` and `xltabular` so a glossary or appendix table breaks across pages instead of running off the bottom; `Y` and `L{width}` ragged-right column types, and `K{width}` for the row labels of a matrix, which are never hyphenated. Every table's rows are set a quarter apart (`\arraystretch` 1.25), so a row of several lines is set off from the next, as booktabs advises and the department's tables do. A table's note is `\tablenote{...}`, a small flush-left paragraph that starts with *Note.*, the same as `\figurenote`: after the caption in a float, or after a long table, which `threeparttable` cannot hold.
- **Figures**: the TikZ house style in `ruthesis.cls` gives every diagram one look in the RU colors; the `altfigure` environment attaches screen-reader alt text (any letters, Icelandic included); a float barrier before every chapter keeps each figure or table in its chapter (`\RUfloatbarriers`); captions "Figure 2.1: Title" numbered within the chapter, a figure's below it and a table's above it, as the APA theses on Skemman set them (`\RUcaptions{apa}` for APA's number and title above both); figure notes are set flush left, as APA 7 sets them, instead of centred under the image; a `figpanel` pgf layer beneath `background` and a `figpanel` style take a panel drawn behind a whole diagram; `\includepdf` embeds standalone PDFs as appendices.
- **Footnote links**: apa7 rewrites `\footnote`, so hyperref's footnote anchors were never written and every footnote mark linked to the last page. The marks are left unlinked (`hyperfootnotes=false`); a footnote sits on its mark's page.
- **Page layout**: up to three floats share a page and one may fill .85 of it, so a tall table no longer takes a page of its own with an empty foot (apa7's manuscript mode allows one float per page, from manuscripts that put them all at the end); a page holding only floats puts them at the top instead of centering them vertically; widow and orphan lines are forbidden (`\widowpenalty`, `\clubpenalty` and `\displaywidowpenalty` at 10000).
- **Readability**: no word that begins with a capital is hyphenated (names, acronyms, named terms), an English break leaves at least three letters on each side, the first paragraph after every heading is indented as APA indents every paragraph, every chapter-level heading starts at the same height, and a section heading with too little room for its first lines at the foot of a page starts the next page instead.
- **Layout report**: after the gates, `make` reads the PDF with `scripts/check_layout.py` for what the log never reports: half-empty pages, a heading at the foot of a page, a word split across pages, one-word last lines, a capitalised word or a one- or two-letter fragment hyphenated, a figure or table before the page of its first mention, more than a page after it or in another chapter, and PDF-outline entries that miss their heading. It is a report, not a gate: it never fails the build, and it needs PyMuPDF (`pip install pymupdf`).
- **Accessibility metadata**: the PDF declares its language and displays the document title instead of the filename.
- **Disclosure pages**: a Declaration of Competing Interests and a placeholder page for the student's own statement on AI use, which [RU's guidelines on AI in study](https://www.ru.is/hr/starfsemi/stefnur-og-samthykktir/leidbeinandi-vidmid-um-notkun-gervigreindar-i-nami-og-kennslu-fyrir-kennara-og-nemendur-hr) ask for. Both can be switched off.
- **Degree types and languages**: thesis, dissertation (committee, ISBN/ISSN, B5, CC license) or project report, in English or Icelandic, from two switches.
- **Units, numbers and code**: `siunitx` for quantities and units, and for table columns aligned on the decimal point, with APA's no-leading-zero rule for values that cannot exceed 1 (`S[print-zero-integer=false]`, `\numnolead`); `listings` with a wrapping style, reading code from its own file in `code/`; a `\hyphenation` slot for names TeX breaks badly, which also keeps "Table" and "Figure" whole. In an `S` column a cell that is not a number, the header included, goes in braces (`{---}`, `{\textbf{CVR}}`); siunitx otherwise stops with "Invalid number".
- **Line breaks after dashes**: LuaTeX cannot break a line after the en or em dash that `--` or `---` makes, so a compound such as project--programme--portfolio ran into the margin. `ruthesis.lua` puts the break back, as pdfTeX has it, except inside a number range such as 12--15.
- **Quality gates**: `scripts/check_overfull.py`, `scripts/check_missing_glyphs.py` and `scripts/check_references.py` fail the build on defects LaTeX only warns about: an overfull box, a figure or table too tall for its page, a missing character, or a reference or citation that printed as "??" or a bare key. `-halt-on-error` means no PDF is produced from a broken source. `make lint` runs chktex on every source with the settings in `chktexrc` and fails on any report; a false positive is suppressed on its own line with its reason, and the one check switched off project-wide says why in `chktexrc`.

## Project Structure

```
RU_APA7_Thesis/
├── main.tex                    # Master document (entry point): the outline of the thesis
├── ruthesis.cls                # The document class: apa7 plus everything the template adds
├── ruthesis.lua                # The class's Lua code: line breaks after dashes
├── rulogo.sty                  # Official RU logo (TikZ)
├── Makefile                    # make / make lint / make test / make clean
├── preamble/
│   ├── config.tex              # Switches: language, document type, paper, optional pages
│   ├── packages.tex            # Your packages, fonts and .bib files
│   ├── metadata.tex            # Title, author, supervisors, ISBN — the names
│   └── macros.tex              # Your own commands
├── frontmatter/                # your front-matter pages (RU's own pages are set by the class)
│   ├── abstract.tex            # English abstract (the text only)
│   ├── abstract_is.tex         # Icelandic abstract, útdráttur (the text only)
│   ├── dedication.tex · acknowledgments.tex · preface.tex
│   ├── coi.tex                 # Declaration of competing interests
│   ├── ai_disclosure.tex       # Disclosure of AI integration
│   ├── abbreviations.tex       # Acronym definitions + List of Abbreviations
│   ├── glossary.tex            # Glossary (longtable)
│   └── symbols.tex             # List of symbols
├── chapters/01_introduction.tex … 06_conclusion.tex
├── appendices/appendix_a.tex, appendix_b.tex
├── figures/                    # Figure files (.png, .pdf)
├── code/                       # Code shown with \lstinputlisting (example.R)
├── tables/                     # Standalone table files (optional)
├── references/references.bib   # Bibliography database
├── scripts/
│   ├── check_overfull.py       # fails on any "Overfull \hbox/\vbox" or "Float too large" in the log
│   ├── check_missing_glyphs.py # fails on any "Missing character" in the log
│   ├── check_placeholders.py   # lists \todo items and placeholder text before submission
│   ├── check_references.py     # fails on any unresolved reference or citation in the log
│   ├── run_gates.py            # runs the three log gates; make check, the variants and CI call it
│   ├── check_layout.py         # reads the PDF for half-empty pages, bad hyphenation ... (a report)
│   ├── check_lint.py           # runs chktex on every source; fails on any report
│   └── build_variant.py        # builds tests/variants/<name>.tex on top of config.tex; CI reads the list from it
├── tests/
│   ├── test_check_scripts.py   # unit tests for the gates
│   ├── test_structure.py       # where definitions may go; every front-matter page read in a group
│   └── variants/*.tex          # one configuration per switch (icelandic, phd-dissertation, …)
├── icelandic-apa.lbx           # APA bibliography strings in Icelandic
├── .github/workflows/build-pdf.yml
├── latexmkrc                  # LuaLaTeX + Biber configuration (also read by Overleaf)
├── chktexrc                   # chktex settings for make lint
├── .gitignore
├── LICENSE                     # MIT
├── NOTICE                      # Credits: the work this template contains or draws on
├── AGENTS.md                   # Instructions for AI assistants maintaining the template
└── CLAUDE.md                   # Claude Code entry point; imports AGENTS.md
```

## APA7 Configuration

| Setting | Value |
|---|---|
| Document class | `ruthesis` (`ruthesis.cls`), built on `apa7` (CTAN) |
| Mode | `man` (professional manuscript) |
| Body text | Single-spaced by default (`\RUspacing{double}` for APA's double spacing); 0.5 in first-line indent; justified |
| Font size / paper | 12pt / A4 |
| Figures | Inline (`floatsintext`); captions numbered within the chapter, a figure's below it and a table's above it (`\RUcaptions{apa}` for APA's above both) |
| Page header | The chapter's number and title from Chapter 1 on (`\RUpageheader{shorttitle}` for APA's running head) |
| Citations | `biblatex-apa` with `biber` |
| Font | TeX Gyre Termes (Times New Roman equivalent) with the matching TeX Gyre Termes Math, so formulas and siunitx numbers share the text's typeface; TeX Gyre Heros for sans and TeX Gyre Cursor for code, the matching set |
| Heading numbering | On (1, 1.1, 1.1.1), so `\secref` prints §3.2; `\RUnumberedheadingsfalse` for unnumbered APA headings |

### Heading Levels

| Level | LaTeX Command | `\RUheadings{department}` (default) | `\RUheadings{apa}` |
|---|---|---|---|
| 1 | `\section{}` | "Chapter 1" over the title, 24 pt bold, flush left | Centered, Bold |
| 2 | `\subsection{}` | 17 pt bold, flush left | Flush Left, Bold |
| 3 | `\subsubsection{}` | 14 pt bold, flush left | Flush Left, Bold Italic |
| 4 | `\paragraph{}` | Indented, Bold, Period. Text continues. | the same |
| 5 | `\subparagraph{}` | Indented, Bold Italic, Period. Text continues. | the same |

## Writing Quick Reference

```latex
% Citations
\parencite{Vial2019}                 % (Vial, 2019)
\textcite{Vial2019}                  % Vial (2019)
\parencite[p.~42]{Vial2019}          % (Vial, 2019, p. 42)
\parencite{Vial2019,Duchek2020}      % (Duchek, 2020; Vial, 2019)
(as in \nptextcite{Vial2019})         % (as in Vial, 2019): a citation inside parentheses
\posscite{Vial2019} review           % Vial's (2019) review: a possessive citation

% Acronyms (defined in frontmatter/abbreviations.tex)
\ac{KPI}      % first use: Key Performance Indicator (KPI); later: KPI
\acp{KPI}     % plural       \acf{KPI} full form    \acs{KPI} short form

% Cross-references
\cref{fig:conceptual_framework}      % Figure 1
\secref{sct:methods}                 % §3   (numbered headings, the default)
\appref{app:survey}                  % Appendix A

% A diagram in the house style with alt text; the caption below it (\RUcaptions
% department, the default; for apa, the \caption line goes above the image)
\begin{figure}[htbp]
  \centering
  \begin{altfigure}{Plain-text description for screen readers.}
  \begin{tikzpicture}[rufig]
    \node[figcard] (a) {\figstep{1}{Step}\\[1pt]\figsub{detail}};
  \end{tikzpicture}
  \end{altfigure}
  \caption{Caption in Title Case}\label{fig:example}   % Figure 2.1: Caption in Title Case
  \figurenote{Explain abbreviations and symbols.}       % the note after the caption
\end{figure}

% A table: the caption above the tabular (both styles), its note after the table
\begin{table}[htbp]
  \centering
  \caption{Caption in Title Case}\label{tab:example}   % Table 2.1: Caption in Title Case
  \small                                                % table text
  \begin{tabular}{lr} \toprule Item & Value \\ \midrule A & 1 \\ \bottomrule \end{tabular}
  \tablenote{Explain abbreviations and symbols.}
\end{table}

% Draft markers (remove before submission)
\todo{...}  \fixme{...}  \draftnote{...}  \lipsum[1]
```

Keep `\ac{}` out of `\section{}` and `\caption{}` arguments: the contents page and the lists would consume the first, expanded use. Use the plain short form there.

## Language and spelling

Template text is in American English, as APA style uses. The one exception is RU's official front-page sentence, kept exactly as RU writes it ("in partial fulfilment of the requirements"). Icelandic text follows the sources listed above.

## Working with AI assistants

`AGENTS.md`, which Claude Code reads through `CLAUDE.md`, tells AI coding assistants how to maintain the template: the build and its gates, where each thing goes, the conventions the class implements, and the tests. A thesis started from the template can change or delete both files.

Whatever tools you use, RU asks you to state whether and how you used AI; that statement goes on the AI-use page and is yours to write.

## Customization

- **Author details**: edit `preamble/metadata.tex` only. Every front-matter page reads from it.
- **Add a chapter**: create `chapters/07_name.tex` and `\input` it in `main.tex`. Chapters are `\input`, not `\include`: the class starts each chapter on a new page (`\RUchapterbreaks`), and with that switch off the chapters run on, as APA headings do, which `\include` would prevent.
- **Remove a front-matter page** (dedication, preface, competing interests, AI disclosure, glossary, symbols, signature pages): flip its switch in `preamble/config.tex`.
- **Ph.D.**: set `\RUdocumentType` to `dissertation`, fill `\thesisCommitteeList`, `\thesisISBN`/`\thesisISSN`, leave `\thesisECTS` empty, and consider `b5paper` and `\RUcclicensetrue`.
- **Embed a PDF as an appendix**: `\includepdf[pages=-, scale=0.88, offset=0 4mm, frame=true, pagecommand={\thispagestyle{plain}}]{file.pdf}` after the appendix `\section`; the offset lifts the framed page so it clears the page number at that scale. Add `link, linkname=spec` to the options to name a link target for every page of the embedded document, `spec.<page>` by its own page number: `\hyperlink{spec.22}{Table~A5}` then links to that page and keeps the document's own label, which no `\label` in the thesis can give. A document the reader has to use, with its own tables and cross-references, reads better converted into the thesis's own LaTeX, checked word for word against the source: its tables then follow the thesis's style and its references link like the rest.
- **Appendices in the contents to the second level**: a long appendix's third-level headings can fill the contents page. `\addtocontents{toc}{\protect\setcounter{tocdepth}{2}}` as the first line of the first appendix lists the appendices to their second level only; the PDF bookmarks keep every level.
- **Two short front-matter parts on one page** (both abstracts, or the List of Figures and the List of Tables): in `main.tex`, star the first one, as in `\RUfrontpage*{...}` or `\RUlistpage*{...}`. The next part then follows on the same page after a two-line gap. The default keeps one part per page.
- **References**: add entries to `references/references.bib`. If you export from Zotero with Better BibTeX, nothing else is needed; the preamble handles its quirks.

## Troubleshooting

- **`! LaTeX Error: Something's wrong--perhaps a missing \item` at `\end{acronym}`**: the List of Abbreviations prints only used acronyms, and the previous build's `.aux` marked acronyms that no longer exist (you renamed or removed them). Run `make distclean && make`.
- **A build error leaves no `main.pdf`**: intended. `-halt-on-error` stops at the first LaTeX error; read the `!` line in `.build/main.log`.
- **`make` fails with an overfull box**: fix the line it names (rewrite, break the URL, use ragged-right `Y`/`L{}` columns, or `xltabular` for a long table). Do not silence the gate.
- **A symbol prints as a hollow box or nothing**: `check_missing_glyphs.py` names the character; add a `\newunicodechar` line in `preamble/packages.tex`.
- **`make` fails with an unresolved reference or citation**: `check_references.py` names the label or key. Fix the label name or add the entry to `references/references.bib`; the PDF would otherwise print "??" or the bare key.

## Reykjavik University requirements

Check the current rules before submission; they change.

- [Rules on submission of final theses at RU](https://www.ru.is/en/about-ru/rules/rules-on-submission-of-final-theses-at-ru)
- [Graduate study, Department of Engineering](https://en.ru.is/st/de/graduate-study/)
- [Guiding Principles for the Use of AI in Teaching and Learning](https://www.ru.is/en/about-ru/rules/guiding-principles-for-the-use-of-artificial-intelligence-in-teaching-and-learning-at-reykjavik-university)
- The outside cover for binding is produced by RU; this template produces the inside title page.

## Maintenance and contributions

Build-level fixes found while writing theses on the template are ported back to it; layout choices made for one thesis are not. Two such choices were considered and declined on 7 November 2026: the List of Tables following the List of Figures on the same page (the default is one part per page; Customization shows the starred form that does it), and `\setlength{\parskip}{0pt}` inside the contents page's `singlespace` block. That line worked around a leak: the library-permission page's paragraph spacing ran on through the rest of the document and spread out the contents page. Each front-matter page is now read inside a group, so the leak is fixed at its source and the line is not needed.

A second port, on 8 November 2026, took nine findings and three layout defaults from the thesis. Its three layout defaults (block paragraphs, chapters that run on, blank backs in print) were replaced the same day by the department's layout. Ported: flush-left figure notes; page links into an embedded PDF (Customization); four chktex settings, each with its reason in `chktexrc`; a float barrier before every heading, behind the `\RUfloatbarriers` switch, with float fractions of .85 above the text and .8 for a float page; braced non-numeric cells in `S` columns and a note pattern for long tables (both under What the template handles); "Table" and "Figure" kept whole; and a corrected comment on the abstract pages. Two items changed on the way. The thesis allowed a break after an en dash by hand with `--\allowbreak{}`; the class now does it for every dash (`ruthesis.lua`), so the hand-placed breaks are no longer needed. The thesis's `\setcounter{topnumber}{3}` had no effect, because apa7's manuscript mode allows one float per page in all; the class now allows three, which is what lets the float barrier work without leaving half-empty pages. One setting was not ported: `\bottomfraction` .6, which is apa7's own value already.

The department's layout followed the same day, measured on the department's theses: indented paragraphs and chapters on new pages again (block paragraphs and run-on chapters reverted), apa7's document-mode heading space at single spacing, the chapter's number and title in the page header (`\RUpageheader`), captions numbered within the chapter with a figure's below it and a table's above it (`\RUcaptions`), chapter-style headings (`\RUheadings`), and blank backs for print kept. For the headings the class takes the thesis's two workarounds: titlesec loads only after apa7's levels four and five are set aside, since it cannot read apa7's `\subparagraph`, and only level 1 uses titlesec, because titlesec leaves a heading's link target at the foot of the previous page when the heading begins a page; levels two and three use LaTeX's `\@startsection`. Unlike the thesis, apa7's own levels four and five are given back after titlesec loads, so they keep APA's run-in form and full stop. Every unnumbered front-matter heading now has its own link target (`\phantomsection`). The contents page's chapter lines take dotted leaders, set in the text weight, and a wider page-number box so the front pages' roman numbers (xxvii) clear them; the abstract's heading is flush left. The sample tables left `threeparttable`, which holds a caption to the table's width, and a note now follows the table as `\tablenote`.

A readability pass followed the same evening, also from the thesis: the float barrier only before chapters (barriers before sections left pages a third to half empty when a large float waited at the next heading), no hyphenated capitalised words and at least three letters each side of an English break, the first paragraph after every heading indented, every chapter-level heading at one height, small table text, guidance on lists, and the layout report (`scripts/check_layout.py`), which reads the PDF and runs after the gates as a report. The checker's thesis-specific parts were made general: the body is found by its page label, the references and appendices by their names in either language, and an embedded PDF's pages by the absence of the body font.

An appendix pass followed: rows set a quarter apart in every table, the `K{width}` column for matrix row labels, `\posscite` for a possessive citation and biblatex-apa's `\nptextcite` for a citation inside parentheses, notes set in roman with a bold run-in label, and a recipe for listing the appendices in the contents to their second level. That last one is a recipe, not a switch: it is one line, needed only for a long appendix.

A last pass followed on 14 December 2026, after the thesis was defended: the reference list in biblatex-apa's own APA 7 order, a gate for a figure or table too tall for its page, `beginpenalty=10000` for a list a paragraph leads into, no hyphenation inside a figure's boxes, and a glossary sample with group headings and a cited definition.

The template is shared as-is and is not actively maintained. It has been offered to Reykjavik University as a free contribution: RU, a department or anyone else is welcome to fork it, adopt it or pull whatever is useful, under the MIT License.

## Credits and license

- **Template**: Fannar Örn Maximus Hermannsson, 2026, MIT License ([LICENSE](LICENSE)); the credits below are also in [NOTICE](NOTICE). Written while an MSc student at RU; an unofficial template, not RU material.
- **Front-page wording**: RU library's official front pages for theses (2025, Icelandic and English; the library's Overleaf cover page is CC BY 4.0), reproduced in `ruthesis.cls`.
- **Original RU template** ("ru-thesis", MIT, © 2020 Joseph Timothy Foley; original author Björn Þór Jónsson; cover package by Marcel Kyas; `latex@ru.is`): the layout of the title, copyright, signature and library-permission pages, and `rulogo.sty`. Its memoir-based class and bundled IEEEtran files are not used here.
- **RU logo in TikZ**: Johannes Berger Gunnarson (2022), after the logo by Alli Metal and Annetta Scheving (2009). The RU name and logo belong to Reykjavik University. The drawing is included on the same basis as the official RU template, which publishes the identical file on GitHub and in its Overleaf template: it redraws the logo with the free TeX Gyre Heros font, which avoids the licensing problem of the logo artwork's own font. RU library's own official front pages for theses also carry the logo, including the library's Overleaf cover-page template. If your department asks for the official artwork, set `\RUlogo` to `file` and put the logo from RU's front pages in `figures/ru-logo.pdf`; set it to `none` to leave the logo out.
- **apa7 class**: Daniel A. Weiss, [CTAN](https://ctan.org/pkg/apa7), LPPL. **biblatex-apa**: Philip Kime, LPPL. Neither is included, except that `icelandic-apa.lbx` copies its date and locator hooks unchanged from biblatex-apa's `american-apa.lbx`; those parts remain under the LPPL.
