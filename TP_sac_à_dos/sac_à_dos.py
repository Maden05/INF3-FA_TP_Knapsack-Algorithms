from itertools import product

# Lire une instance depuis fichier .txt
def lire_instance(chemin_fichier):
    with open(chemin_fichier, "r") as f:
        lignes = f.readlines()

    # Première ligne : N W
    N, W = map(int, lignes[0].split())

    valeurs = []
    poids = []

    # Les lignes suivantes : v p
    for ligne in lignes[1:]:
        v, p = map(int, ligne.split())
        valeurs.append(v)
        poids.append(p)

    return N, W, valeurs, poids


# 1) Algorithme glouton (densité valeur/poids)

def sac_a_dos_glouton(valeurs, poids, W):
    n = len(valeurs)
    # Liste de tuples : (densité, valeur, poids)
    objets = []
    for i in range(n):
        efficacite = valeurs[i] / poids[i]
        objets.append((efficacite, valeurs[i], poids[i]))

    # Trier par densité décroissante
    objets.sort(reverse=True)

    valeur_totale = 0
    poids_total = 0

    for efficacite, v, p in objets:
        if poids_total + p <= W:
            poids_total += p
            valeur_totale += v

    return valeur_totale

# ----------------------------------------------------------------------------------------------------------------------
# 2) Programmation dynamique
# ------------------------------------------------------------------------------------------------------------------
def sac_a_dos_dp(valeurs, poids, W):

    #nb total d'objet dans l'instance
    n = len(valeurs)

    #mise en place du tab 2D (n+1) x (w+1)
    tab_2D = [[0] * (W + 1) for _ in range(n + 1)] # un tab de longueur w+1
    #exemple W = 5 = [0,0,0,0,0,0] et on répète ça n+1 fois pour faire n+1 lignes = tableau 2D

    for i in range(1, n + 1):
        for w in range(W + 1):
            if poids[i - 1] <= w:

                # Cas 2 : on prend l'objet i-1
                tab_2D[i][w] = max(
                    tab_2D[i - 1][w],
                    tab_2D[i - 1][w - poids[i - 1]] + valeurs[i - 1]
                )
            else:

                # Cas 1, on prend pas l'objet
                tab_2D[i][w] = tab_2D[i - 1][w]

    return tab_2D


def calcul_solution_optimal(tab_2D, poids):
    solution = set()
    w = W
    for n in range(N,0,-1):
        if tab_2D[n][w] != tab_2D[n-1][w]:
            w -= poids[n-1]
            solution.add(n-1)
    return solution

# ------------------------------------------------------------------------------------------------------------------
# Main Lancement
# ------------------------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    # Nom du fichier d'instance
    nom_fichier = "sad_100.txt"
    chemin = "instance_sad/" + nom_fichier

    # Lecture de l'instance
    N, W, valeurs, poids = lire_instance(chemin)

    # Calcul du tableau DP complet
    tab_2D = sac_a_dos_dp(valeurs, poids, W)

    # Valeur optimale
    val_opt = tab_2D[N][W]

    # Objets choisis
    objets_choisis = calcul_solution_optimal(tab_2D, poids)

    # Affichage simplifié
    print(f"Valeur optimale du sac à dos : {val_opt}")
    print(f"Objets choisis (indices 0-indexés) : {sorted(objets_choisis)}")
