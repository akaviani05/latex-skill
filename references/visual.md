# Visual review

Follow the document’s style and venue requirements. For ordinary prose edits, check the changed text. Render pages when revising figures, slides or complex displays, investigating layout warnings, or reviewing appearance.

`texbuild page main.pdf 3` renders physical page 3. Open the returned PNG. Use `main.tex` for the latest candidate. To locate changes in graphics or typography, use `texbuild diff main.pdf main.tex --visual`.

## What to look for

- **Pages:** Check the reading order, heading hierarchy, spacing and page breaks. Look for stranded headings, clipped content and misplaced floats. Prefer adjusting the content or structure over forcing breaks or adding negative space.
- **Figures:** Inspect at final size. Verify labels, arrows, units, scales and legends against the text. Keep small details readable and distinguish data series by more than color. Place `\label` after `\caption`.
- **Tables:** Align comparable values, state units and distinguish missing data from zero. Wrap long entries or split wide tables before reducing the type size. Use `\linewidth` for the available width inside columns and minipages.
- **Equations:** Break long expressions at meaningful mathematical boundaries. Check alignment, delimiters, scripts, symbol shapes and equation numbers. PDF text extraction can misrepresent notation.
- **Slides:** Give each frame a clear point. Split dense material rather than shrinking it. Check overlay states for jumps and overlapping content; each state occupies a separate PDF page. Use `[fragile]` for verbatim material.
