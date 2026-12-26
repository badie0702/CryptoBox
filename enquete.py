import os
import cv2
from vigenere import vigenere

SEUIL = 0.60


def score(trace, empreinte):
    """Programme de score du sujet, qui retient aussi la position trouvée."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur, position = -1, (0, 0)
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4:3 * h // 4, w // 4:3 * w // 4]
        if centre.shape[0] > e.shape[0] or centre.shape[1] > e.shape[1]:
            break
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, valeur, _, lieu = cv2.minMaxLoc(res)
        if valeur > meilleur:
            meilleur, position = valeur, lieu
    ch, cw = 3 * h // 4 - h // 4, 3 * w // 4 - w // 4
    x, y = position
    return meilleur, (2 * x, 2 * y, 2 * (x + cw), 2 * (y + ch))


def main():
    trace = cv2.imread("trace.png", 0)
    if trace is None:
        print("Fichier trace.png introuvable.")
        return
    resultats = []
    for dossier, _, fichiers in os.walk("suspects"):
        for nom in fichiers:
            chemin = os.path.join(dossier, nom)
            if not nom.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".tif")):
                continue
            image = cv2.imread(chemin, 0)
            if image is None:
                print("Image illisible :", chemin)
                continue
            valeur, zone = score(trace, image)
            resultats.append((valeur, chemin, zone))
            print(f"{valeur:.3f}  {chemin}")
    if not resultats:
        print("Aucune image dans le dossier suspects.")
        return
    resultats.sort(reverse=True)

    with open("resultats.md", "w", encoding="utf-8") as f:
        f.write(f"Seuil utilisé : {SEUIL}\n\n| Empreinte | Score |\n|---|---|\n")
        for valeur, chemin, _ in resultats:
            f.write(f"| {os.path.basename(chemin)} | {valeur:.3f} |\n")

    print("\nLes 3 meilleurs :")
    for valeur, chemin, _ in resultats[:3]:
        print(f"{valeur:.3f}  {chemin}")

    valeur, chemin, (x1, y1, x2, y2) = resultats[0]
    if valeur <= SEUIL:
        print("\nAucun score ne dépasse 0.60 : la réponse est INCONNU")
        return

    image = cv2.imread(chemin)
    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 0, 255), 3)
    cv2.imwrite("coupable_annote.png", image)
    print("\nCoupable :", chemin)
    cle = input("Clé de ce coupable : ").strip()
    with open("message.txt", encoding="utf-8-sig") as f:
        print(vigenere(f.read(), cle, -1))


if __name__ == "__main__":
    main()