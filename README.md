# LaTeX skill

Build and inspect articles and Beamer slides with `texbuild`.

## Install or update

Includes [TCS](https://github.com/akaviani05/tcs-skill) and dependencies on Ubuntu 22.04+ or Debian 12+.

```bash
curl -fsSL https://raw.githubusercontent.com/akaviani05/tcs-skill/main/install.sh | bash
```

Ensure `~/.local/bin` is on your `PATH`, then restart your agent.

## Usage

```bash
texbuild new main.tex
texbuild new slides.tex --template beamer
texbuild check main.tex   # Preview only
texbuild build main.tex   # Publish on PASS
texbuild find main.pdf "Introduction"
texbuild page main.pdf 1  # Render PNG
```

[Agent instructions](SKILL.md) · [Commands](references/commands.md) · [Troubleshooting](references/diagnostics.md)
