# AGENTS.md — maintaining the template

This file tells AI coding assistants how to maintain the RU APA7 LaTeX thesis template; Claude Code reads it through `CLAUDE.md`. It covers the template itself. A thesis started from the template belongs to its author, who can change or delete both files there.

---

## Build

- Compile with **LuaLaTeX + Biber only**. Never pdfLaTeX: the template loads OpenType fonts with `fontspec`.
- `make` builds into `.build/` and then runs the three gates (`scripts/run_gates.py`, the one list of them), then prints a layout report read from the PDF (`scripts/check_layout.py`: half-empty pages, headings at a page foot, words split across pages, one-word last lines, bad hyphenation, a float before the page of its first mention or more than a page after it, outline entries that miss their heading). The report never fails the build; look at each page it names and fix what a reader would notice. `make test` also builds every configuration in `tests/variants/`. Plain `latexmk` reads `latexmkrc`.
- A build is good only when `make` exits 0: no LaTeX error, no overfull box of any size, no float too tall for its page, no missing glyph, no unresolved reference or citation. Fix the cause; never silence a gate and never use `latexmk -f`.
- Read errors in `.build/main.log` (the first line starting with `!`).
- `missing \item` at `\end{acronym}` means a stale `.aux`: run `make distclean && make`.
- On Overleaf the compiler must be set to LuaLaTeX (Menu → Compiler); Overleaf reads `latexmkrc`.

---

## Where things go

| What | File |
|---|---|
| Language, document type, paper, apa7 mode, optional pages, logo, cover PDF | `preamble/config.tex` (read before `\documentclass`) |
| Title, author, dates, degree, program, department, supervisors, examiner, committee, ISBN | `preamble/metadata.tex` |
| A student's own packages, fonts, `.bib` files, numbered headings | `preamble/packages.tex` |
| A student's own commands | `preamble/macros.tex` |
| The template itself: packages, labels in English and Icelandic, formatting, apa7 fixes (appendix hook), front-matter commands (`\RUfrontpage`, `\RUlistpage`, `RUabstract`), writing macros (`\secref`, `\appref`, `altfigure`, `\fitwidth`, `\todo`), TikZ house style | `ruthesis.cls`, with its Lua code in `ruthesis.lua` (labels are overridden with `\renewcommand` in `metadata.tex`, which is read after the class) |
| Front matter, chapters, appendices (content only) | `frontmatter/`, `chapters/`, `appendices/` |
| References | `references/references.bib` |

Never type a name, title, degree or date into `main.tex` or a page file; use the `\thesis...` macros. People lists are `\RUperson{Name}{Role}{Affiliation}` entries in `metadata.tex`.

---

## Conventions the template implements

The sample chapters and the README show these; keep all three in step with the class.

- **Abstracts**: `frontmatter/abstract.tex` and `abstract_is.tex` hold only the text inside `\begin{RUabstract}{english}` / `{icelandic}`; the environment sets title, date, heading and keywords.
- **Acronyms**: define in `frontmatter/abbreviations.tex`; write `\ac{KPI}`, `\acp{KPI}`, `\acf{KPI}`. Keep `\ac` out of `\section{}` and `\caption{}` arguments.
- **Cross-references**: `\cref{fig:x}`; `\appref{app:x}` for appendices; `\secref{sct:x}` for sections (headings are numbered by default; `\RUnumberedheadings` in `config.tex`). Never type a number or appendix letter by hand. A long appendix can be listed in the contents to its second level only: `\addtocontents{toc}{\protect\setcounter{tocdepth}{2}}` as the first line of the first appendix. The one exception is a label inside an embedded PDF, which is that document's own: `\includepdf[..., link, linkname=spec]{file.pdf}` names a target for each of its pages, and `\hyperlink{spec.22}{Table~A5}` links to its page 22. A document the reader has to use, with tables and cross-references, reads better converted into the thesis's own LaTeX, checked word for word against the source.
- **Figures**: the caption's place follows `\RUcaptions` in `config.tex`, and `make unit` checks it. With `department` (the default) a figure's `\caption{...}\label{...}` goes after the image and a table's before the tabular; with `apa` both go before. The note comes last: `\figurenote{...}` after a figure, `\tablenote{...}` after a table, both set flush left with *Note.* Do not wrap a table in `threeparttable`: it holds the caption to the table's width. TikZ uses the house styles in `ruthesis.cls` and defines no colors of its own; wrap each figure in `\begin{altfigure}{plain-text description}` for alt text; `\fitwidth{...}` shrinks a figure only if it is wider than the page.
- **Tables**: `tabularx` with `Y`/`L{width}` columns so text wraps (A4 and B5); `xltabular` or `longtable` for tables longer than a page; a table's note is `\tablenote{...}`, after the table, a long one included (which keeps its caption at its start). Rows are set a quarter apart by the class (`\arraystretch` 1.25); do not change it per table. A matrix's row labels go in a `K{width}` column, which never hyphenates. Set a table's text `\small`, after its `\caption`; `\footnotesize` only for a table that would not otherwise fit one page ("Float too large for page"). Numbers go in siunitx `S` columns, aligned on the decimal point; every cell of an `S` column that is not a number, the header included, goes in braces (`{---}`, `{\textbf{CVR}}`), or siunitx stops with "Invalid number"; for values that cannot exceed 1 (p, r, β) give the column `print-zero-integer=false` and type `0.52`, which prints APA's `.52`. In text, `\numnolead{0.01}` prints `.01`.
- **Bold math**: `\symbfit{x}` (bold italic) or `\symbf{\Sigma}` (bold upright); `\bm` and `\boldsymbol` map to `\symbfit`.
- **Units and code**: `siunitx` (`\qty{9.81}{\metre\per\second\squared}`); code from its own file with `\lstinputlisting[language=R, caption={...}, label={lst:x}]{code/x.R}`, so the listing is the code that ran; add `float=htbp` to a short listing so it does not split across a page.
- **Citations**: `\parencite{key}`, `\textcite{key}`, `\parencite[p.~42]{key}` (biblatex-apa). Inside parentheses a citation takes none of its own: `(as in \nptextcite{key})` prints "(as in Vial, 2019)". A possessive is `\posscite{key}`: "Vial's (2019)".
- **Lists**: a set the text names as a set is numbered (`enumerate`), and a list whose order means nothing takes bullets. Labelled items (RQ1, H1) put the bold label in the margin with no bullet, `\begin{itemize}[leftmargin=3.4em, labelwidth=2.9em, labelsep=0.5em, align=left]` with `\item[\textbf{RQ1}]`; a long title goes on its own line. A list that a paragraph leads into takes `beginpenalty=10000` among its options, so the lead-in is never left alone at the foot of a page. Items a paragraph long become paragraphs with a bold run-in label instead of a list. Every label is bold; italics are only for a term where it is introduced and for titles of works. A note, a definition or a remark in the text takes a bold run-in label that ends with a full stop (`\textbf{Scoring note.}`) and stays in roman; never set a whole paragraph in italics. A label that stands alone starts with a capital, and its item ends with a full stop.
- **Layout**: the defaults are the APA practice of RU's Department of Engineering: APA's 0.5 in paragraph indent, single spacing with apa7's single-spacing heading space, "Chapter 1" chapter openings and 24, 17 and 14 pt flush-left headings, leaders on the contents page's chapter lines and a flush-left abstract heading (`\RUheadings`), numbered, each chapter on a new page (`\RUchapterbreaks`), the chapter's title in the page header (`\RUpageheader`), captions numbered within the chapter, a figure's below and a table's above (`\RUcaptions`), a float kept in its chapter (`\RUfloatbarriers`; no barrier before sections, which left pages half empty), every chapter-level heading 40 pt down its page, the first paragraph after every heading indented, no capitalised word hyphenated and at least three letters each side of an English break, and in print every front-matter part and each abstract on a right-hand page (`\RUblankversotrue`). These are the author's choices; do not add `\newpage`, `\noindent` or `\vspace` to change them, and do not change the defaults without asking.
- **Dashes**: type `--` (en dash, APA's dash between equal terms and in ranges) and `---` (em dash). The class allows a line break after either, except inside a number range, so `--\allowbreak{}` is not needed.
- **Icelandic**: text in the other language goes in `\begin{otherlanguage}{icelandic}` or `\foreignlanguage{icelandic}{...}`.

---

## Maintaining the template

- Every switch in `config.tex` has a configuration in `tests/variants/`. A variant file holds only overrides (`\renewcommand{\RUlanguage}{icelandic}`, `\RUcoifalse`), inserted into the current `config.tex`; fixtures go in `tests/variants/<name>.files/`. Add one when you add a switch, and run `make test`.
- Spelling: American English (APA), except RU's official front-page sentence, kept verbatim ("fulfilment").
- Compiled PDFs are not committed; CI attaches the PDF to the `latest-main` release.
- Front-page wording follows RU library's official front pages (2025); Icelandic labels cite their source in `ruthesis.cls`. Do not change them without a source.
- The template's code goes in `ruthesis.cls`, which needs no `\makeatletter`; Lua goes in `ruthesis.lua`, which chktex does not read and LuaTeX loads with `require`. `preamble/` holds what a student sets or adds. `main.tex` is the outline: it reads `config.tex`, loads the class, `\input`s the other preamble files, and its body defines nothing. Page, chapter and appendix files hold content: no `\newcommand`, `\def`, `\let`, `\usepackage` or `\makeatletter`. `tests/test_structure.py` checks this.
- `make lint` (in `make test` and CI) runs chktex on every source with `chktexrc`; it must report nothing. Fix a report, or suppress a false positive on its own line with `% chktex <n> (reason)`. Switch a check off project-wide in `chktexrc` only when a template convention makes it wrong, with the reason there (check 18: csquotes turns a typed `"` into curly quotes).
- Read every front-matter page through `\RUfrontpage` or `\RUlistpage` in `main.tex`, never a bare `\input`. They read the page inside a group, so its `\singlespacing`, `\parindent` or `\parskip` cannot leak into the thesis, and start the next part on a right-hand page.
- Keep the appendix hook and black links in `ruthesis.cls`.
- Every optional page is on by default and starts with `\RUoptionalpage{<name>}`, a blue note naming its switch; `make presubmit` lists any left in. For print, the copyright page is the back of the title page and every other part starts on a right-hand page (`\RUcleardoublepage`).
- In `ruthesis.cls`, internal commands are named `\ru@...`; public ones `\RU...` or `\thesis...`. A command with a common name (`\eg`, `\todo`) is defined as `\ru@<name>` and registered with `\ru@common`: students can `\renewcommand` it, and while a later package loads it is set aside, so a package that defines it (todonotes) wins instead of stopping the build. cleveref loads at the end of the preamble; its settings go in `\AddToHook{package/cleveref/after}{...}` (an early `\crefname` stops with that advice). A switch added to `config.tex` gets a default with `\ru@switch` in the class, so an older `config.tex` still builds.
- RU's front pages (title, copyright, signature, library permission) are commands in `ruthesis.cls`, not files: a correction reaches every thesis that updates the class.
- Keep `README.md` in step: a change to a switch, a command, a gate or a layout default is described there in the same commit.
- A fix found while writing a thesis on the template is ported back when any thesis would have the defect; one thesis's own layout choices are not.
