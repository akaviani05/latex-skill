---
name: LaTeX
description: Write, build and troubleshoot LaTeX documents and slides.
---

Follow the user's brief and project or venue requirements. Find the master `.tex` and build recipe. Preserve existing style, notation, citations and file layout.

- **Start.** Use the prescribed template. Otherwise `texbuild new main.tex` creates an article; add `--template beamer` for slides. Use only supplied author information.
- **Edit.** Keep revisions focused. Use semantic structure, labels and cross-references. Check that edits preserve meaning.
- **Build.** Use the project's command or `texbuild build main.tex`. Only PASS replaces the PDF. `texbuild check main.tex` previews without publishing. Both reuse `latexmk` state; use `--clean` for a fresh build. `texbuild check main.pdf` inspects an existing PDF.
- **Review text first.** `texbuild pages main.tex` shows the start and end of each page (first 20); append `first last` or `2-6` to select pages. `texbuild find main.tex "phrase"` locates a change. Use `.tex` for the latest candidate, `.pdf` for the published file. `texbuild dir main.tex` locates `text.txt`, `result.json` and logs.
- **Visual review is exceptional.** Only render or open PNGs when explicitly requested, needed to check a figure, or doing the final review of a particularly important draft. Then use `texbuild page main.tex 3` for the relevant page. For garbled math, check the source.
- **Deliver.** Retain editable source and the checked PDF. If a build fails, distinguish the previous PDF from the current revision.

Consult only as needed: [commands](references/commands.md), [diagnostics](references/diagnostics.md), [visual review](references/visual.md).
