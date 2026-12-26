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


