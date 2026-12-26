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
