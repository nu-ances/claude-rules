#!/usr/bin/env python3
"""Bloc commun des CLAUDE.md du groupe Nuances : contrôle et mise à jour d'un fichier.

Source de vérité : common.md, à côté de ce script. Seul le bloc entre marqueurs est lu ou réécrit,
le contenu propre à chaque repo est préservé. Le marqueur de début est reconnu par son préfixe :
son texte peut changer sans casser les fichiers existants.

Usage :
    sync-claude-md.py --check-one <fichier>   # contrôle (CI) : code 1 si le bloc diffère
    sync-claude-md.py --write <fichier>       # met à jour le bloc de ce fichier, et de lui seul

Tout autre appel est refusé (code 2) sans rien écrire. Le fichier est un chemin exact, existant.
"""
import re
import sys
from pathlib import Path

START = "<!-- COMMON:START — bloc généré, NE PAS ÉDITER (source : nu-ances/core-agent-rules) -->"
END = "<!-- COMMON:END -->"
# Un bloc ne contient jamais un autre début : un marqueur cité dans la prose n'englobe rien.
BLOC = re.compile(r"<!-- COMMON:START\b[^\n]*?-->((?:(?!<!-- COMMON:START).)*?)" + re.escape(END), re.DOTALL)
COMMON_FILE = Path(__file__).resolve().parent / "common.md"


def main() -> int:
    args = sys.argv[1:]
    if args in (["-h"], ["--help"]):
        print(__doc__)
        return 0
    if len(args) != 2 or args[0] not in ("--check-one", "--write"):
        print(f"Appel refusé, rien n'est écrit : {' '.join(args)}\n{__doc__}", file=sys.stderr)
        return 2
    mode, fichier = args[0], Path(args[1])
    if not fichier.is_file():
        print(f"✗ {fichier} — ABSENT")
        return 1
    if b"\r\n" in fichier.read_bytes():
        print(f"✗ {fichier} — fins de ligne Windows, à convertir d'abord ; rien n'est écrit")
        return 1
    texte = fichier.read_text(encoding="utf-8")
    blocs = BLOC.findall(texte)
    if len(blocs) != 1:
        print(f"✗ {fichier} — {len(blocs)} bloc COMMON trouvé, 1 attendu ; rien n'est écrit")
        return 1
    commun = COMMON_FILE.read_text(encoding="utf-8").strip()

    if mode == "--check-one":
        if blocs[0].strip() != commun:
            print(f"✗ {fichier} — bloc commun DÉRIVÉ (lancer sync-claude-md.py --write {fichier})")
            return 1
        print(f"✓ {fichier}")
        return 0

    nouveau = BLOC.sub(lambda _: f"{START}\n{commun}\n{END}", texte)
    if nouveau == texte:
        print(f"= {fichier} — inchangé")
    else:
        fichier.write_text(nouveau, encoding="utf-8")
        print(f"~ {fichier} — mis à jour")
    return 0


if __name__ == "__main__":
    sys.exit(main())
