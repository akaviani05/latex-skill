# LaTeX skill

[Agent instructions](SKILL.md) and `texbuild` for quiet LaTeX builds, PDF checks and page inspection. Includes article and Beamer templates.

Use the [combined TCS and LaTeX installer](https://github.com/akaviani05/tcs-skill#install-or-update) for both skills and their system dependencies. For private repositories with GitHub CLI access:

```bash
gh api -H 'Accept: application/vnd.github.raw+json' 'repos/akaviani05/tcs-skill/contents/install.sh?ref=main' | bash
```

For LaTeX alone, clone this repository into `~/.agents/skills/latex` and symlink `scripts/texbuild` into `~/.local/bin` on your PATH. Requires Python 3.10+ on Linux, latexmk, a TeX engine and Poppler. Install Biber or BibTeX and fonts as needed by your document.

```bash
texbuild doctor
texbuild new main.tex
texbuild build main.tex
texbuild page main.pdf 1
```

See [commands](references/commands.md) for more examples. Run `python3 tests/test_texbuild.py` from this repository for integration tests.
