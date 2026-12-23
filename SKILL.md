---
name: LaTeX
description: Write, build and troubleshoot LaTeX documents and slides.
---

Follow the user's brief and project or venue requirements. Find the master `.tex` and build recipe. Preserve existing style, notation, citations and file layout.

- **Start.** Use the prescribed template. Otherwise `texbuild new main.tex` creates an article; add `--template beamer` for slides. Use only supplied author information.
- **Edit.** Keep revisions focused. Use semantic structure, labels and cross-references. Check that edits preserve meaning.
- **Build.** Use the project's command or `texbuild build main.tex`. Only PASS replaces the PDF. `texbuild check main.tex` compiles without publishing; `texbuild check main.pdf` inspects an existing PDF.
- **Review.** Keep logs on disk. Check changed passages with `texbuild find main.pdf "phrase"`. For figures, slides or layout issues, run `texbuild page main.pdf 3` and open the PNG. Use `.tex` to inspect the candidate.
- **Deliver.** Retain editable source and the checked PDF. If a build fails, distinguish the previous PDF from the current revision.

Consult only as needed: [commands](references/commands.md), [diagnostics](references/diagnostics.md), [visual review](references/visual.md).
