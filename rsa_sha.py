import hashlib

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def puissance_mod(m, e, n):
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def fabriquer_cles(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)
    if n <= 25:
        raise ValueError("Il faut n > 25.")
    for i in range(2, e + 1):
        if e % i == 0 and phi % i == 0:
            raise ValueError("e n'est pas valide.")
    d = 1
    while (e * d) % phi != 1:
        d += 1
    return n, phi, d


def chiffrer_mot(mot, e, n):
    return [puissance_mod(A.index(c), e, n) for c in mot]


def dechiffrer_mot(nombres, d, n):
    return "".join(A[puissance_mod(c, d, n)] for c in nombres)


def casser_rsa(n, e):
    p = 2
    while n % p != 0:
        p += 1
    q = n // p
    _, phi, d = fabriquer_cles(p, q, e)
    return p, q, phi, d


def sha_texte(texte):
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha_fichier(nom):
    with open(nom, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def trouver_mot_de_passe(empreinte):
    empreinte = empreinte.strip().lower()
    for a in A:
        for b in A:
            for c in A:
                for d in A:
                    if sha_texte(a + b + c + d) == empreinte:
                        return a + b + c + d
    return "introuvable"


def lire_nombres(invite):
    return [int(x) for x in input(invite).split()]


def menu():
    while True:
        print("\n=== CryptoBox : RSA et SHA-256 ===")
        print("1. Fabriquer les clés\n2. Chiffrer un mot\n3. Déchiffrer")
        print("4. Casser RSA\n5. Empreinte d'un texte\n6. Empreinte d'un fichier")
        print("7. Comparer deux fichiers\n8. Trouver le mot de passe\n0. Quitter")
        choix = input("Choix : ").strip()
        try:
            if choix == "0":
                break
            elif choix == "1":
                p, q, e = int(input("p : ")), int(input("q : ")), int(input("e : "))
                n, phi, d = fabriquer_cles(p, q, e)
                print(f"n = {n}, phi = {phi}, d = {d}")
            elif choix == "2":
                mot = input("Mot : ").strip().upper()
                e, n = int(input("e : ")), int(input("n : "))
                print(*chiffrer_mot(mot, e, n))
            elif choix == "3":
                n, d = int(input("n : ")), int(input("d : "))
                print("Mot :", dechiffrer_mot(lire_nombres("Nombres : "), d, n))
            elif choix == "4":
                n, e = int(input("n : ")), int(input("e : "))
                p, q, phi, d = casser_rsa(n, e)
                print(f"p = {p}, q = {q}, phi = {phi}, d = {d}")
                print("Mot :", dechiffrer_mot(lire_nombres("Nombres : "), d, n))
            elif choix == "5":
                print(sha_texte(input("Texte : ")))
            elif choix == "6":
                print(sha_fichier(input("Fichier : ").strip()))
            elif choix == "7":
                a = sha_fichier(input("Fichier 1 : ").strip())
                b = sha_fichier(input("Fichier 2 : ").strip())
                print("Identiques" if a == b else "Modifiés (différents)")
            elif choix == "8":
                print("Mot de passe :", trouver_mot_de_passe(input("Empreinte : ")))
        except (ValueError, IndexError, OSError) as erreur:
            print("Erreur :", erreur)


if __name__ == "__main__":
    menu()