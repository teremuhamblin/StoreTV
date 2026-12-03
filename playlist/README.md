# playlist/

Dossier contenant la liste de chaînes de **StoreTV v1.0**.

## Contenu

| Fichier | Rôle |
|---|---|
| `storetv.m3u` | Liste finale vérifiée, à charger dans VLC |
| `sources.md` | Origine et vérification de chaque chaîne |
| `README.md` | Ce document |

## Utilisation sur Android (Samsung)

1. Installer VLC for Android depuis le Play Store (voir `../app/README.md`).
2. Ouvrir VLC > **Plus** > **Flux réseau**.
3. Coller l'URL Raw :
   `https://raw.githubusercontent.com/<utilisateur>/StoreTV/main/playlist/storetv.m3u`
4. Valider et choisir une chaîne.

## Format de storetv.m3u

```
#EXTM3U
#EXTINF:-1 tvg-id="" tvg-logo="" group-title="Info",Nom de la chaîne
https://url-officielle-du-flux.m3u8
```

- Une chaîne = une ligne `#EXTINF` + une ligne URL.
- Groupes : `Info`, `Généraliste`, `Régional`, `Jeunesse`, `Culture`, `Musique`.
- `https` de préférence.

## Règles

- Uniquement des flux officiels, publics et légaux, publiés par les diffuseurs.
- Aucun identifiant, mot de passe ou jeton dans les URL.
- Aucune chaîne payante sans autorisation (Canal+, beIN, RMC Sport, etc.).
- Chaque ajout est documenté dans `sources.md` avec la date de vérification.

## Mise à jour

```
python scripts/build_playlist.py <URL_liste_France>
```

Le script filtre les chaînes exclues et supprime les liens morts. Vérifiez ensuite les droits manuellement.

## Licence

La licence du dépôt couvre uniquement cette compilation. Les flux appartiennent à leurs diffuseurs.
