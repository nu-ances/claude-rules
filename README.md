# core-agent-rules

**Source de vérité unique** des règles communes Claude pour tous les repos
`nu-ances`. Repo volontairement **non sensible et largement lisible** : la CI de
chaque repo doit pouvoir le récupérer pour vérifier l'absence de dérive.

> **Ce qui vit ici (et ce qui n'y vit pas).** Test en une phrase : « est-ce que
> ça doit être dans *tous* les repos *et* public ? » — Oui → ici ; non → dans
> [`nu-ances/core-doctrine`](https://github.com/nu-ances/core-doctrine). Donc `core-agent-rules` =
> bloc commun + machinerie (`sync-claude-md.py`, `ci-template/`), rien de plus ;
> toute la doctrine de profondeur (le pourquoi, le détail, les ADR) vit dans
> `core-doctrine` et le bloc commun la pointe par URL. Règle complète :
> [`principles/documentation-principles.md`](https://github.com/nu-ances/core-doctrine/blob/main/principles/documentation-principles.md#frontière-core-agent-rules--core-doctrine).

## Contenu

| Fichier | Rôle |
|---|---|
| `common.md` | Bloc commun canonique (politique de sécurité + conventions) |
| `sync-claude-md.py` | Contrôle ou met à jour le bloc d'**un** fichier désigné |
| `ci-template/claude-md-check.yml` | Workflow CI : vérifie la non-dérive du bloc commun (à copier dans chaque repo) |

## Fonctionnement

Chaque `CLAUDE.md` de repo contient un bloc délimité par des marqueurs
`COMMON:START` / `COMMON:END`. Le script n'écrit **que** ce bloc ; les règles
spécifiques de chaque repo, situées sous le bloc, sont préservées.

```bash
python3 sync-claude-md.py --check-one <fichier>   # contrôle : code 1 si le bloc diffère
python3 sync-claude-md.py --write <fichier>       # met à jour ce fichier, et lui seul
```

Le script ne cherche aucun repo et n'écrit jamais sans chemin exact. Un repo qui a aussi un
`AGENTS.md` avec le bloc le met à jour de la même façon.

**Version épinglée** : la CI de chaque repo récupère `core-agent-rules` à une étiquette (`ref: refs/tags/v2`).
Modifier `common.md` ne rougit donc aucun autre repo.

## Modifier une règle commune

1. Dans une même PR : éditer `common.md`, passer le `ref` de `ci-template/claude-md-check.yml` à
   l'étiquette suivante (ici aussi, dans « Version épinglée »), puis `python3 sync-claude-md.py --write CLAUDE.md`.
2. Fusionner, puis poser l'étiquette sur ce commit de `main`. Elle ne se déplace ni ne se supprime.
3. Lister les repos : `gh search code --owner nu-ances "nu-ances/core-agent-rules" --filename claude-md-check.yml`.
   Chercher aussi l'ancien nom, `nu-ances/claude-rules` : un repo resté en `v1` le cite encore.
4. Dans chacun, une PR : nouvelle étiquette dans `claude-md-check.yml`, bloc mis à jour dans
   `CLAUDE.md` et, s'il le porte, dans `AGENTS.md`. Un repo oublié reste vert à l'ancienne version :
   seule cette liste le montre.

> Ne **jamais** éditer le bloc commun directement dans un repo : la CI le
> signalerait comme dérive.
