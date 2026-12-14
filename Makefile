# =============================================================================
# Makefile — RU APA7 Thesis Template (LuaLaTeX + Biber via latexmk)
# =============================================================================
#
#   make            build main.pdf, then run the quality gates (overfull boxes, missing glyphs,
#                   unresolved references and citations) and print the layout report
#   make pdf        build only
#   make check      run the quality gates against the last build's log, then the layout
#                   report (scripts/check_layout.py: half-empty pages, headings at a page
#                   foot, bad hyphenation ... read from the PDF; a report, it never fails)
#   make lint       chktex on every LaTeX source (settings in chktexrc); fails on any report
#   make unit       unit tests for the scripts and the source structure
#   make test       lint, unit tests, and every configuration in tests/variants/
#   make presubmit  list \todo items and placeholder text left in the thesis
#   make variant VARIANT=icelandic   build one configuration into .build/variants/
#   make clean      remove auxiliary files (keep main.pdf)
#   make distclean  remove everything generated, including main.pdf and .build/
#
# Intermediates (.aux, .log, .bbl, ...) land in .build/ (gitignored); main.pdf stays
# at the repo root, which is what the GitHub Actions workflow and Overleaf expect.
# Plain `latexmk` still works (it reads latexmkrc) and leaves intermediates beside
# the sources; the check scripts read whichever log is newer.
#
# -interaction=nonstopmode -halt-on-error: a LaTeX error fails the build instead of
# leaving lualatex waiting at its `?` prompt — and -halt-on-error means a PDF is never
# produced from a broken source.

LATEXMK = latexmk -interaction=nonstopmode -halt-on-error -aux-directory=.build

.PHONY: all pdf check lint unit test variant list-variants presubmit clean distclean

# The gates read the log the build writes, so targets run one after another even
# under `make -j`.
.NOTPARALLEL:

all: pdf check

pdf:
	$(LATEXMK) main.tex

check:
	python3 scripts/run_gates.py
	python3 scripts/check_layout.py

lint:
	python3 scripts/check_lint.py

unit:
	python3 -m unittest discover -s tests

test: lint unit
	python3 scripts/build_variant.py --all

variant:
	@test -n "$(VARIANT)" || { echo "usage: make variant VARIANT=<name>  (names: make -s list-variants)"; exit 1; }
	python3 scripts/build_variant.py $(VARIANT)

list-variants:
	@python3 scripts/build_variant.py --list

presubmit:
	python3 scripts/check_placeholders.py

clean:
	$(LATEXMK) -c main.tex

distclean:
	$(LATEXMK) -C main.tex
	rm -rf .build
