<!-- COMMON:START — bloc généré, NE PAS ÉDITER (source : nu-ances/core-agent-rules) -->
# Règles communes — groupe Nuances

> Bloc commun à **tous** les repos `nu-ances`. Source de vérité unique :
> `nu-ances/core-agent-rules` (`common.md`). Propagé dans chaque `CLAUDE.md`
> par `sync-claude-md.py`, à une version épinglée. **Ne pas éditer ce bloc dans un
> repo** : il se modifie à la source, puis se diffuse par une nouvelle version.

## ⛔ Politique de sécurité — application obligatoire

Avant **tout** plan ou **toute** modification touchant infrastructure, code,
IAM, secrets ou accès :

1. **Conformité obligatoire** — toute proposition applique la politique de
   sécurité du groupe. Les contrôles non négociables ci-dessous ne se
   contournent pas.
2. **Déclaration systématique** — chaque plan/modification indique
   explicitement s'il est ✅ **CONFORME** ou ⚠️ **NON CONFORME**, même quand
   tout est conforme.
3. **Validation explicite avant dérogation** — toute modification qui n'adhère
   pas pleinement à la politique est **bloquée** jusqu'à accord explicite de
   l'utilisateur (préciser le contrôle dérogé, le motif, le risque).
4. **Admin override = validation implicite.** Quand l'utilisateur est **admin de
   l'org** et demande explicitement une action, son statut d'admin **vaut accord** :
   un merge `--admin` qui passe outre une *required review* de branch protection
   (irréalisable en équipe solo, où l'on ne peut s'auto-approuver) n'est **pas**
   une dérogation à reconfirmer au cas par cas. Ceci ne concerne **que** ce gate
   de processus et ne lève **aucun** des contrôles non négociables ci-dessous,
   qui restent absolus (y compris pour un admin).
5. **Un agent ne suspend, ne contourne ni n'affaiblit jamais un contrôle** :
   protection de branche, règle de repo, vérification requise. Bloqué, il
   s'arrête et le signale, même avec l'accord du point 3 : ce geste revient à
   un admin. Seule exception, le point 4 : la relecture manquante d'une PR que
   l'admin a désignée, toutes les vérifications requises étant vertes.

### Contrôles non négociables (autoportants)

- **Aucun secret dans git** — clés API, private keys, tokens, mots de passe.
- **Aucune clé JSON de service account** — WIF ou impersonation uniquement
  (garanti par l'org policy `iam.disableServiceAccountKeyCreation`).
- **Aucun rôle IAM accordé à un individu** — uniquement via groupes Workspace.
- **Ressources confinées en UE** (`gcp.resourceLocations`).
- **Toute ressource GCP existe dans `infra-gcp`** (Terraform) — pas de
  création manuelle non importée.

Référence complète : [`security/README.md`](https://github.com/nu-ances/core-doctrine/blob/main/security/README.md).

## Conventions de travail

- Le français est la langue de travail du groupe.
- Commits/PRs : ne jamais committer ni pousser sans demande explicite.
- Citer un autre repo par son nom, `nu-ances/<repo>`, jamais par un chemin local.
  Sur un poste, le chercher en `${NUANCES_HOME:-$HOME/nuances-ops}/<domaine>/<repo>`,
  où le domaine est ce qui précède le premier tiret du nom ; si ce dossier n'existe
  pas, le chercher par son nom sous cette même racine.
- Trouver un repo, y ranger un travail ou en demander un :
  [`core-home`](https://github.com/nu-ances/core-home/blob/main/ORIENTATION.md).
- En cas de doute sur la conformité : exécuter les audits indexés dans
  [`security/README.md`](https://github.com/nu-ances/core-doctrine/blob/main/security/README.md).
<!-- COMMON:END -->

## Règles spécifiques à ce repo (`core-agent-rules`)

- **Source de vérité** des règles communes. Pour modifier une règle commune :
  suivre « Modifier une règle commune » du `README.md`.
- Le bloc commun ci-dessus est **lui-même généré** (auto-référence) — ne pas
  l'éditer directement.
- Repo volontairement **non sensible** : son contenu doit rester sûr à diffuser
  largement (la CI de chaque repo le lit).

