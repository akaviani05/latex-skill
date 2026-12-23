# Build diagnostics

Start with the first actionable error and its source line. `texbuild dir main.tex` locates `result.json`, `final.log` and `bibliography.blg`. Consult `console.log` for driver failures; earlier passes can contain temporary warnings.

- **Missing file:** Check the master, relative paths and `--root`. Use `kpsewhich name.sty` for a missing package and `texbuild doctor` for executables.
- **Undefined command or runaway argument:** Check spelling, packages and engine. Inspect the preceding lines for unmatched braces, misplaced comments or unclosed environments.
- **References:** Check label spelling and uniqueness. Put float labels after captions. `latexmk` already repeats passes, so investigate persistent rerun requests.
- **Bibliography:** Confirm the citation key exists in the active `.bib` and the expected backend ran. Check the first error in the bibliography log.
- **Missing character:** Inspect the rendered symbol and the selected font. A search or extraction failure alone does not establish a printing problem.
- **Layout warning:** Render the affected page and follow [visual review](visual.md). Fix the offending paragraph, display or frame before changing global settings.

`build` and `check` return PASS (0), FAIL (1), invocation or environment error (2), or REVIEW (3). Only a passing build replaces the PDF. For REVIEW, inspect the candidate with `texbuild page main.tex N`.
