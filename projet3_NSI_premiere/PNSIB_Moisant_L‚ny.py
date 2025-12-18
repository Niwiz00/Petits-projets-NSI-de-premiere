# Programme réalisé par Moisant Lény

# importation de tout le module tkinter
from tkinter import *

########################################################################################################################
# partie Définitions création de l'avatar par default

# Définition qui dessine l'avatar
def Dessine_Avatar ():
    # créer un arc de cercle de 180° pour faire le contour du haut de la tête de l'avatar
    Canevas.create_arc(
        centre_avatar_x - largeur_avatar / 2 - taille_avatar_contour,
        centre_avatar_y - hauteur_avatar / 2 - taille_avatar_contour,
        centre_avatar_x + largeur_avatar / 2 + taille_avatar_contour,
        centre_avatar_y + hauteur_avatar / 2 + taille_avatar_contour,
        start=0, extent=180, outline='black', fill='black')
    # créer un arc de cercle de 180° pour faire le contour du bas de la tête de l'avatar
    Canevas.create_arc(
        centre_avatar_x - largeur_avatar / 2 - taille_avatar_contour,
        centre_avatar_y - hauteur_avatar / 3 - taille_avatar_contour,
        centre_avatar_x + largeur_avatar / 2 + taille_avatar_contour,
        centre_avatar_y + hauteur_avatar / 3 + taille_avatar_contour,
        start=180, extent=180, outline='black', fill='black')
    # créer un arc de cercle de 180° pour faire le haut de la tête de l'avatar
    Canevas.create_arc(
        centre_avatar_x - largeur_avatar / 2,
        centre_avatar_y - hauteur_avatar / 2,
        centre_avatar_x + largeur_avatar / 2,
        centre_avatar_y + hauteur_avatar / 2,
        start=0, extent=180, outline=couleur_avatar, fill=couleur_avatar)
    # créer un arc de cercle de 180° pour faire le bas de la tête de l'avatar
    Canevas.create_arc(
        centre_avatar_x - largeur_avatar / 2,
        centre_avatar_y - hauteur_avatar / 3,
        centre_avatar_x + largeur_avatar / 2,
        centre_avatar_y + hauteur_avatar / 3,
        start=180, extent=180, outline=couleur_avatar, fill=couleur_avatar)

    # exécute la Définition Dessine_Oeil avec différents paramètres
    Dessine_Oeil(position_yeux_x - ecartement_oeil_x,position_yeux_y,largeur_oeil, hauteur_oeil)
    Dessine_Oeil(position_yeux_x + ecartement_oeil_x,position_yeux_y,largeur_oeil, hauteur_oeil)
    # exécute la Définition Dessine_Bouche
    Dessine_Bouche(centre_avatar_x, centre_avatar_y, 300, 100)
    Afficher_sourcils()
    Afficher_accessoire()

# Définition qui dessine un oeil
def Dessine_Oeil (pos_x, pos_y, largeur, hauteur):
    # créer un oeil avec un oval
    Canevas.create_oval(
        pos_x - largeur / 2,
        pos_y - hauteur / 2,
        pos_x + largeur / 2,
        pos_y + hauteur / 2,
        outline='black', fill='black')

# Définition qui dessine une bouche
def Dessine_Bouche(pos_x, pos_y, largeur, hauteur):
    # créer une bouche avec un arc de cercle
    Canevas.create_arc(
        pos_x - largeur / 3,
        pos_y - hauteur / 2,
        pos_x + largeur / 3,
        pos_y + hauteur / 2,
        start=210, extent=130, width=taille_avatar_contour + 4, outline="Black", style=ARC)

# Définition qui dessine un carré dans lequel sera l'avatar
def Dessine_Rectangle():
    # créer un carré avec un rectangle pour faire un cadre
    Canevas.create_rectangle(
        position_rectangle_x,
        position_rectangle_y,
        position_rectangle_x + taille_rectangle_x,
        position_rectangle_y + taille_rectangle_y,
        outline='black', width=3, fill='white')
########################################################################################################################
# partie Définitions modification de la forme de l'avatar

# Définition qui augmente la largeur de l'avatar
def plus_largeur_avatar():
    # met la variable largeur_avatar en variable global
    global largeur_avatar
    # création d'une limite pour ne pas dépasser le cadre
    if largeur_avatar + taille_avatar_contour * 2 + 10 < taille_rectangle_x:
        # augmentation de la largeur de l'avatar de 5 pixel
        largeur_avatar = largeur_avatar + 5
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui diminue la largeur de l'avatar
def moins_largeur_avatar():
    # met la variable largeur_avatar en variable global
    global largeur_avatar
    # création d'une limite pour que l'avatar ne soit pas trop petit
    if largeur_avatar + taille_avatar_contour * 2 - 10 > 320:
        # diminution de la largeur de l'avatar de 5 pixel
        largeur_avatar = largeur_avatar - 5
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui augmente la hauteur de l'avatar
def plus_hauteur_avatar():
    # met la variable hauteur_avatar en variable global
    global hauteur_avatar
    # création d'une limite pour ne pas dépasser le cadre
    if hauteur_avatar / 2 + hauteur_avatar / 3 + taille_avatar_contour * 2 + 15 < taille_rectangle_y:
        # augmentation de la hauteur de l'avatar de 5 pixel
        hauteur_avatar = hauteur_avatar + 5
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui diminue la hauteur de l'avatar
def moins_hauteur_avatar():
    # met la variable hauteur_avatar en variable global
    global hauteur_avatar
    # création d'une limite pour que l'avatar ne soit pas trop petit
    if hauteur_avatar / 2 + hauteur_avatar / 3 + taille_avatar_contour * 2 - 10 > 270:
        # diminution de la hauteur de l'avatar de 5 pixel
        hauteur_avatar = hauteur_avatar - 5
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui augmente le contour de l'avatar
def plus_contour_avatar():
    # met la variable taille_avatar_contour en variable global
    global taille_avatar_contour
    # création d'une limite pour ne pas dépasser le cadre
    if (largeur_avatar + taille_avatar_contour * 2 + 17 < taille_rectangle_x and
            hauteur_avatar / 2 + hauteur_avatar / 3 + taille_avatar_contour * 2 + 17 < taille_rectangle_y):
        # augmentation du contour de l'avatar de 1 pixel
        taille_avatar_contour = taille_avatar_contour + 1
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()
# Définition qui diminue le contour de l'avatar
def moins_contour_avatar():
    # met la variable taille_avatar_contour en variable global
    global taille_avatar_contour
    # création d'une limite du contour à 0
    if taille_avatar_contour > 0:
        # diminution du contour de l'avatar de 1 pixel
        taille_avatar_contour = taille_avatar_contour - 1
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()
########################################################################################################################
# partie Définition reinitialisation de l'avatar

# Définition qui reinitialise tout l'avatar
def reset():
    # met les variables suivantes en variable global
    global largeur_avatar, hauteur_avatar, taille_avatar_contour, ecartement_oeil_x, largeur_oeil, hauteur_oeil, \
        position_yeux_x, position_yeux_y, sourcil_y, etat_accessoire, etat_sourcils
    # remet toutes les variables à leur valeur d'origine
    largeur_avatar = 450
    hauteur_avatar = 500
    taille_avatar_contour = 4
    ecartement_oeil_x = 60
    largeur_oeil = 40
    hauteur_oeil = 40
    position_yeux_x = centre_avatar_x
    position_yeux_y = 250
    avatar_bleu()
    sourcil_y = 190
    etat_accessoire = ""
    bouton_accessoire.config(text="Accessoire n°1")
    etat_sourcils = ""
    bouton_sourcil.config(text="Style 1")
    text_nom_avatar.config(text="Nom de l'avatar :", fg = 'black', bg = 'white',font=('times',15,'bold'))
    text_nom_avatar.place(x=10,y=10)
    Entre_nom.place(x=165, y=15)
    MonBouton_valider.config(text="Valider")
    # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
    Dessine_Rectangle()
    Dessine_Avatar()
########################################################################################################################
# partie Définitions couleur de l'avatar

# Définition qui affiche la palette de couleurs
def afficher_palette_couleur():
    # récupération du texte contenu dans bouton_palette_couleur
    etat_palette = bouton_palette_couleur.cget("text")
    if etat_palette == "Afficher la palette de couleurs":
        # positionnes tous les boutons de couleurs
        bouton_avatar_rouge.place(x=1010, y=100)
        bouton_avatar_bleu.place(x=1055, y=100)
        bouton_avatar_vert.place(x=1100, y=100)
        bouton_avatar_jaune.place(x=1010, y=145)
        bouton_avatar_orange.place(x=1055, y=145)
        bouton_avatar_violet.place(x=1100, y=145)
        # modifie le texte du bouton_palette_couleur
        bouton_palette_couleur.config(text="Ne plus afficher la palette de couleurs")
    else :
        # modifie le texte du bouton_palette_couleur
        bouton_palette_couleur.config(text="Afficher la palette de couleurs")
        # enlève les positions des boutons de couleurs
        bouton_avatar_rouge.place_forget()
        bouton_avatar_vert.place_forget()
        bouton_avatar_bleu.place_forget()
        bouton_avatar_orange.place_forget()
        bouton_avatar_violet.place_forget()
        bouton_avatar_jaune.place_forget()


# Définition qui change avatar_couleur en rouge
def avatar_rouge():
    avatar_couleur("red")
# Définition qui change avatar_couleur en orange
def avatar_orange():
    avatar_couleur("orange")
# Définition qui change avatar_couleur en jaune
def avatar_jaune():
    avatar_couleur("yellow")
# Définition qui change avatar_couleur en vert
def avatar_vert():
    avatar_couleur("green")
# Définition qui change avatar_couleur en bleu
def avatar_bleu():
    avatar_couleur("blue")
# Définition qui change avatar_couleur en violet
def avatar_violet():
    avatar_couleur("purple")

# Définition qui change la couleur de l'avatar
def avatar_couleur(couleur):
    # met la variable couleur_avatar en variable global
    global couleur_avatar
    # affecte à couleur_avatar le paramètre donné par les Définitions de couleur précédentes
    couleur_avatar = couleur
    # redessine l'avatar et le cadre/ rectangle avec la nouvelle couleur
    Dessine_Rectangle()
    Dessine_Avatar()
########################################################################################################################
# partie Définition modification des yeux

# Définition qui augmente la hauteur des yeux
def plus_hauteur_yeux():
    # met la variable hauteur_oeil en variable global
    global hauteur_oeil
    # création d'une limite pour la hauteur maximum des yeux
    if hauteur_oeil + 3 < hauteur_avatar / 4:
        # augmente la hauteur des yeux de 3 pixel
        hauteur_oeil = hauteur_oeil + 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui diminue la hauteur des yeux
def moins_hauteur_yeux():
    # met la variable hauteur_oeil en variable global
    global hauteur_oeil
    # création d'une limite pour la hauteur minimum des yeux
    if hauteur_oeil > 3:
        # diminue la hauteur des yeux de 3 pixel
        hauteur_oeil = hauteur_oeil - 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui augmente la largeur des yeux
def plus_largeur_yeux():
    # met la variable largeur_oeil en variable global
    global largeur_oeil
    # création d'une limite pour la largeur maximum des yeux
    if largeur_oeil / 2 + 3 < ecartement_oeil_x:
        # augmente la largeur des yeux de 3 pixel
        largeur_oeil = largeur_oeil + 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui diminue la largeur des yeux
def moins_largeur_yeux():
    # met la variable largeur_oeil en variable global
    global largeur_oeil
    # création d'une limite pour la largeur minimum des yeux
    if largeur_oeil > 3:
        # diminue la largeur des yeux de 3 pixel
        largeur_oeil = largeur_oeil - 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui écarte les yeux
def ecarte_yeux():
    # met la variable ecartement_oeil_x en variable global
    global ecartement_oeil_x
    # création d'une limite pour que les yeux ne sortent pas de l'avatar
    if ecartement_oeil_x < largeur_avatar/3:
        # augmente l'écartement des yeux de 3 pixel
        ecartement_oeil_x = ecartement_oeil_x + 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui rapproche les yeux
def rapproche_yeux():
    # met la variable ecartement_oeil_x en variable global
    global ecartement_oeil_x
    # création d'une limite pour que les yeux ne se superposent pas
    if ecartement_oeil_x > 18:
        # diminution de l'écartement des yeux de 3 pixel
        ecartement_oeil_x = ecartement_oeil_x - 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# Définition qui monte les yeux
def monter_yeux():
    # met la variable position_yeux_y en variable global
    global position_yeux_y
    # création d'une limite pour que les yeux ne sortent pas de l'avatar
    if position_yeux_y > centre_avatar_y - hauteur_avatar / 2.5:
        # diminution de la position y des yeux de 3 pixel
        position_yeux_y = position_yeux_y - 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

def descendre_yeux():
    # met la variable position_yeux_y en variable global
    global position_yeux_y
    # création d'une limite pour que les yeux ne sortent pas de l'avatar
    if position_yeux_y < centre_avatar_y:
        # augmentation de la position y des yeux de 3 pixel
        position_yeux_y = position_yeux_y + 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

def gauche_yeux():
    # met la variable position_yeux_x en variable global
    global position_yeux_x
    # création d'une limite pour que les yeux ne sortent pas de l'avatar
    if position_yeux_x > centre_avatar_x - largeur_avatar / 4:
        # diminution de la position x des yeux de 3 pixel
        position_yeux_x = position_yeux_x - 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

def droite_yeux():
    # met la variable position_yeux_x en variable global
    global position_yeux_x
    # création d'une limite pour que les yeux ne sortent pas de l'avatar
    if position_yeux_x < centre_avatar_x + largeur_avatar / 4:
        # augmentation de la position x des yeux de 3 pixel
        position_yeux_x = position_yeux_x + 3
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()
########################################################################################################################
# Définition pour récupérer le nom de l'avatar
def recuperer_nom_avatar ():
    # affecte à une variable Reponseutilisateur ce que contient Entre
    Reponseutilisateur = Entre_nom.get()
    # oublie le positionnement Entre
    Entre_nom.place_forget()
    # affecte à une variable etat_nom_avatar ce qu'il y a écrit sur le bouton MonBouton_valider
    etat_nom_avatar = MonBouton_valider.cget("text")
    if etat_nom_avatar == "Valider":
        # reconfigure text_nom_avatar
        text_nom_avatar.config(text=Reponseutilisateur,fg=couleur_avatar)
        # reconfigure MonBouton_valider
        MonBouton_valider.config(text="Changer le nom de l'avatar")
        # place text_nom_avatar dans le cadre de l'avatar
        text_nom_avatar.place(x=60, y=75)
    else :
        # reconfigure text_nom_avatar
        text_nom_avatar.config(text="Nom de l'avatar :",fg='black')
        # place text_nom_avatar aux dessus du cadre de l'avatar
        text_nom_avatar.place(x=10, y=10)
        # place Entre_nom aux dessus du cadre de l'avatar
        Entre_nom.place(x=165,y=15)
        # reconfigure MonBouton_valider
        MonBouton_valider.config(text="Valider")
########################################################################################################################
# partie définitions pour les sourcils

# Définition pour afficher les sourcils de l'avatar
def Afficher_sourcils():
    # met les variables sourcil_gauche et sourcil_droite en variable global
    global sourcil_gauche, sourcil_droite
    # condition qui regarde si l'état du bouton est égale à style 1
    if etat_sourcils == "Style 1" :
        # créer deux canvas qui contient une image chacun et les placent 
        sourcil_gauche = Canevas.create_image(210, sourcil_y, image=photo_sourcil_1_gauche)
        sourcil_droite = Canevas.create_image(390, sourcil_y, image=photo_sourcil_1_droite)
    # condition qui regarde si l'état du bouton est égale à style 2
    elif etat_sourcils == "Style 2":
        # créer deux canvas qui contient une image chacun et les placent 
        sourcil_gauche = Canevas.create_image(210, sourcil_y, image=photo_sourcil_2_gauche)
        sourcil_droite = Canevas.create_image(390, sourcil_y, image=photo_sourcil_2_droite)
    # condition qui regarde si l'état du bouton est égale à style 3
    elif etat_sourcils == "Style 3":
        # créer deux canvas qui contient une image chacun et les placent 
        sourcil_gauche = Canevas.create_image(210, sourcil_y, image=photo_sourcil_3_gauche)
        sourcil_droite = Canevas.create_image(390, sourcil_y, image=photo_sourcil_3_droite)
    # condition qui regarde si l'état du bouton est égale à style 4
    elif etat_sourcils == "Style 4":
        # créer deux canvas qui contient une image chacun et les placent 
        sourcil_gauche = Canevas.create_image(210, sourcil_y, image=photo_sourcil_4_gauche)
        sourcil_droite = Canevas.create_image(390, sourcil_y, image=photo_sourcil_4_droite)
    # condition qui regarde si l'état du bouton est égale à style 5
    elif etat_sourcils == "Style 5":
        # créer deux canvas qui contient une image chacun et les placent 
        sourcil_gauche = Canevas.create_image(210, sourcil_y, image=photo_sourcil_5_gauche)
        sourcil_droite = Canevas.create_image(390, sourcil_y, image=photo_sourcil_5_droite)

# definition qui fait monter les sourcils
def monter_sourcils():
    # met la variable sourcil_y en variable global
    global  sourcil_y
    # condition qui regarde si la hauteur des sourcils est supérieur à la position des yeux - 150
    if sourcil_y > position_yeux_y - 150 :
        # enlève 5 à la hauteur des sourcils
        sourcil_y = sourcil_y - 5
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()
    
# definition qui fait descendre les sourcils
def descendre_sourcils():
    # met la variable sourcil_y en variable global
    global sourcil_y
    # condition qui regarde si la hauteur des sourcils est inférieur à la position des yeux
    if sourcil_y < position_yeux_y:
        # rajoute 5 à la hauteur des sourcils
        sourcil_y = sourcil_y + 5
        # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
        Dessine_Rectangle()
        Dessine_Avatar()

# definition qui change le bouton sourcils
def changer_bouton_sourcils():
    # met la variable etat_sourcils en variable global
    global etat_sourcils
    # affectation à etat_sourcils le texte contenu dans bouton_sourcil
    etat_sourcils = bouton_sourcil.cget("text")
    if etat_sourcils == "Style 1" :
        # change le texte contenu dans bouton_sourcil
        bouton_sourcil.config(text="Style 2")
    elif etat_sourcils == "Style 2":
        # change le texte contenu dans bouton_sourcil
        bouton_sourcil.config(text="Style 3")
    elif etat_sourcils == "Style 3":
        # change le texte contenu dans bouton_sourcil
        bouton_sourcil.config(text="Style 4")
    elif etat_sourcils == "Style 4":
        # change le texte contenu dans bouton_sourcil
        bouton_sourcil.config(text="Style 5")
    elif etat_sourcils == "Style 5":
        # change le texte contenu dans bouton_sourcil
        bouton_sourcil.config(text="Sans sourcils")
    else :
        # change le texte contenu dans bouton_sourcil
        bouton_sourcil.config(text="Style 1")
    # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
    Dessine_Rectangle()
    Dessine_Avatar()

########################################################################################################################
# partie definition accessoires

# definition qui change le bouton accessoire
def changer_bouton_accessoire():
    # met etat_accessoire en variable global
    global etat_accessoire
    # affectation à etat_accessoire le texte contenu dans bouton_accessoire
    etat_accessoire = bouton_accessoire.cget("text")
    if etat_accessoire == "Accessoire n°1":
        # change le texte contenu dans bouton_accessoire
        bouton_accessoire.config(text="Accessoire n°2")
    elif etat_accessoire == "Accessoire n°2":
        # change le texte contenu dans bouton_accessoire
        bouton_accessoire.config(text="Accessoire n°3")
    elif etat_accessoire == "Accessoire n°3":
        # change le texte contenu dans bouton_accessoire
        bouton_accessoire.config(text="Accessoire n°4")
    elif etat_accessoire == "Accessoire n°4":
        # change le texte contenu dans bouton_accessoire
        bouton_accessoire.config(text="Accessoire n°5")
    elif etat_accessoire == "Accessoire n°5":
        # change le texte contenu dans bouton_accessoire
        bouton_accessoire.config(text="Sans accessoire")
    else:
        # change le texte contenu dans bouton_accessoire
        bouton_accessoire.config(text="Accessoire n°1")
    # redessine l'avatar et le cadre/ rectangle avec les nouvelles dimensions
    Dessine_Rectangle()
    Dessine_Avatar()

# Définition pour afficher un accessoire de l'avatar
def Afficher_accessoire():
    # met accessoire en variable global
    global accessoire
    # condition qui regarde si l'état du bouton est égale à Accessoire n°
    if etat_accessoire == "Accessoire n°1" :
        # créer un canvas qui contient une image et le place
        accessoire = Canevas.create_image(380, 175, image=photo_accessoire1)
    # condition qui regarde si l'état du bouton est égale à Accessoire n°2
    elif etat_accessoire == "Accessoire n°2":
        # créer un canvas qui contient une image et le place
        accessoire = Canevas.create_image(245, 135, image=photo_accessoire2)
    # condition qui regarde si l'état du bouton est égale à Accessoire n°3
    elif etat_accessoire == "Accessoire n°3":
        # créer un canvas qui contient une image et le place
        accessoire = Canevas.create_image(290, 145, image=photo_accessoire3)
    # condition qui regarde si l'état du bouton est égale à Accessoire n°4
    elif etat_accessoire == "Accessoire n°4":
        # créer un canvas qui contient une image et le place
        accessoire = Canevas.create_image(300, 490, image=photo_accessoire4)
    # condition qui regarde si l'état du bouton est égale à Accessoire n°5
    elif etat_accessoire == "Accessoire n°5":
        # créer un canvas qui contient une image et le place
        accessoire = Canevas.create_image(360, 130, image=photo_accessoire5)

########################################################################################################################

# creation d'une instance appelée fenetre
fenetre = Tk ()
# met un titre à ma fenetre
fenetre.title("Projet 3 : Avatar Moisant Lény")
# configuration de la fenetre (longueur, largeur)
fenetre.config(height= 600,width= 1200,bg='white')
# creation d'une zone de dessin
Canevas = Canvas(fenetre,height=600,width=1200,bg='white')
# creation d'un carré pour faire le cadre de mon avatar
position_rectangle_x = 50
position_rectangle_y = 70
taille_rectangle_x = 500
taille_rectangle_y = 500

# place le Canevas
Canevas.place(x=0,y=0)

# création d'un bouton reinitialiser
bouton_reset = Button(fenetre, fg="black", text="REINITIALISER", font=("times",10,"bold"), command=reset)
# place le bouton reinitialiser
bouton_reset.place(x=1050, y=570)

# création d'un label text_forme_avatar dans la fenetre
text_forme_avatar = Label(fenetre,fg='black',bg='white' ,text="MODIFIER la forme de l'avatar :",font=('times',15,'underline'))
# place le label text_forme_avatar dans la fenetre
text_forme_avatar.place(x=600,y=60)
# création d'un label text_largeur dans la fenetre
text_largeur = Label(fenetre,text="Largeur de l'avatar :",bg="white",fg="black")
# place le label text_largeur dans la fenetre
text_largeur.place(x=600,y=90)
# création d'un label text_hauteur dans la fenetre
text_hauteur = Label(fenetre,text="Hauteur de l'avatar :",bg="white",fg="black")
# place le label text_hauteur dans la fenetre
text_hauteur.place(x=600,y=120)
# création d'un label text_contour dans la fenetre
text_contour = Label(fenetre,text="Contour de l'avatar :",bg="white",fg="black")
# place le label text_contour dans la fenetre
text_contour.place(x=600,y=150)

# création des boutons pour modifier la forme de l'avatar puis les placent dans la fenetre
bouton_plus_largeur = Button(fenetre, fg="black", text="+",width=2,height=1,font=("times",10,"bold"), command=plus_largeur_avatar)
bouton_plus_largeur.place(x=715, y=90)
bouton_moins_largeur = Button(fenetre, fg="black", text="-",width=2,height=1, font=("times",10,"bold"), command=moins_largeur_avatar)
bouton_moins_largeur.place(x=745, y=90)
bouton_plus_hauteur = Button(fenetre, fg="black", text="+", width=2,height=1, font=("times",10,"bold"), command=plus_hauteur_avatar)
bouton_plus_hauteur.place(x=715, y=120)
bouton_moins_hauteur = Button(fenetre, fg="black", text="-",width=2,height=1,  font=("times",10,"bold"), command=moins_hauteur_avatar)
bouton_moins_hauteur.place(x=745, y=120)
bouton_plus_contour = Button(fenetre, fg="black", text="+", width=2,height=1, font=("times",10,"bold"), command=plus_contour_avatar)
bouton_plus_contour.place(x=715, y=150)
bouton_moins_contour = Button(fenetre, fg="black", text="-", width=2,height=1, font=("times",10,"bold"), command=moins_contour_avatar)
bouton_moins_contour.place(x=745, y=150)

# création d'un label text_accessoires_avatar dans la fenetre
text_accessoires_avatar = Label(fenetre,fg='black',bg='white' ,text="Ajouter un accessoire à l'avatar :",font=('times',15,'underline'))
# place le label text_accessoires_avatar dans la fenetre
text_accessoires_avatar.place(x=900,y=190)
# création d'un bouton pour changer d'accessoire de l'avatar puis le place dans la fenetre
bouton_accessoire = Button(fenetre, fg="black", text="Accessoire n°1", font=("times",10,"bold"), command=changer_bouton_accessoire)
bouton_accessoire.place(x=980, y=230)

# création d'un label text_forme_yeux dans la fenetre
text_forme_yeux = Label(fenetre,fg='black',bg='white' ,text="MODIFIER les yeux de l'avatar :",font=('times',15,'underline'))
# place le label text_forme_yeux dans la fenetre
text_forme_yeux.place(x=600,y=190)
# création d'un label text_hauteur_yeux dans la fenetre
text_hauteur_yeux = Label(fenetre,text="Hauteur yeux de l'avatar :",bg="white",fg="black")
# place le label text_hauteur_yeux dans la fenetre
text_hauteur_yeux.place(x=600,y=220)
# création d'un label text_largeur_yeux dans la fenetre
text_largeur_yeux = Label(fenetre,text="Largeur yeux de l'avatar :",bg="white",fg="black")
# place le label text_largeur_yeux dans la fenetre
text_largeur_yeux.place(x=600,y=250)
# création d'un label text_deplacer_yeux dans la fenetre
text_deplacer_yeux = Label(fenetre,text="Deplacer yeux de l'avatar :",bg="white",fg="black")
# place le label text_deplacer_yeux dans la fenetre
text_deplacer_yeux.place(x=600,y=340)

# création des boutons pour modifier les yeux de l'avatar puis les placent dans la fenetre
yeux_hauteur_plus = Button(fenetre, fg="black", text="+", width=2,height=1, font=("times",10,"bold"), command=plus_hauteur_yeux)
yeux_hauteur_plus.place(x=745, y=220)
yeux_hauteur_moins = Button(fenetre, fg="black", text="-", width=2,height=1, font=("times",10,"bold"), command=moins_hauteur_yeux)
yeux_hauteur_moins.place(x=775, y=220)
yeux_largeur_plus = Button(fenetre, fg="black", text="+", width=2,height=1, font=("times",10,"bold"), command=plus_largeur_yeux)
yeux_largeur_plus.place(x=745, y=250)
yeux_largeur_moins = Button(fenetre, fg="black", text="-", width=2,height=1, font=("times",10,"bold"), command=moins_largeur_yeux)
yeux_largeur_moins.place(x=775, y=250)
yeux_ecart_yeux_plus = Button(fenetre, fg="black", text="écarter les yeux", font=("times",10,"bold"), command=ecarte_yeux)
yeux_ecart_yeux_plus.place(x=600, y=280)
yeux_ecart_yeux_moins = Button(fenetre, fg="black", text="rapprocher les yeux", font=("times",10,"bold"), command=rapproche_yeux)
yeux_ecart_yeux_moins.place(x=710, y=280)

# affectation à des variables différentes, une image de fleche pour chaque direction
photo_fleche_bas = PhotoImage(file="images/fleche_bas.png")
photo_fleche_haut = PhotoImage(file="images/fleche_haut.png")
photo_fleche_droite = PhotoImage(file="images/fleche_droite.png")
photo_fleche_gauche = PhotoImage(file="images/fleche_gauche.png")

# affectation à des variables différentes, une image de sourcil
photo_sourcil_1_gauche = PhotoImage(file="images/Sourcil1g.png")
photo_sourcil_1_droite = PhotoImage(file="images/Sourcil1d.png")
photo_sourcil_2_gauche = PhotoImage(file="images/Sourcil2g.png")
photo_sourcil_2_droite = PhotoImage(file="images/Sourcil2d.png")
photo_sourcil_3_gauche = PhotoImage(file="images/Sourcil3g.png")
photo_sourcil_3_droite = PhotoImage(file="images/Sourcil3d.png")
photo_sourcil_4_gauche = PhotoImage(file="images/Sourcil4g.png")
photo_sourcil_4_droite = PhotoImage(file="images/Sourcil4d.png")
photo_sourcil_5_gauche = PhotoImage(file="images/Sourcil5g.png")
photo_sourcil_5_droite = PhotoImage(file="images/Sourcil5d.png")

# affectation à des variables différentes, une image d'accessoire
photo_accessoire1 = PhotoImage(file="images/beret.png")
photo_accessoire2 = PhotoImage(file="images/casquette.png")
photo_accessoire3 = PhotoImage(file="images/cowboy.png")
photo_accessoire4 = PhotoImage(file="images/echarpe.png")
photo_accessoire5 = PhotoImage(file="images/noel.png")

# création d'un label text_forme_sourcil dans la fenetre
text_forme_sourcil = Label(fenetre,fg='black',bg='white' ,text="MODIFIER les sourcils de l'avatar :",font=('times',15,'underline'))
# place le label text_forme_sourcil dans la fenetre
text_forme_sourcil.place(x=600,y=400)
# création d'un label text_hauteur_sourcils dans la fenetre
text_hauteur_sourcils = Label(fenetre,text="Hauteur sourcils de l'avatar :",bg="white",fg="black")
# place le label text_hauteur_sourcils dans la fenetre
text_hauteur_sourcils.place(x=600,y=430)
# création d'un label text_style_sourcils dans la fenetre
text_style_sourcils = Label(fenetre,text="Style sourcils de l'avatar :",bg="white",fg="black")
# place le label text_style_sourcils dans la fenetre
text_style_sourcils.place(x=600,y=470)

# création des boutons pour modifier la position des sourcils de l'avatar puis les placent dans la fenetre
bouton_fleche_haut = Button(fenetre, image = photo_fleche_haut, command=monter_sourcils)
bouton_fleche_haut.place(x=760, y=428)
bouton_fleche_bas = Button(fenetre, image = photo_fleche_bas, command=descendre_sourcils)
bouton_fleche_bas.place(x=800, y=428)

# création d'un bouton pour changer de style de sourcils à chaque activation du bouton dans la fenetre
bouton_sourcil = Button(fenetre,text="Style 1",bg= "white",command=changer_bouton_sourcils)
# place le bouton bouton_sourcil dans la fenetre
bouton_sourcil.place(x=760,y=468)

# création des boutons pour modifier la position des yeux de l'avatar puis les placent dans la fenetre
bouton_fleche_haut = Button(fenetre, image = photo_fleche_haut, command=monter_yeux)
bouton_fleche_haut.place(x=775, y=330)
bouton_fleche_bas = Button(fenetre, image = photo_fleche_bas, command=descendre_yeux)
bouton_fleche_bas.place(x=775, y=356)
bouton_fleche_gauche = Button(fenetre, image = photo_fleche_gauche, command=gauche_yeux)
bouton_fleche_gauche.place(x=749, y=340)
bouton_fleche_droite = Button(fenetre, image = photo_fleche_droite, command=droite_yeux)
bouton_fleche_droite.place(x=801, y=340)

# création des boutons pour modifier la couleur de l'avatar puis les placent dans la fenetre
bouton_avatar_rouge = Button(fenetre, width=4, height=2, bg="red", command=avatar_rouge)
bouton_avatar_bleu = Button(fenetre, width=4, height=2, bg="blue", command=avatar_bleu)
bouton_avatar_vert = Button(fenetre, width=4, height=2, bg="green", command=avatar_vert)
bouton_avatar_jaune = Button(fenetre, width=4, height=2, bg="yellow", command=avatar_jaune)
bouton_avatar_orange = Button(fenetre, width=4, height=2, bg="orange", command=avatar_orange)
bouton_avatar_violet = Button(fenetre, width=4, height=2, bg="purple", command=avatar_violet)

# création d'un bouton pour afficher ou pas une palette de couleurs puis est placé dans la fenetre
bouton_palette_couleur = Button(fenetre,text="Afficher la palette de couleurs",bg= "white",command=afficher_palette_couleur)
bouton_palette_couleur.place(x=980,y=60)

## création d'un label text_nom_avatar dans la fenetre
text_nom_avatar = Label(fenetre, text = "Nom de l'avatar :", fg = 'black', bg = 'white',font=('times',15,'bold'))
# place le label text_nom_avatar dans la fenetre
text_nom_avatar.place(x=10,y=10)
# création d'un Entry pour saisir du texte
Entre_nom=Entry()
# place l'Entry dans la fenetre
Entre_nom.place(x=165,y=15)
# création d'un bouton validé le nom de l'avatar
MonBouton_valider = Button(fenetre, text="Valider", fg = "black",bg = 'white',command=recuperer_nom_avatar)
# place le bouton MonBouton_valider dans la fenetre
MonBouton_valider.place (x=300, y = 15)

# initialisation de variables contenant certaines valeurs
largeur_avatar = 450
hauteur_avatar = 500
taille_avatar_contour = 4
centre_avatar_x = position_rectangle_x + taille_rectangle_x / 2
centre_avatar_y = position_rectangle_y + taille_rectangle_y / 2 + 50
ecartement_oeil_x = 60
largeur_oeil = 40
hauteur_oeil = 40
position_yeux_x = centre_avatar_x
position_yeux_y = 250
couleur_avatar = "blue"
etat_sourcils = ""
sourcil_gauche = 0
sourcil_droite = 0
sourcil_y = 190
etat_accessoire = ""
accessoire = 0

# dessine le cadre de l'avatar et l'avatar par default
Dessine_Rectangle()
Dessine_Avatar()

# maintient la fenêtre ouverte jusqu'à ce qu'on la ferme
fenetre.mainloop()