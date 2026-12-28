# Module 2 – Safety (Physics)

## Objectif
Lire les mesures d'accéléromètre du fichier CSV et détecter les freinages violents.

## Règle de détection
- On analyse uniquement `acc_y` (axe longitudinal).
- Un freinage violent est détecté si `acc_y < -2.5 m/s²`.
- Les valeurs supérieures ou égales à -2.5 m/s² ne sont pas retenues.

## Contenu
- `src/safety-physics.py` : le programme Python.
- `data/accelerometer_data.csv` : les données d'exemple.
- `output/daily_score.json` : le résultat produit par le programme.

## Lancer le projet
Aucune bibliothèque externe n'est nécessaire. Python 3 suffit.

Depuis la racine, lancer :

```bash
python3 src/safety-physics.py
```

Le programme lit le CSV, détecte les freinages, puis crée/met à jour
`output/daily_score.json`.

## Résultat attendu avec les données fournies
Un seul freinage violent doit être détecté d'après le jeu de données : `acc_y = -3.45 m/s²`.

