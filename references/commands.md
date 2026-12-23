# Using `texbuild`

| Command | Purpose |
|---|---|
| `texbuild new main.tex` | Start an article. Use `--template beamer` or supply a `.tex` path for another template. |
| `texbuild build main.tex` | Compile and check a clean copy. Publish beside the master or at `-o out.pdf` on success. |
| `texbuild check main.tex` | Compile without publishing. |
| `texbuild check main.pdf` | Inspect an existing PDF. Add `--log main.log` to check the final TeX and bibliography logs. |
| `texbuild find main.pdf "phrase"` | Show up to four page-numbered excerpts. |
| `texbuild page main.pdf 3` | Render one page. Use `--dpi 180` for finer detail. |
| `texbuild diff old.pdf new.pdf` | Compare page text. Add `--visual` to compare appearance. |
| `texbuild dir main.tex` | Locate the logs, candidate PDF, extracted text and full results. |

For `find`, `page` and `diff`, a `.tex` argument selects the latest compiled candidate. These commands do not rebuild after edits.

Builds follow TeX root and program hints. Override with `--engine pdflatex`, `xelatex` or `lualatex`. For sibling inputs, run `texbuild build paper/main.tex --root .` from the project root. Use `--keep-bbl` for a supplied final bibliography.

If the project requires a custom recipe, use it and check the resulting PDF and log. `texbuild doctor` lists installed and missing programs.
