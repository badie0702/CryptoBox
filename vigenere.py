import unicodedata

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def normaliser(texte):
    # majuscules et suppression des accents
    decompose = unicodedata.normalize("NFD", texte.upper())
    return "".join(c for c in decompose if not unicodedata.combining(c))


def vigenere(texte, cle, sens=1):
    # sens = 1 pour chiffrer, -1 pour déchiffrer
    cle = normaliser(cle)
    if not cle or any(c not in A for c in cle):
        raise ValueError("La clé doit contenir uniquement des lettres.")
    resultat = ""
    i = 0  # avance seulement sur les lettres
    for c in normaliser(texte):
        if c in A:
            k = A.index(cle[i % len(cle)])
            resultat += A[(A.index(c) + sens * k) % 26]
            i += 1
        else:
            resultat += c
    return resultat


def casser(texte, longueur):
    # la lettre la plus fréquente de chaque colonne est un E chiffré
    lettres = [c for c in normaliser(texte) if c in A]
    if longueur < 1 or len(lettres) < longueur:
        raise ValueError("Texte trop court ou longueur invalide.")
    cle = ""
    for n in range(longueur):
        colonne = lettres[n::longueur]
        frequente = max(A, key=colonne.count)
        cle += A[(A.index(frequente) - A.index("E")) % 26]
    return cle


def lire_fichier(nom):
    with open(nom, encoding="utf-8-sig") as f:
        return f.read()


def menu():
    while True:
        print("\n=== CryptoBox : Vigenère ===")
        print("1. Chiffrer\n2. Déchiffrer\n3. Casser (longueur connue)")
        print("4. Casser (longueur inconnue, 2 à 10)\n0. Quitter")
        choix = input("Choix : ").strip()
        try:
            if choix == "0":
                break
            elif choix in ("1", "2"):
                texte = input("Texte : ")
                cle = input("Clé : ").strip()
                print("Résultat :", vigenere(texte, cle, 1 if choix == "1" else -1))
            elif choix == "3":
                texte = lire_fichier(input("Fichier : ").strip())
                cle = casser(texte, int(input("Longueur de la clé : ")))
                print("Clé trouvée :", cle)
                print(vigenere(texte, cle, -1)[:300])
            elif choix == "4":
                texte = lire_fichier(input("Fichier : ").strip())
                for longueur in range(2, 11):
                    cle = casser(texte, longueur)
                    print(f"\nL = {longueur}, clé = {cle}")
                    print(vigenere(texte, cle, -1)[:150])
        except (ValueError, OSError) as erreur:
            print("Erreur :", erreur)


if __name__ == "__main__":
    menu()