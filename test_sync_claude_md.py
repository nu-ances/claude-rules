"""Tests de sync-claude-md.py, lancés par la CI : python3 test_sync_claude_md.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ICI = Path(__file__).resolve().parent
COMMUN = (ICI / "common.md").read_text(encoding="utf-8").strip()
BLOC = f"<!-- COMMON:START — texte libre -->\n{COMMUN}\n<!-- COMMON:END -->"


class Sync(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.f = Path(self.tmp.name) / "CLAUDE.md"

    def lancer(self, texte, *args):
        """Écrit le texte, lance le script, rend (code, texte ensuite)."""
        self.f.write_bytes(texte.encode("utf-8"))
        r = subprocess.run([sys.executable, ICI / "sync-claude-md.py", *args], cwd=self.tmp.name, capture_output=True)
        return r.returncode, self.f.read_bytes().decode("utf-8")

    def test_controle(self):
        self.assertEqual(self.lancer(BLOC, "--check-one", "CLAUDE.md")[0], 0)
        for faux in (BLOC.replace("français", "anglais"), BLOC.replace(COMMUN, ""), "sans bloc", BLOC + BLOC):
            self.assertEqual(self.lancer(faux, "--check-one", "CLAUDE.md")[0], 1)

    def test_ecriture_bornee_au_bloc(self):
        avant = "# Titre\nLe marqueur `<!-- COMMON:START -->` ouvre le bloc.\n\n"
        apres = "\n\n## Règles du repo\n"
        code, texte = self.lancer(avant + BLOC.replace("français", "anglais") + apres, "--write", "CLAUDE.md")
        self.assertEqual(code, 0)
        self.assertTrue(texte.startswith(avant) and texte.endswith(apres) and COMMUN in texte)
        self.assertEqual(self.lancer(texte, "--check-one", "CLAUDE.md")[0], 0)

    def test_refus_sans_ecriture(self):
        for texte in ("sans bloc", BLOC + BLOC, BLOC.replace("français", "anglais").replace("\n", "\r\n")):
            self.assertEqual(self.lancer(texte, "--write", "CLAUDE.md"), (1, texte))
        derive = BLOC.replace("français", "anglais")
        for args in ((), ("--write",), ("--write", "CLAUDE"), ("--write", "."), ("--check",), ("--write", "CLAUDE.md", "x")):
            code, texte = self.lancer(derive, *args)
            self.assertNotEqual(code, 0, args)
            self.assertEqual(texte, derive, args)


if __name__ == "__main__":
    unittest.main()
