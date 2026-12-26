# CryptoBox

## Lancer l'outil
Il faut Python 3.
- `python cryptobox.py` : César, substitution, transposition
- `python vigenere.py` : Vigenère et casseur

## Comment les algorithmes sont codés
- César : chaque lettre est décalée de k positions (modulo 26).
- Force brute : on essaie les 25 clés.
- Substitution : chaque lettre est remplacée par celle de même rang dans la clé.
- Transposition : le message est écrit en lignes sous le mot-clé, puis lu
  colonne par colonne dans l'ordre alphabétique des lettres.
- Vigenère : chaque lettre est décalée selon la lettre de clé. La clé n'avance
  que sur les lettres. Majuscules, accents retirés, le reste est recopié.

## Casseur de Vigenère
1. On garde seulement les lettres.
2. On les répartit en L colonnes : chaque colonne est un César.
3. La lettre la plus fréquente de chaque colonne est supposée être un E.
4. Décalage = cette lettre - E, ce qui donne une lettre de la clé.

Longueur inconnue : on essaie L de 2 à 10 et on garde la plus petite
qui donne un texte lisible.

<img width="819" height="154" alt="image" src="https://github.com/user-attachments/assets/ef81ba0b-7e49-4ab5-8ed5-c3fe45570a0c" />

<img width="810" height="421" alt="image" src="https://github.com/user-attachments/assets/4ab137e1-7069-4d83-9ce7-fc8730672223" />

<img width="706" height="283" alt="image" src="https://github.com/user-attachments/assets/4701e8f9-19d8-4748-9f8c-d40b8142b0e3" />


## TP 3 : RSA et SHA-256
Lancer : `python rsa_sha.py`
- Clés : n = p*q, phi = (p-1)*(q-1), d trouvé en essayant 1, 2, 3...
- puissance_mod : on multiplie e fois en réduisant modulo n.
- Casse : on cherche le plus petit diviseur de n pour obtenir p et q.
- SHA-256 : avec hashlib (texte, fichier, comparaison de deux fichiers).
- Mot de passe : on essaie de AAAA à ZZZZ et on compare les empreintes.
<img width="332" height="216" alt="image" src="https://github.com/user-attachments/assets/39c22888-f13e-4078-bd83-c5195a49d9c3" />
<img width="1150" height="817" alt="image" src="https://github.com/user-attachments/assets/16b68227-fe5e-4e2b-9c61-617a68b28940" />

## TP 4 : L'interro a fuité
Lancer : `python enquete.py` (avec OpenCV). Le programme compare trace.png
à chaque empreinte du dossier suspects, puis déchiffre le message.

Seuil utilisé : 0,60. Coupable : TAMARIN (score 0,787).

### Le piège : le faux jumeau
CERISIER arrive deuxième avec 0,473. Il peut sembler proche de la trace,
mais son score reste sous le seuil de 0,60 : ce n'est pas le même doigt.
Seul TAMARIN dépasse le seuil.

### Empreinte annotée (zone où la trace a été prise)
![Coupable](coupable_annote.png)

### Tous les scores
0.317  suspects\ACACIA.png
0.324  suspects\AMANDE.png
0.353  suspects\ANIS.png
0.314  suspects\BAMBOU.png
0.364  suspects\BASILIC.png
0.290  suspects\BOULEAU.png
0.247  suspects\CANNELLE.png
0.473  suspects\CERISIER.png
0.359  suspects\CHENE.png
0.351  suspects\CITRON.png
0.301  suspects\CORIANDRE.png
0.268  suspects\COTON.png
0.256  suspects\CUMIN.png
0.237  suspects\CYPRES.png
0.302  suspects\EBENE.png
0.357  suspects\ERABLE.png
0.336  suspects\FIGUIER.png
0.276  suspects\FRAMBOISE.png
0.372  suspects\FUSAIN.png
0.299  suspects\GINGEMBRE.png
0.245  suspects\GLYCINE.png
0.313  suspects\HETRE.png
0.326  suspects\JASMIN.png
0.283  suspects\LAVANDE.png
0.266  suspects\LILAS.png
0.316  suspects\MELEZE.png
0.408  suspects\MENTHE.png
0.245  suspects\MIMOSA.png
0.403  suspects\MUSCADE.png
0.263  suspects\MYRTILLE.png
0.261  suspects\NOISETTE.png
0.285  suspects\NOYER.png
0.267  suspects\OLIVIER.png
0.244  suspects\ORANGER.png
0.440  suspects\ORCHIDEE.png
0.275  suspects\PECHER.png
0.225  suspects\PEUPLIER.png
0.285  suspects\PIMENT.png
0.313  suspects\PIVOINE.png
0.346  suspects\PLATANE.png
0.289  suspects\POIVRIER.png
0.258  suspects\ROMARIN.png
0.346  suspects\SAFRAN.png
0.345  suspects\SAPIN.png
0.358  suspects\SEQUOIA.png
0.787  suspects\TAMARIN.png
0.232  suspects\TILLEUL.png
0.312  suspects\TULIPE.png
0.305  suspects\VANILLE.png

Les 3 meilleurs :
0.787  suspects\TAMARIN.png
0.473  suspects\CERISIER.png
0.440  suspects\ORCHIDEE.png
<img width="679" height="549" alt="image" src="https://github.com/user-attachments/assets/bf83cb52-e8a3-4129-8fa2-b54d20d76cee" />



