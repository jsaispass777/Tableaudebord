# Paquets Anki — Parcours Toxicité IA

Paquets de cartes générés pour le parcours d'apprentissage (modules 1 à 7).

## Contenu

| Fichier | Paquet Anki | Cartes |
|---|---|---|
| `Module01_Chimie_computationnelle.apkg` | `Toxicité IA::01 — Chimie computationnelle` | 12 |

## Modèle de carte

Trois champs : **Recto**, **Verso**, **Lien produit**.

Le champ « Lien produit » s'affiche dans un encadré bleu sous la réponse et
rattache chaque concept à une décision concrète pour l'outil de prédiction
(choix de pipeline, exigence réglementaire, argument commercial).

## Régénérer un paquet

```bash
pip install genanki
cd anki && python3 generate_module01.py
```

Les identifiants de paquet et de modèle sont **stables** : réimporter une
version enrichie met à jour les cartes existantes au lieu de les dupliquer,
et l'historique de révision est conservé.
