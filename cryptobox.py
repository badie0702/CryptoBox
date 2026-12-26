

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def verifier(texte):
   
    if not texte or any(c not in ALPHABET for c in texte):
        raise ValueError("Uniquement des lettres majuscules A à Z, sans espaces.")
    return texte


# --- César ---
def cesar_chiffrer(message, k):
    return "".join(ALPHABET[(ALPHABET.index(c) + k) % 26] for c in verifier(message))


def cesar_dechiffrer(chiffre, k):
    return cesar_chiffrer(chiffre, -k)


def cesar_force_brute(chiffre):
    return [(k, cesar_dechiffrer(chiffre, k)) for k in range(1, 26)]


# --- Substitution ---
def verifier_cle(cle):
    if sorted(verifier(cle)) != list(ALPHABET):
        raise ValueError("La clé doit contenir les 26 lettres, une fois chacune.")


def substitution_chiffrer(message, cle):
    verifier_cle(cle)
    return "".join(cle[ALPHABET.index(c)] for c in verifier(message))


def substitution_dechiffrer(chiffre, cle):
    verifier_cle(cle)
    return "".join(ALPHABET[cle.index(c)] for c in verifier(chiffre))


# --- Transposition par colonnes ---
def ordre_colonnes(mot_cle):
    """Colonnes dans l'ordre alphabétique (à lettre égale : de gauche à droite)."""
    verifier(mot_cle)
    return sorted(range(len(mot_cle)), key=lambda i: (mot_cle[i], i))


def transposition_chiffrer(message, mot_cle):
    verifier(message)
    ordre = ordre_colonnes(mot_cle)
    n = len(mot_cle)
    message += "X" * (-len(message) % n)
    return "".join(message[i::n] for i in ordre)


def transposition_dechiffrer(chiffre, mot_cle):
    verifier(chiffre)
    ordre = ordre_colonnes(mot_cle)
    n = len(mot_cle)
    if len(chiffre) % n:
        raise ValueError("La longueur doit être un multiple de celle du mot-clé.")
    lignes = len(chiffre) // n
    colonnes = [""] * n
    for rang, i in enumerate(ordre):
        colonnes[i] = chiffre[rang * lignes:(rang + 1) * lignes]
    return "".join("".join(ligne) for ligne in zip(*colonnes))


# --- Interface ---
def menu():
    actions = {
        "1": ("César : chiffrer", cesar_chiffrer, "Clé k"),
        "2": ("César : déchiffrer", cesar_dechiffrer, "Clé k"),
        "3": ("César : force brute", cesar_force_brute, None),
        "4": ("Substitution : chiffrer", substitution_chiffrer, "Clé (26 lettres)"),
        "5": ("Substitution : déchiffrer", substitution_dechiffrer, "Clé (26 lettres)"),
        "6": ("Transposition : chiffrer", transposition_chiffrer, "Mot-clé"),
        "7": ("Transposition : déchiffrer", transposition_dechiffrer, "Mot-clé"),
    }
    while True:
        print("\n=== CryptoBox ===")
        for num, (nom, _, _) in actions.items():
            print(f"{num}. {nom}")
        choix = input("0. Quitter\nChoix : ").strip()
        if choix == "0":
            break
        if choix not in actions:
            continue
        _, fonction, invite = actions[choix]
        try:
            texte = input("Texte : ").strip()
            if invite is None:
                for k, clair in fonction(verifier(texte)):
                    print(f"k={k:2d} : {clair}")
                continue
            cle = input(f"{invite} : ").strip()
            if choix in ("1", "2"):
                cle = int(cle)
            print("Résultat :", fonction(texte, cle))
        except ValueError as erreur:
            print("Erreur :", erreur)


if __name__ == "__main__":
    menu()