"""Exercise the installed TeX engines, bibliography programs and Poppler in disposable projects."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


TOOL = Path(__file__).resolve().parents[1] / "scripts" / "texbuild"


def article(body, preamble=""):
    return "\\documentclass{article}\n" + preamble + "\n\\begin{document}\n" + body + "\n\\end{document}\n"


class Production(unittest.TestCase):
    def setUp(self):
        project = tempfile.TemporaryDirectory()
        self.addCleanup(project.cleanup)
        self.root = Path(project.name) / "my documents"
        self.root.mkdir()
        self.env = {**os.environ, "XDG_CACHE_HOME": str(self.root.parent / "cache")}
        self.source = self.root / "main.tex"
        self.pdf = self.source.with_suffix(".pdf")

    def cli(self, *args, code=0):
        result = subprocess.run([TOOL, *args], cwd=self.root, env=self.env, text=True,
                                capture_output=True, timeout=100)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, code, output[:1000])
        self.assertLessEqual(len(output.splitlines()), 5, output[:1000])
        self.assertLessEqual(len(output), 1000)
        return output.strip()

    def test_templates(self):
        for kind in ("article", "beamer"):
            with self.subTest(template=kind):
                src = self.root / (kind + " sample.tex")
                self.cli("new", src, "--template", kind)
                self.assertIn("published", self.cli("build", src))
                self.assertTrue(src.with_suffix(".pdf").read_bytes().startswith(b"%PDF-"))
        self.cli("new", self.source, "--template", src)
        self.cli("new", self.source, code=2)
        self.assertEqual(self.source.read_bytes(), src.read_bytes())

    def test_incremental_mirror_and_recovery(self):
        self.source.write_text(article(r"\input{part}\IfFileExists{extra.tex}{\input{extra}}{}"))
        part = self.root / "part.tex"
        part.write_text("Old text.")
        initial = part.stat()
        self.cli("check", self.source)
        folder = Path(self.cli("dir", self.source))
        self.assertIn("0 TeX passes", self.cli("build", self.source))
        self.assertNotIn("Run number", (folder / "console.log").read_text())
        part.write_text("New text.")
        os.utime(part, ns=(initial.st_atime_ns, initial.st_mtime_ns))
        self.assertIn("incremental", self.cli("build", self.source))
        self.cli("find", self.pdf, "New text")
        extra = self.root / "extra.tex"
        extra.write_text("Extra.")
        self.cli("build", self.source)
        self.cli("find", self.pdf, "Extra")
        extra.unlink()
        self.cli("build", self.source)
        self.cli("find", self.pdf, "Extra", code=1)
        saved = self.pdf.read_bytes()
        part.unlink()
        self.cli("build", self.source, code=1)
        self.assertEqual(self.pdf.read_bytes(), saved)
        self.cli("pages", self.source, code=2)
        part.write_text("Recovered.")
        self.cli("build", self.source)
        self.cli("find", self.pdf, "Recovered")
        (folder / "work/main.pdf").write_bytes(saved)
        self.cli("build", self.source)
        self.cli("find", self.pdf, "Recovered")
        self.assertNotIn("0 TeX passes", self.cli("check", self.source, "--clean"))

    def test_text_page_boundaries(self):
        self.source.write_text(article(r"Opening\\Middle\\Ending\newpage Second\newpage Final"))
        self.cli("build", self.source)
        preview = self.cli("pages", self.source, "-n", "1", "first", "last")
        self.assertIn("Opening / … / Ending", preview)
        self.assertIn("p. 3/3: Final", preview)
        self.assertNotIn("Second", preview)
        self.assertIn("Second", self.cli("pages", self.pdf, "2-last"))
        self.cli("pages", self.pdf, "4", code=2)
        self.assertEqual(self.cli("page", self.pdf, "3"), self.cli("page", self.pdf, "last"))

    def test_unicode_engines_and_nested_project(self):
        book = self.root / "book"
        book.mkdir()
        part = book / "part.tex"
        part.write_text("% !TeX root = master.tex\n\\input{../metadata.tex}\n")
        (self.root / "metadata.tex").write_text("Café au lait.\n")
        source = article(r"\input{part.tex}", r"\usepackage{fontspec}")
        main = book / "master.tex"
        main.write_text("% !TeX TS-program = xelatex\n" + source)
        self.assertIn("xelatex", self.cli("check", part, "--root", "."))
        self.assertFalse(main.with_suffix(".pdf").exists())
        self.assertIn("p. 1:", self.cli("find", main, "CAFÉ  au lait"))
        main.write_text(source)
        self.assertIn("lualatex", self.cli("build", part, "--root", ".", "-o", "out/book.pdf"))
        self.assertIn("p. 1:", self.cli("find", "out/book.pdf", "café"))

    def test_bibtex_clean_and_supplied_bbl(self):
        self.source.write_text(article(r"See \cite{ref}.\bibliographystyle{plain}\bibliography{refs}"))
        stale = self.root / "main.bbl"
        stale.write_text(r"\errmessage{Old bbl loaded}")
        bib = self.root / "refs.bib"
        bib.write_text("@book{ref, author={Ann Smith}, title={New book}, year={2026}, publisher={Press}}\n")
        self.cli("build", self.source)
        self.assertIn("New book", self.cli("find", self.pdf, "new book"))
        bib.write_text(bib.read_text().replace("New book", "Old book"))
        self.cli("build", self.source)
        self.cli("find", self.pdf, "Old book")
        self.assertIn("Old bbl", stale.read_text())
        bib.unlink()
        stale.write_text(r"\begin{thebibliography}{1}\bibitem{ref}Supplied entry.\end{thebibliography}")
        self.cli("build", self.source, "--keep-bbl")
        self.assertIn("Supplied entry", self.cli("find", self.pdf, "supplied entry"))

    def test_biber_and_failed_publication(self):
        preamble = r"\usepackage[backend=biber]{biblatex}\addbibresource{refs.bib}"
        (self.root / "refs.bib").write_text(
            "@book{ref, author={Ann Smith}, title={Real book}, year={2026}, publisher={Press}}\n")
        self.source.write_text(article(r"See \cite{ref}.\printbibliography", preamble))
        self.cli("build", self.source)
        folder = Path(self.cli("dir", self.source))
        self.assertIn("Biber", (folder / "bibliography.blg").read_text())
        self.assertIn("0 TeX passes", self.cli("check", self.source))
        bib = self.root / "refs.bib"
        bib.write_text(bib.read_text().replace("Real book", "True book"))
        self.cli("build", self.source)
        self.cli("find", self.pdf, "True book")
        saved = self.pdf.read_bytes()
        self.source.write_text(article(r"See \cite{unknown}.\printbibliography", preamble))
        self.cli("build", self.source, code=1)
        self.assertIn("unknown", (folder / "result.json").read_text())
        self.assertEqual(self.pdf.read_bytes(), saved)

    def test_layout_only_change_and_evidence(self):
        self.source.write_text(article(r"\textcolor{red}{Identical words.}", r"\usepackage{xcolor}"))
        self.cli("build", self.source)
        saved = self.pdf.read_bytes()
        self.source.write_text(self.source.read_text().replace("{red}", "{blue}"))
        self.assertIn("candidate only", self.cli("check", self.source))
        self.assertEqual(saved, self.pdf.read_bytes())
        folder = Path(self.cli("dir", self.source))
        audit = (folder / "result.json").read_bytes()
        self.cli("diff", self.pdf, self.source, "--visual")
        diff = json.loads((folder / "diff.json").read_text())["details"]
        self.assertEqual(diff["text_changed"], [])
        self.assertEqual(diff["visual_changed_96dpi"], [1])
        self.assertEqual(audit, (folder / "result.json").read_bytes())
        image = Path(self.cli("page", self.source, "1"))
        self.assertTrue(image.read_bytes().startswith(b"\x89PNG"))
        self.cli("page", self.source, "2", code=2)

    def test_diagnostics_and_external_pdf(self):
        self.source.write_text(article(" ".join(r"\ref{lost-%d}" % i for i in range(24))))
        self.cli("build", self.source, code=1)
        folder = Path(self.cli("dir", self.source))
        self.assertGreater(len(json.loads((folder / "result.json").read_text())["issues"]), 20)
        self.cli("check", folder / "candidate.pdf", "--log", folder / "final.log", code=1)
        self.source.write_text(article(r"\noindent\rule{2\linewidth}{1pt}Text."))
        self.assertIn("Overfull", self.cli("build", self.source, code=3))
        self.source.write_text(article(r"\UndefinedControlSequence"))
        self.assertIn("main.tex:4:", self.cli("build", self.source, code=1))
        self.assertFalse(self.pdf.exists())
        self.assertFalse((folder / "candidate.pdf").exists())
        self.pdf.write_bytes(b"damaged file")
        self.assertIn("pdfinfo", self.cli("check", self.pdf, code=1))


if __name__ == "__main__":
    unittest.main()
