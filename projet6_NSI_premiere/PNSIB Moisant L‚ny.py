# Programme réalisé par Moisant Lény

# importation de tout le module tkinter et random
from tkinter import *
from random import *

# Initialisation des variables
liste_dictionnaire = []
dictionnaire_utilisateurs = {}

hauteur_fenetre = 600
largeur_fenetre = 800

top_nombre_scores = 5
nombre_avatars = 12
score_visible = False
avatars_affiches = 0

# variables utilisateurs en cours
score_nombre_questions = 0
score_nombre_bonnes_reponses = 0
nom_utilisateur = ""
numero_avatar_utilisateur = 0
mot_de_passe_visible = False

# création d'une instance appelée fenêtre
fenetre = Tk()
# Configuration de la fenêtre (longueur, largeur, couleur)
fenetre.config( height=hauteur_fenetre, width=largeur_fenetre, bg='#F0F0F0')
# met un titre à ma fenêtre
fenetre.title ('Projet n°6 Moisant Lény - Verbes irréguliers')

# Chargement des images
image_bonne_reponse = PhotoImage(file="Images/bonne_reponse.png")
image_mauvaise_reponse = PhotoImage(file="Images/mauvaise_reponse.png")
image_utilisateur_deconnecte = PhotoImage(file='Images/utilisateur_deconnecte.png')
image_mot_de_passe_visible = PhotoImage(file='Images/mot_de_passe_visible.png')
image_mot_de_passe_invisible = PhotoImage(file='Images/mot_de_passe_invisible.png')
image_classement = PhotoImage(file='Images/classement.png')
images_avatar = []
for i in range (nombre_avatars):
    images_avatar.append(PhotoImage(file='Images/avatar_' + str(i) + '.png'))

# elements graphique pour l'utilisateur
image_utilisateur = Label(fenetre, image=image_utilisateur_deconnecte)
image_utilisateur.place(x=0, y=0)
texte_utilisateur = Label(fenetre,text='', font=('arial',23,'bold'))
texte_utilisateur.place(x=45, y=0)
texte_choix_avatar = Label(fenetre, text="Cliquer sur l'avatar\n pour le changer", font=('arial',8,'bold'))
texte_utilisateur_score = Label(fenetre,text='', font=('arial',10,'bold'), bg='#F0F0F0')
texte_utilisateur_score.place(x=160, y=555)
texte_erreur_connexion = Label(fenetre,text="", font=('arial',15,'bold'), bg='#F0F0F0', fg='red')
texte_nom_utilisateur = Label(fenetre,text="Nom de l'utilisateur", font=('arial',15,'bold'), bg='#F0F0F0')
entree_nom_utilisateur = Entry(font=('Arial', 20))
texte_mot_de_passe = Label(fenetre,text="Mot de passe", font=('arial',15,'bold'), bg='#F0F0F0')
entree_mot_de_passe = Entry(font=('Arial', 20), show="*")

texte_consigne = Label(fenetre,text='',font=('arial',15,'bold'), bg='#F0F0F0')
texte_verbe_aleatoire = Label(fenetre,text='',font=('arial',20,'bold'), fg='darkblue')

texte_infinitif = Label(fenetre,text='Infinitif', bg='#F0F0F0',font=('arial',15,'bold'))
entree_infinitif = Entry(font=('Arial', 20))
image_infinitif = Label(fenetre, image=image_bonne_reponse)
texte_correction_infinitif = Label(fenetre,text = '', font=('arial', 20,'italic'),fg='green')

texte_preterit = Label(fenetre,text='Preterit', bg='#F0F0F0',font=('arial',15,'bold'))
entree_preterit = Entry(font=('Arial', 20))
image_preterit = Label(fenetre, image=image_bonne_reponse)
texte_correction_preterit = Label(fenetre,text = '', font=('arial', 20,'italic'),fg='green')

texte_past_perfect = Label(fenetre,text='Past perfect', bg='#F0F0F0',font=('arial',15,'bold'))
entree_past_perfect = Entry(font=('Arial', 20))
image_past_perfect = Label(fenetre, image=image_bonne_reponse)
texte_correction_past_perfect = Label(fenetre,text = '', font=('arial', 20,'italic'),fg='green')

texte_score = Label(fenetre,font=('arial', 10))

liste_labels_score = []

# variables de partie en cours
infinitif = ''
preterit = ''
past_perfect = ''

# définition qui affiche l'aspect graphique pour se connecter
def afficher_connexion(x, y): # (250, 150)
    # place des entry, boutons et des Labels
    texte_nom_utilisateur.place(x=x, y=y)
    entree_nom_utilisateur.place(x=x, y=y + 30)
    texte_mot_de_passe.place(x=x, y=y + 80)
    entree_mot_de_passe.place(x=x, y= y + 110)
    bouton_voir_mot_de_passe.place(x=x + 310, y=y + 110)
    bouton_creation_compte.place(x=x, y=y + 160)
    bouton_connexion.place(x=x + 200, y=y + 160)

# Définition reliée au bouton connexion pour se connecter à un compte existant
def connecter_compte():
    global nom_utilisateur, score_nombre_questions, score_nombre_bonnes_reponses, numero_avatar_utilisateur

    texte_erreur_connexion.place_forget()
    # récupération des réponses de l'utilisateur
    reponse_identifiant = entree_nom_utilisateur.get().upper()
    reponse_mot_de_passe = entree_mot_de_passe.get()
    # Test qui regarde si l'identifiant existe
    if reponse_identifiant in dictionnaire_utilisateurs:
        utilisateur = dictionnaire_utilisateurs[reponse_identifiant]
        mot_de_passe = utilisateur['mot de passe']
        # Test qui regarde si le mot de passe donnée est identique au mot de passe affectée à cet utilisateur
        if reponse_mot_de_passe == mot_de_passe:
            nom_utilisateur = reponse_identifiant
            numero_avatar_utilisateur = int(utilisateur['numero avatar'])
            # met l'avatar par défaut si le numéro avatar n'existe pas
            if numero_avatar_utilisateur < 0 or numero_avatar_utilisateur >= nombre_avatars:
                numero_avatar_utilisateur = 0
            score_nombre_questions = int(utilisateur['nombre questions'])
            score_nombre_bonnes_reponses = int(utilisateur['nombre bonnes reponses'])
            # enlève image utilisateur et la remplace par un bouton avec l'avatar de l'utilisateur
            image_utilisateur.place_forget()
            bouton_avatar.place(x=0,y=0)
            bouton_avatar.config(image=images_avatar[numero_avatar_utilisateur])
            # affiche le nom de l'utilisateur connecté
            texte_utilisateur.config(text="  " + nom_utilisateur + "  ", fg='#F0F0F0', bg='#1A1A1A')
            # affiche la consigne et les scores
            texte = ("Vous avez " + str(score_nombre_bonnes_reponses) + " bonnes réponses sur " +
                     str(score_nombre_questions) + " questions posées.\n" +
                         "infinitif, preterit et past perfect doivent être correct pour avoir 1 bonne réponse ")
            texte_utilisateur_score.config(text=texte)
            texte_choix_avatar.place(x=2, y=47)
            # enlève tout l'affichage graphique de la connexion
            texte_nom_utilisateur.place_forget()
            entree_nom_utilisateur.place_forget()
            texte_mot_de_passe.place_forget()
            entree_mot_de_passe.place_forget()
            bouton_voir_mot_de_passe.place_forget()
            bouton_creation_compte.place_forget()
            bouton_connexion.place_forget()
            # affiche les scores et le bouton jouer
            afficher_scores(180, 70)
            bouton_jouer.place(x=280, y=390)
        else:
            # erreur de mot de passe
            image_utilisateur.config(image=image_utilisateur_deconnecte)
            texte_utilisateur.config(text='')
            texte_erreur_connexion.config(text="Nom d'utilisateur ou mot de passe incorrect !!")
            texte_erreur_connexion.place(x=175, y=90)
    else:
        # erreur d'identifiant
        image_utilisateur.config(image=image_utilisateur_deconnecte)
        texte_utilisateur.config(text='')
        texte_erreur_connexion.config(text="Nom d'utilisateur ou mot de passe incorrect !!")
        texte_erreur_connexion.place(x=175, y=90)

# Définition qui affiche ou pas le mot de passe (remplace les caractères par '*')
def voir_mot_de_passe():
    global mot_de_passe_visible

    if mot_de_passe_visible:
        mot_de_passe_visible = False
        # remplace tous les caractères présents dans l'Entry mot de passe par '*'(mot de passe pas visible)
        entree_mot_de_passe.config(show="*")
        bouton_voir_mot_de_passe.config(image=image_mot_de_passe_visible)
    else:
        mot_de_passe_visible = True
        # remplace tous les caractères présents dans l'Entry mot de passe par ''(mot de passe visible)
        entree_mot_de_passe.config(show="")
        bouton_voir_mot_de_passe.config(image=image_mot_de_passe_invisible)

# Définition qui créer un compte
def creer_compte():
    global nom_utilisateur, score_nombre_questions, score_nombre_bonnes_reponses

    texte_erreur_connexion.place_forget()
    # récupération des réponses de l'utilisateur
    reponse_identifiant = entree_nom_utilisateur.get().upper()
    reponse_mot_de_passe = entree_mot_de_passe.get()
    # Test qui regarde si l'identifiant existe déjà
    if reponse_identifiant in dictionnaire_utilisateurs:
        image_utilisateur.config(image=image_utilisateur_deconnecte)
        texte_utilisateur.config(text='')
        texte_erreur_connexion.config(text="Nom d'utilisateur deja utilisé !!")
        texte_erreur_connexion.place(x=255, y=90)
        return
    # test qui regarde si l'une des deux entry est vide
    if reponse_identifiant == "" or reponse_mot_de_passe == "":
        image_utilisateur.config(image=image_utilisateur_deconnecte)
        texte_utilisateur.config(text='')
        texte_erreur_connexion.config(text="Nom d'utilisateur ou mot de passe vide !!")
        texte_erreur_connexion.place(x=200, y=90)
        return

    texte_choix_avatar.place(x=2, y=47)
    # initialise le dictionnaire pour le nouvel utilisateur
    dictionnaire_utilisateurs[reponse_identifiant] = {
        "identifiant": reponse_identifiant,
        "mot de passe": reponse_mot_de_passe,
        "nombre questions": "0",
        "nombre bonnes reponses": "0",
        "numero avatar": "0"
    }

    nom_utilisateur = reponse_identifiant
    score_nombre_questions = 0
    score_nombre_bonnes_reponses = 0

    # affiche les consignes, les scores et le bouton pour changer d'avatar
    image_utilisateur.place_forget()
    bouton_avatar.place(x=0, y=0)
    bouton_avatar.config(image=images_avatar[numero_avatar_utilisateur])
    texte_utilisateur.config(text=nom_utilisateur)
    texte = ("Vous avez " + str(score_nombre_bonnes_reponses) + " bonnes réponses sur " +
             str(score_nombre_questions) + " questions posées \n"
             "infinitif, preterit et past perfect doivent être correct pour avoir 1 bonne réponse ")
    texte_utilisateur_score.config(text=texte)
    # enlève tout l'affichage graphique de la connexion
    texte_nom_utilisateur.place_forget()
    entree_nom_utilisateur.place_forget()
    texte_mot_de_passe.place_forget()
    entree_mot_de_passe.place_forget()
    bouton_voir_mot_de_passe.place_forget()
    bouton_creation_compte.place_forget()
    bouton_connexion.place_forget()

    afficher_scores(180, 70)
    bouton_jouer.place(x=280, y=390)

# Définition qui valide les réponses de l'utilisateur pour les 3 entry du QUIZZ
def valider():
    global score_nombre_questions, score_nombre_bonnes_reponses
    # met tous les textes récupérés en minuscule
    reponse_infinitif = entree_infinitif.get().lower()
    reponse_preterit = entree_preterit.get().lower()
    reponse_past_perfect = entree_past_perfect.get().lower()
    bouton_jouer.place(x=340, y=460)
    bouton_valider.place_forget()

    bonne_reponse = True
    # test qui regarde si la réponse utilisateur est correct pour l'infinitif
    if reponse_infinitif == infinitif:
        image_infinitif.config(image=image_bonne_reponse)
    else:
        # affiche la correction si c'est faux
        image_infinitif.config(image=image_mauvaise_reponse)
        bonne_reponse = False
        texte_correction_infinitif.config(text=infinitif)
        texte_correction_infinitif.place(x=600, y=228)
    image_infinitif.place(x=560, y=228)

    # test qui regarde si la réponse utilisateur est correct pour le preterit
    if reponse_preterit == preterit:
        image_preterit.config(image=image_bonne_reponse)
    else:
        # affiche la correction si c'est faux
        image_preterit.config(image=image_mauvaise_reponse)
        bonne_reponse = False
        texte_correction_preterit.config(text=preterit)
        texte_correction_preterit.place(x=600, y=308)
    image_preterit.place(x=560, y=308)
    # test qui regarde si la réponse utilisateur est correct pour le past perfect
    if reponse_past_perfect == past_perfect:
        image_past_perfect.config(image=image_bonne_reponse)
    else:
        # affiche la correction si c'est faux
        image_past_perfect.config(image=image_mauvaise_reponse)
        bonne_reponse = False
        texte_correction_past_perfect.config(text=past_perfect)
        texte_correction_past_perfect.place(x=600, y=388)
    image_past_perfect.place(x=560, y=388)

    utilisateur = dictionnaire_utilisateurs[nom_utilisateur]
    # incrémente de 1 le nombre de questions posées
    score_nombre_questions = score_nombre_questions + 1
    utilisateur['nombre questions'] = str(score_nombre_questions)

    if bonne_reponse:
        # incrémente de 1 le nombre de bonnes réponses
        score_nombre_bonnes_reponses = score_nombre_bonnes_reponses + 1
        utilisateur['nombre bonnes reponses'] = str(score_nombre_bonnes_reponses)
    # actualise les scores
    texte = ("Vous avez " + str(score_nombre_bonnes_reponses) + " bonnes réponses sur " +
             str(score_nombre_questions) + " questions posées\n"
             "infinitif, preterit et past perfect doivent être correct pour avoir 1 bonne réponse ")
    texte_utilisateur_score.config(text=texte)

# Définition qui supprime le contenu des entry du QUIZZ
def effacer_entree(entree):
    fin = len(entree.get())
    entree.delete(0, fin)

# Définition qui lance la partie ou une nouvelle proposition de verbes
def jouer():
    global infinitif, preterit, past_perfect
    # Choisi un nombre aléatoire pour déterminer un verbe pour jouer
    index_dictionnaire_aleatoire = randint(0, len(liste_dictionnaire) - 1)
    dictionnaire_aleatoire = liste_dictionnaire[index_dictionnaire_aleatoire]
    # place tout l'aspect graphique pour jouer
    texte_score.place_forget()
    texte_consigne.place(x=220, y=100)
    texte_verbe_aleatoire.place(x=330, y=150)
    texte_infinitif.place(x=250, y=200)
    entree_infinitif.place(x=250, y=230)
    texte_preterit.place(x=250, y=280)
    entree_preterit.place(x=250, y=310)
    texte_past_perfect.place(x=250, y=360)
    entree_past_perfect.place(x=250, y=390)
    bouton_valider.place(x=360, y=460)
    bouton_fin.place(x=600,y=460)
    bouton_jouer.place_forget()
    bouton_jouer.config(font=('bold',20),text='Continuer')
    texte_correction_infinitif.place_forget()
    texte_correction_preterit.place_forget()
    texte_correction_past_perfect.place_forget()
    effacer_entree(entree_infinitif)
    effacer_entree(entree_preterit)
    effacer_entree(entree_past_perfect)

    effacer_score()

    image_infinitif.place_forget()
    image_preterit.place_forget()
    image_past_perfect.place_forget()
    # affectation aux variables, les bonnes réponses des verbes
    infinitif = dictionnaire_aleatoire['infinitif'].lower()
    preterit = dictionnaire_aleatoire['preterit'].lower()
    past_perfect = dictionnaire_aleatoire['past perfect'].lower()
    francais = dictionnaire_aleatoire['francais'].lower()
    # texte des consignes
    texte_consigne.config(text='Verbe à traduire puis à donner\n son preterit puis son past perfect : ')
    texte_verbe_aleatoire.config(text= francais)

# Définition qui fait une liste de dictionnaire
def lecture_verbes():
    global liste_dictionnaire

    categories, liste = lecture_fichier("verbes.csv")
    if ('infinitif' in categories and 'preterit' in categories
            and 'past perfect' in categories and 'francais' in categories):
        liste_dictionnaire = liste
        return True
    return False

# Définition qui créer un dictionnaire de dictionnaire come clé l'identifiant
def lecture_utilisateurs():
    global dictionnaire_utilisateurs

    categories, liste = lecture_fichier("utilisateurs.csv")
    if ('identifiant' in categories and 'mot de passe' in categories and 'numero avatar' in categories
            and 'nombre questions' in categories and 'nombre bonnes reponses' in categories):
        for utilisateur in liste:
            identifiant = utilisateur['identifiant']
            dictionnaire_utilisateurs[identifiant] = utilisateur
        return True

# Définition qui lit le fichier des verbes
def lecture_fichier(nom_fichier):
    liste = []
    # ouvre le fichier
    fichier = open(nom_fichier, 'r', encoding="UTF8")
    categories = fichier.readline()[:-1].split(';')
    for ligne in fichier:
        # lit le fichier texte puis le transforme en liste
        valeurs = ligne[:-1].split(';')
        # Puis le transforme en dictionnaire
        if len(categories) == len(valeurs):
            dictionnaire = {}
            for index in range (len(categories)):
                # met tous les verbes en minuscule
                dictionnaire[categories[index].lower()] = valeurs[index]
            liste.append(dictionnaire)
    # ferme le fichier
    fichier.close()
    return categories, liste

def sauvegarde_utilisateurs():
    # ouvre un fichier utilisateur
    fichier = open("utilisateurs.csv", 'w', encoding="UTF8")
    ligne = "identifiant;mot de passe;nombre questions;nombre bonnes reponses;numero avatar\n"
    # écrit sur le fichier les catégories
    fichier.write(ligne)
    for identifiant in dictionnaire_utilisateurs:
        utilisateur = dictionnaire_utilisateurs[identifiant]
        mot_de_passe = utilisateur['mot de passe']
        numero_avatar = utilisateur['numero avatar']
        nombre_question = utilisateur['nombre questions']
        nombre_bonnes_reponses = utilisateur['nombre bonnes reponses']
        # écrit sur le fichier l'identifiant, le mot de passe, nombre de questions posées, nombre de bonnes réponses et le numéro de l'avatar
        ligne = (identifiant + ";" + mot_de_passe + ";" + nombre_question + ";" + nombre_bonnes_reponses + ";" +
                 numero_avatar + "\n")
        fichier.write(ligne)
    # ferme le fichier
    fichier.close()

# Définition qui affiche les scores (le classement général)
def afficher_scores(x, y):
    global score_visible

    score_visible = True
    ratios = []
    classement = Label(image=image_classement)
    classement.place(x=x, y=y + 30)
    texte = 'Le TOP 5 au pourcentage de réussite est : '
    texte_score.config(text=texte, font=('arial',15,'bold'))
    texte_score.place(x=x + 5, y=y)
    liste_labels_score.append(classement)
    for identifiant in dictionnaire_utilisateurs:
        utilisateur = dictionnaire_utilisateurs[identifiant]
        nombre_questions = int(utilisateur['nombre questions'])
        nombre_bonnes_reponses = int(utilisateur['nombre bonnes reponses'])
        numero_avatar = int(utilisateur['numero avatar'])
        ratio = 0.0
        # calcul du ratio des utilisateurs (pourcentage de réussite)
        if nombre_questions != 0:
            ratio = round(nombre_bonnes_reponses * 100 / nombre_questions,1)

        index = 0
        stop = False
        for ratio_existant, identifiant_existant, numero_avatar_existant in ratios:
            if ratio_existant < ratio and stop == False:
                ratios.insert(index, (ratio, identifiant, numero_avatar))
                stop = True
            index = index + 1
        if not stop:
            ratios.append((ratio,identifiant, numero_avatar))

    index = 0
    # place le texte, l'avatar et le ratio dans le classement
    for ratio, utilisateur, numero_avatar in ratios:
        couleur = '#DDDDDD'
        if index == 0:
            couleur = '#F7C167'
        label = Label(fenetre, image=images_avatar[numero_avatar], bg='#1A1A1A')
        label.place(x=x + 50, y=y + 56 + index * 45)
        liste_labels_score.append(label)
        label = Label(fenetre, text=utilisateur, fg=couleur, bg='#1A1A1A',font=('arial',15,'bold'))
        label.place(x=x + 110, y=y + 63 + index * 45)
        liste_labels_score.append(label)
        label = Label(fenetre, text=str(ratio) + "%", fg=couleur, bg='#3266CC',font=('arial',10,'bold'))
        label.place(x=x+360, y=y + 65 + index * 45)
        liste_labels_score.append(label)

        index = index + 1
        if index >= top_nombre_scores:
            return

# enlève les scores
def effacer_score():
    global score_visible

    score_visible = False
    for label in liste_labels_score:
        label.place_forget()

# Définition qui termine la partie et affiche les scores globaux
def finir ():
    # place le classement final
    texte_score.place(x=200,y=40)
    sauvegarde_utilisateurs()
    afficher_scores(180, 70)
    # enlève tout l'aspect graphique du quizz
    bouton_fin.place_forget()
    image_infinitif.place_forget()
    texte_infinitif.place_forget()
    texte_correction_infinitif.place_forget()
    texte_preterit.place_forget()
    image_preterit.place_forget()
    texte_correction_preterit.place_forget()
    texte_past_perfect.place_forget()
    image_past_perfect.place_forget()
    texte_consigne.place_forget()
    texte_correction_past_perfect.place_forget()
    texte_verbe_aleatoire.place_forget()
    entree_infinitif.place_forget()
    entree_preterit.place_forget()
    entree_past_perfect.place_forget()
    bouton_valider.place_forget()
    bouton_jouer.place_forget()
    # affiche le score de l'utilisateur en cours
    texte_utilisateur_score.config(text="Vous avez " + str(score_nombre_bonnes_reponses) + " bonnes réponses sur " +
             str(score_nombre_questions) + " questions posées")
    texte_utilisateur_score.place(x=215)

# Définition pour changer l'avatar de l'utilisateur
def choisir_avatar(event):
    global numero_avatar_utilisateur

    # récupère les coordonnées x, y du clic souris
    x = event.x - 2 # 2 pixels de bordure
    y = event.y - 2 # 2 pixels de bordure
    colonne = x // 42
    ligne = y // 37
    if numero_avatar_utilisateur < nombre_avatars:
        numero_avatar_utilisateur = ligne * 3 + colonne
        bouton_avatar.config(image=images_avatar[numero_avatar_utilisateur])
        afficher_avatars()
        if nom_utilisateur in dictionnaire_utilisateurs:
            utilisateur = dictionnaire_utilisateurs[nom_utilisateur]
            utilisateur['numero avatar'] = str(numero_avatar_utilisateur)
        if score_visible:
            afficher_scores(180, 70)


# Définition qui affiche les avatars
def afficher_avatars():
    global avatars_affiches

    if avatars_affiches == 0:
        colonne = 0
        ligne = 0
        for image in images_avatar:
            canevas.create_image(colonne * 42 + 22, ligne * 37 + 20, image=image)
            colonne = colonne + 1
            if colonne > 2:
                colonne = 0
                ligne = ligne + 1
        avatars_affiches = True
        # Lie une action de la souris sur le canevas à une définition
        canevas.bind("<Button-1>", choisir_avatar)
        canevas.place(x=0, y=43)
    elif avatars_affiches:
        avatars_affiches = False
        canevas.place_forget()
    else:
        avatars_affiches = True
        canevas.place(x=0, y=43)

# Définition qui regarde si les deux fichiers sont bien lu
def programme_principal():
    if lecture_verbes() and lecture_utilisateurs():
        afficher_connexion(250, 150)
    fenetre.mainloop()
    # fait la sauvegarde des scores, des avatars des utilisateurs
    sauvegarde_utilisateurs()

# initialisation du canvevas pour le choix des avatars
canevas = Canvas(fenetre, height=300, width=125, bg='#F0F0F0')

# Création de boutons et les place
bouton_voir_mot_de_passe = Button(fenetre, image=image_mot_de_passe_visible, command=voir_mot_de_passe)
bouton_connexion = Button(fenetre, text="Connexion", font=('bold',15), command=connecter_compte, bg='white')
bouton_creation_compte = Button(fenetre, text="Créer un compte", font=('bold',15), command=creer_compte, bg='white')
bouton_valider = Button(fenetre, text='Valider', font=('bold',20), command=valider, bg='yellow')
bouton_jouer = Button(fenetre, text='Jouer',font=('bold',50), command=jouer, bg='yellow')
bouton_fin = Button(fenetre, text="j'ai terminé",font=('bold',20),command=finir)
bouton_avatar = Button(fenetre, image=images_avatar[0], command=afficher_avatars)

# appelle la définition programme_principal
programme_principal()