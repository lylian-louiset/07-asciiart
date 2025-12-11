"""
Implémentation de l'encodage Run-Length Encoding (RLE), 
nommé Artcode, en versions itérative et récursive.
"""
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires
def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée 
    en argument selon un algorithme itératif
    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    if not s:
        return []
    rslt = []
    i = 0
    while i < len(s):
        car_act = s[i]
        nb = 1
        j = i + 1
        while j < len(s) and s[j] == car_act:
            nb += 1
            j += 1
        rslt.append((car_act, nb))
        i = j
    return rslt
def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée 
    en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder
    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    if not s:
        return []
    carac = s[0]
    nb = 0
    while nb < len(s) and s[nb] == carac:
        nb += 1
    premier_tuple = (carac, nb)
    reste_chaine = s[nb:]
    return [premier_tuple] + artcode_r(reste_chaine) # appel récursif
def main():
    """Fonction principale pour tester les fonctions d'encodage RLE."""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))
if __name__ == "__main__":
    main()
