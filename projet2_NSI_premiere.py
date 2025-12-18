# Programme réalisé par Moisant Lény

# importation de tout le module random
from random import *

########################################################################################################################
# Niveau de difficulté 1
def Niveau_1():
    # initialisation de variables bonnes et mauvaises réponses
    Bonne_reponse = 0
    mauvaise_reponse = 0
    # affectation à une variable d'un nombre entier naturel demandé
    chaine = input("Choisissez un entier naturel non nul :")
    # affectation à "numeric" une variable booléenne
    numeric = True
    # test qui regarde que "chaine" est dans la liste suivante des chiffres
    for c in chaine:
        if c != '0' and c != '1' and c != '2' and c != '3' and c != '4' and c != '5' and c != '6' and c != '7' and c != '8' and c != '9':
            # si "c" est différent d'un chiffre ou un nombre, "numeric" devient faux
            numeric = False
    # test qui regarde si "numeric" est True pour faire afficher le niveau 1
    if numeric == True :
        # affectation à "entier_naturel" la variable chaine en nombre entier
        entier_naturel = int(chaine)
        multiplicateur = 1
        while multiplicateur < 4:
            # calcul du résultat attendu
            calcul = entier_naturel * multiplicateur
            # demande du résultat à l'opération donnée
            calcul_resultat = input(str(entier_naturel)+" x "+str(multiplicateur)+" = ")
            # test qui regarde si "calcul_resultat" correspond à "S" pour arrêter le programme et afficher les scores
            if calcul_resultat == "S" :
                # met la variable "multiplicateur" à 4 pour arrêter le programme
                multiplicateur = 4
            # test qui regarde si "calcul" est égale a "calcul_resultat"
            elif str(calcul) == calcul_resultat :
                # ajoute 1 à "multiplicateur" pour passer à l'opération suivante
                multiplicateur = multiplicateur + 1
                # ajoute 1 à "Bonne_reponse"
                Bonne_reponse = Bonne_reponse + 1
            # "calcul_resultat" est différent de "calcul" et "S"
            else :
                # ajoute 1 à "mauvaise_reponse"
                mauvaise_reponse = mauvaise_reponse + 1
                # écrit une phrase pour dire que le résultat est faux
                print("C'est faux !")
        # écrit les scores finaux
        print("Vous avez "+str(Bonne_reponse)+" bonnes réponses sur "+str(Bonne_reponse + mauvaise_reponse))
    elif chaine == "S":
        print("Au revoir ;)")
    else:
        print("J'avais demander un entier naturel non nul!")
########################################################################################################################
# Niveau de difficulté 2
def Niveau_2():
    # initialisation de variables bonnes et mauvaises réponses
    Bonne_reponse = 0
    mauvaise_reponse = 0
    multiplicateur = 1
    while multiplicateur < 4 :
        # affectation à deux variables différentes des nombres de 1 à 10 choisit aléatoirement
        nb1 = randint(1,10)
        nb2 = randint( 1,10)
        # calcul du résultat attendu
        calcul = nb1 * nb2
        # demande du résultat à l'opération donnée
        calcul_resultat = input(str(nb1)+" x "+str(nb2)+" = ")
        # test qui regarde si "calcul_resultat" correspond à "S" pour arrêter le programme et afficher les scores
        if calcul_resultat == "S":
            # met la variable "multiplicateur" à 4 pour arrêter le programme
            multiplicateur = 4
        # test qui regarde si "calcul" est égale a "calcul_resultat"
        elif str(calcul) == calcul_resultat:
            # ajoute 1 à "Bonne_reponse"
            Bonne_reponse = Bonne_reponse + 1
            # ajoute 1 à "multiplicateur" pour passer à l'opération suivante
            multiplicateur = multiplicateur + 1
        # "calcul_resultat" est différent de "calcul" et "S"
        else :
            # ajoute 1 à "mauvaise_reponse"
            mauvaise_reponse = mauvaise_reponse + 1
            # écrit une phrase pour dire que le résultat est faux
            print("C'est faux !")
    # écrit les scores finaux
    print("Vous avez " + str(Bonne_reponse) + " bonnes réponses sur " + str(Bonne_reponse + mauvaise_reponse))


########################################################################################################################
# Niveau de difficulté 3
def Niveau_3():
    # initialisation de variables bonnes et mauvaises réponses
    Bonne_reponse = 0
    mauvaise_reponse = 0
    multiplicateur = 1
    while multiplicateur < 4:
        # affectation à trois variables différentes des nombres de 1 à 10 choisit aléatoirement
        nb1 = randint(1, 10)
        nb2 = randint(1, 10)
        nb3 = randint(1, 10)
        # affectation à "signe1" 1 ou 2 aléatoirement
        signe1 = randint(1, 2)
        # test qui regarde si "signe1" est égale à 1
        if signe1 == 1:
            # affectation des signes dans "signe1" et "signe2"
            signe1 = "x"
            signe2 = "+"
            # affecte à "calcul" le résultat de l'opération avec "signe1" qui est égale à * et "signe2" qui est égale à +
            calcul = nb1 * nb2 + nb3
        else:
            # affectation des signes dans "signe1" et "signe2"
            signe1 = "+"
            signe2 = "x"
            # affecte à "calcul" le résultat de l'opération avec "signe1" qui est égale à + et "signe2" qui est égale à *
            calcul = nb1 + nb2 * nb3
        # demande du résultat à l'opération donnée
        calcul_resultat = input(str(nb1) + " " + signe1 + " " + str(nb2) + " " + signe2 + " " + str(nb3) + " = ")
        # test qui regarde si "calcul_resultat" correspond à "S" pour arrêter le programme et afficher les scores
        if calcul_resultat == "S":
            # met la variable "multiplicateur" à 4 pour arrêter le programme
            multiplicateur = 4
        # test qui regarde si "calcul" est égale a "calcul_resultat"
        elif str(calcul) == calcul_resultat:
            # ajoute 1 à "Bonne_reponse"
            Bonne_reponse = Bonne_reponse + 1
            # ajoute 1 à "multiplicateur" pour passer à l'opération suivante
            multiplicateur = multiplicateur + 1
        else:
            # ajoute 1 à "mauvaise_reponse"
            mauvaise_reponse = mauvaise_reponse + 1
            # écrit une phrase pour dire que le résultat est faux
            print("C'est faux !")
    # écrit les scores finaux
    print("Vous avez " + str(Bonne_reponse) + " bonnes réponses sur " + str(Bonne_reponse + mauvaise_reponse))
########################################################################################################################
# corps du programme
print("Je révise mes compétences en calcul \n"                                          
      'Pour arrêter saisissez "S"')
# demande, de choix de l'utilisateur pour le niveau de difficulté des calculs
Niveau = input("Choisissez le niveau 1, 2 ou 3 :")

if Niveau == "1":
    Niveau_1()
elif Niveau == "2":
    Niveau_2()
elif Niveau == "3":
    Niveau_3()
elif Niveau == "S":
    print("Au revoir ;)")
else:
    # Erreur de niveau, que les chiffres 1, 2, 3, ou S sont acceptés
    print("veuillez saisir que les chiffres 1, 2, 3 ou S")