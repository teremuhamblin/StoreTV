# STRUCTURE.md — StoreTV v1.0

> Architecture complète du dépôt **StoreTV** : liste de chaînes M3U légales pour la France,
> lisible avec VLC sur smartphone Android (Samsung).

- **Version** : 1.0
- **Date** : 2026-12-03
- **Cible** : Android (Samsung) via VLC for Android (`org.videolan.vlc`)
- **Périmètre** : flux officiels, publics et légaux uniquement

---

## 1. Arborescence

```
StoreTV/
├── README.md
├── LICENSE
├── .gitignore
├── STRUCTURE.md
├── playlist/
│   ├── storetv.m3u
│   └── sources.md
├── scripts/
│   └── build_playlist.py
├── docs/
│   └── README.md
├── .github/
│   ├── CODE_OF_CONDUCT.md
│   ├── CONTRIBUTING.md
│   └── SECURITY.md
└── app/
    └── README.md
```

---

## 2. Détail des fichiers et dossiers

| Chemin | Type | Rôle | Contenu attendu |
|---|---|---|---|
| `README.md` | Fichier | Page d'accueil du dépôt | Présentation, démarrage rapide, URL Raw du M3U, avertissement légal, lien vers la licence |
| `LICENSE` | Fichier | Licence de la compilation M3U | MIT ou CC0 1.0. Couvre uniquement la liste, pas les flux (propriété des diffuseurs) |
| `.gitignore` | Fichier | Exclusions Git | `.DS_Store`, `Thumbs.db`, `.idea/`, `.vscode/`, `*.env`, `*.key`, `*.apk`, `*.aab`, `*.log`, `private/`, `*.private.m3u`, `__pycache__/` |
| `STRUCTURE.md` | Fichier | Ce document | Description de l'architecture |
| `playlist/` | Dossier | Données de la liste | Liste finale et traçabilité |
| `playlist/storetv.m3u` | Fichier | Liste finale vérifiée | En-tête `#EXTM3U`, puis une paire `#EXTINF` + URL par chaîne |
| `playlist/sources.md` | Fichier | Traçabilité des chaînes | Tableau : nom, lien officiel du diffuseur, URL du flux, date de vérification, statut |
| `scripts/` | Dossier | Outils de maintenance | Scripts d'automatisation |
| `scripts/build_playlist.py` | Fichier | Génère la liste | Télécharge la source France, exclut les chaînes payantes, teste les liens, écrit `storetv.m3u` |
| `docs/` | Dossier | Documentation | Guides utilisateur et technique |
| `docs/README.md` | Fichier | Index de la documentation | Format M3U, règles de contribution des liens, cadre légal, dépannage |
| `.github/` | Dossier | Fichiers de communauté GitHub | Règles de conduite, contribution, sécurité |
| `.github/CODE_OF_CONDUCT.md` | Fichier | Code de conduite | Basé sur le Contributor Covenant 2.1, contact de signalement |
| `.github/CONTRIBUTING.md` | Fichier | Guide de contribution | Fork, branche, source officielle obligatoire, test dans VLC, Pull Request |
| `.github/SECURITY.md` | Fichier | Politique de sécurité | Versions supportées, signalement privé via l'onglet Security |
| `app/` | Dossier | Application de lecture | Guide d'installation de VLC |
| `app/README.md` | Fichier | Installation de VLC | Étapes Play Store, package `org.videolan.vlc`, ajout de la liste M3U |

---

## 3. Flux de travail

```
Source publique (liste France)
        │
        ▼
scripts/build_playlist.py   → filtre + test des liens
        │
        ▼
playlist/storetv.m3u        → liste finale
        │
        ▼
URL Raw GitHub              → collée dans VLC (Android Samsung)
```

1. Récupérer l'URL de la liste France (voir `PLAYLISTS.md` du dépôt iptv-org).
2. Lancer `python scripts/build_playlist.py <URL_source>`.
3. Vérifier manuellement les droits et renseigner `playlist/sources.md`.
4. Valider (`git commit`) puis pousser sur `main`.
5. Sur le smartphone : VLC > Plus > Flux réseau > coller l'URL Raw.

URL Raw type :
`https://raw.githubusercontent.com/<utilisateur>/StoreTV/main/playlist/storetv.m3u`

---

## 4. Format de `storetv.m3u`

```
#EXTM3U
#EXTINF:-1 tvg-id="" tvg-logo="" group-title="Info",Nom de la chaîne
[https://url-officielle-du-flux.m3u8](https://url-officielle-du-flux.m3u8)
```

Règles :
- Une chaîne = une ligne `#EXTINF` suivie d'une ligne URL.
- Utiliser `https` quand c'est possible.
- Aucun identifiant, mot de passe ni jeton dans les URL.
- Groupes suggérés : `Info`, `Généraliste`, `Régional`, `Jeunesse`, `Culture`, `Musique`.

---

## 5. Format de `playlist/sources.md`

| Chaîne | Diffuseur | Page officielle | URL du flux | Vérifié le | Statut |
|---|---|---|---|---|---|
| Exemple | Exemple SA | https://exemple.fr | https://exemple.fr/live.m3u8 | 2026-12-03 | OK |

---

## 6. Règles de contenu

**Autorisé**
- Flux publiés par les diffuseurs eux-mêmes, en accès libre.
- Chaînes publiques et régionales gratuites.

**Interdit**
- Chaînes payantes (Canal+, beIN, RMC Sport, Ciné+, etc.) sans autorisation.
- Liens d'abonnement ou de revendeurs IPTV.
- Toute URL contenant des identifiants.

---

## 7. Feuille de route

| Version | Objectif |
|---|---|
| v1.0 | Structure de base, liste initiale vérifiée, guide VLC |
| v1.1 | GitHub Action hebdomadaire de test des liens |
| v1.2 | Logos et guide des programmes (EPG) |
| v2.0 | Groupes thématiques et documentation étendue |

---

## 8. Contacts et gouvernance

- **Mainteneur** : `<votre nom>`
- **Signalement sécurité** : onglet *Security > Report a vulnerability* ou `<votre-email>`
- **Retrait d'un lien** : ouvrir une issue avec la preuve d'être l'ayant droit
