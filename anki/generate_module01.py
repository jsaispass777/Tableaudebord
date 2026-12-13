import genanki, random

MODEL = genanki.Model(
    1607392319 + 11,
    'Tox-IA Basique',
    fields=[{'name': 'Recto'}, {'name': 'Verso'}, {'name': 'Lien produit'}],
    templates=[{
        'name': 'Carte 1',
        'qfmt': '<div class="q">{{Recto}}</div>',
        'afmt': '{{FrontSide}}<hr id="answer"><div class="a">{{Verso}}</div>'
                '{{#Lien produit}}<div class="p"><b>→ Pour ton outil :</b> {{Lien produit}}</div>{{/Lien produit}}',
    }],
    css="""
.card { font-family: -apple-system, Helvetica, sans-serif; font-size: 19px;
        text-align: left; color: #1a1a1a; background: #fcfcfa; padding: 18px; line-height: 1.5; }
.q { font-weight: 600; }
.a { margin-top: 6px; }
.p { margin-top: 16px; padding: 10px 12px; background: #eef4ff;
     border-left: 3px solid #3b6fd4; font-size: 16px; border-radius: 3px; }
code { background: #eee; padding: 1px 5px; border-radius: 3px; font-size: 0.9em; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 14px 0; }
""")

cards = [
 ("Qu'encode exactement une chaîne <b>SMILES</b> ?",
  "La <b>topologie 2D</b> du graphe moléculaire : atomes, liaisons, aromaticité, charges, stéréochimie. "
  "Pas de coordonnées 3D, pas de conformation.",
  "C'est l'input de ton API. Toute l'info 3D (pharmacophore, docking) doit être <i>re-générée</i> en aval."),
 ("Pourquoi <code>c1ccccc1</code> et <code>C1=CC=CC=C1</code> posent-ils problème ?",
  "Même molécule (benzène), deux écritures. Sans <b>canonicalisation</b>, un modèle voit deux entrées différentes "
  "et ton cache/dédoublonnage échoue.",
  "Étape 1 du pipeline : RDKit <code>MolToSmiles(canonical=True)</code> + standardisation (sels, tautomères, charges)."),
 ("Fingerprint <b>ECFP4</b> : que représente le « 4 » ?",
  "Le <b>diamètre</b> du voisinage atomique capturé (rayon 2 liaisons). Chaque atome est hashé avec son environnement "
  "jusqu'à 2 liaisons, puis replié dans un vecteur binaire (typiquement 2048 bits).",
  "Baseline solide : ECFP4 + Random Forest. Rapide, reproductible, et sert de garde-fou face aux GNN."),
 ("Quelle est la limite majeure des fingerprints hashés pour l'<b>explicabilité</b> ?",
  "Les <b>collisions</b> : plusieurs sous-structures différentes tombent sur le même bit. On ne peut donc pas "
  "remonter de façon certaine d'un bit important vers un motif chimique unique.",
  "Si tu promets « on explique le mécanisme », les fingerprints non-hashés (MACCS, descripteurs) ou les GNN "
  "avec attention sont plus défendables devant un toxicologue."),
 ("Qu'est-ce que le <b>domaine d'applicabilité</b> (AD) d'un modèle QSAR ?",
  "La région de l'espace chimique où le modèle a vu assez d'exemples pour que sa prédiction soit fiable. "
  "Mesuré par similarité (Tanimoto) aux molécules d'entraînement, ou par la variance des prédictions.",
  "<b>Fonctionnalité produit obligatoire</b> : un score de confiance + un drapeau « hors domaine ». "
  "C'est aussi une exigence OECD et un argument commercial fort."),
 ("Les 5 principes OECD de validation d'un modèle QSAR",
  "1. Endpoint défini<br>2. Algorithme non ambigu<br>3. Domaine d'applicabilité défini<br>"
  "4. Mesures de performance (goodness-of-fit, robustesse, prédictivité)<br>5. Interprétation mécanistique si possible",
  "C'est littéralement la checklist de ta documentation produit. Chaque modèle doit avoir sa « QMRF » "
  "si tu vises un usage réglementaire (ICH M7, REACH)."),
 ("Pourquoi le <b>split aléatoire</b> train/test est-il trompeur en chimie ?",
  "Les jeux de données contiennent des <b>séries d'analogues</b> : un analogue proche se retrouve des deux côtés "
  "et le modèle « mémorise » la série. Performance gonflée.",
  "Utilise un <b>scaffold split</b> (Murcko) ou un split temporel. Les chiffres que tu annonceras en démo "
  "doivent venir de là, sinon ton client reproduira l'écart sur ses molécules propriétaires."),
 ("Coefficient de <b>Tanimoto</b> : définition et seuil usuel",
  "Tanimoto = |A∩B| / |A∪B| sur deux fingerprints binaires. Varie de 0 à 1. "
  "Seuil ≈ <b>0,85</b> (sur ECFP4) souvent cité comme « probablement même activité » — mais la règle est fragile.",
  "Sert pour : le domaine d'applicabilité, le read-across, et la recherche d'analogues « regarde, voici 5 molécules "
  "connues proches de la tienne ». C'est un bon tueur de boîte noire."),
 ("Qu'est-ce qu'un <b>activity cliff</b> ?",
  "Deux molécules très similaires structurellement mais d'activité/toxicité très différente. "
  "Casse l'hypothèse de base du QSAR (similaire → similaire).",
  "C'est l'angle mort de ton modèle et la source n°1 de perte de crédibilité. À documenter honnêtement : "
  "mieux vaut un « confiance faible » qu'une fausse certitude."),
 ("Trois bases de données publiques clés pour la toxicité",
  "<b>Tox21</b> (~10k molécules, 12 essais nucléaires/stress), <b>ToxCast</b> (EPA, centaines d'essais in vitro), "
  "<b>ChEMBL</b> (bioactivité générale). Plus : Ames (Hansen), hERG (ChEMBL/Karim), DILIrank (FDA).",
  "Ce sont tes données d'entraînement de départ — et la raison pour laquelle tes premiers endpoints seront "
  "Ames, hERG et hépatotox : ce sont ceux qui ont assez de données publiques."),
 ("Pourquoi une molécule ne peut-elle pas être « toxique » dans l'absolu ?",
  "La toxicité est <b>endpoint-spécifique</b> et <b>dose-dépendante</b> : mutagénicité, cardiotox, hépatotox "
  "ne partagent ni mécanisme ni seuil. Il n'existe pas un score unique.",
  "Conséquence produit : jamais un « score de toxicité » global en sortie. Un panel d'endpoints, "
  "chacun avec son modèle, sa performance et son domaine d'applicabilité."),
 ("Que signifie <b>InChIKey</b> et à quoi sert-il ?",
  "Hash de 27 caractères dérivé de l'InChI, identifiant canonique d'une structure. "
  "Le 1er bloc = squelette, le 2e = stéréo/protonation, le 3e = charge.",
  "C'est ta <b>clé primaire</b> en base : dédoublonnage des molécules, cache des prédictions, "
  "jointure avec les bases publiques. Plus robuste qu'un SMILES comme identifiant."),
]

deck = genanki.Deck(2059400110 + 7, 'Toxicité IA::01 — Chimie computationnelle')
for r, v, p in cards:
    deck.add_note(genanki.Note(model=MODEL, fields=[r, v, p], tags=['module01', 'chimie-computationnelle']))

genanki.Package(deck).write_to_file('Module01_Chimie_computationnelle.apkg')
print("OK —", len(cards), "cartes")
