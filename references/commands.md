# Using `texbuild`

| Command | Purpose |
|---|---|
| `texbuild new main.tex` | Start an article. Use `--template beamer` or supply a `.tex` path for another template. |
| `texbuild build main.tex` | Compile incrementally and check. Publish beside the master or at `-o out.pdf` on PASS. |
| `texbuild check main.tex` | Compile without publishing. |
| `texbuild check main.pdf` | Inspect an existing PDF. Add `--log main.log` to check the final TeX and bibliography logs. |
| `texbuild find main.pdf "phrase"` | Show up to four page-numbered excerpts. |
| `texbuild pages main.tex` | Sample both ends of each page, up to 20 pages by default. Select `first last`, `21-40` or `1-last`; `-n 3` gives three nonblank lines per edge. A trailing standalone physical page number is omitted. |
| `texbuild page main.pdf 3` | For [visual review](visual.md) only: render one page (`3`, `first` or `last`). Use `--dpi 180` for finer detail. |
| `texbuild diff old.pdf new.pdf` | Compare page text. Add `--visual` to compare appearance. |
| `texbuild dir main.tex` | Locate the logs, candidate PDF, extracted text and full results. |

For `find`, `pages`, `page` and `diff`, a `.tex` argument selects the latest compiled candidate. These commands do not rebuild after edits. `pages` and `find` reuse its `text.txt` (pages separated by form feeds). A `.pdf` argument reads that file directly.

`check` and `build` share an isolated input mirror and `latexmk -norc` database per master in `$XDG_CACHE_HOME/texbuild` (default `~/.cache/texbuild`). Both run the driver and final checks even when no TeX pass is needed. A changed input set, engine, root or bibliography mode, damaged cache or failed compile starts a fresh mirror. Run `texbuild build main.tex --clean` for an independent rebuild, including after toolchain changes or for date-dependent output. `texbuild dir main.tex` locates the disposable cache; remove that directory between runs to reclaim space.

Builds follow TeX root and program hints. Override with `--engine pdflatex`, `xelatex` or `lualatex`. For sibling inputs, run `texbuild build paper/main.tex --root .` from the project root. Use `--keep-bbl` for a supplied final bibliography.

If the project requires a custom recipe, use it and check the resulting PDF and log. `texbuild doctor` lists installed and missing programs.
