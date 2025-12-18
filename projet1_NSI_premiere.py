# Programme réalisé par Moisant Lény

#Demande d'information (prénom)
nom = input("Comment vous appelez-vous ?")
#Ecrit le debut de l'histoire avec l'information demandé
print ("Ok, vous vous appelez",nom,",vous êtes un explorateur intrépide en quête de trésors perdus depuis des siècles. \n"
       "Vous avez entendu parler d'un temple ancien caché au cœur de la jungle amazonienne. Après des semaines \n"
       "de voyage, vous arrivez enfin à proximité du temple. Toutefois, vous êtes confronté à un choix crucial :\n"
       "1 : Suivre le chemin principal qui semble plus sûr et moins mystérieux...\n"
       "2 : Emprunter un sentier caché et mystérieux à travers la jungle, qui semble mener directement au temple...")
reponse = int(input(" Faites votre choix ( tapez 1 pour choix 1 et tapez 2 pour choix 2 ) : "))
#La ligne print("-------------...") serve à avoir une meilleur mise en page au niveau de la console
print("----------------------------------------------------------------------------------------------------------")
if reponse == 1:#choix 1
    print(" Vous avez choisi de suivre le chemin principal qui semble plus sûr et moins mystérieux. Le chemin \n"
          "principal vous conduit à travers la jungle dense, et après un certain temps, vous arrivez enfin au \n"
          "temple ancien. Devant vous se trouvent deux grandes portes imposantes, chacune semble promettre \n"
          "des trésors inimaginables, mais elles sont également porteuses de mystères et de dangers. \n"
          "choississez la porte que vous voulez : \n"
          "1 : Ouvrir la porte en bronze richement décorée... \n"
          "2 : Ouvrir la porte en pierre brute, simple et robuste...")
    reponse = int(input(" Faites votre choix ( tapez 1 pour choix 1 et tapez 2 pour choix 2 ) : "))
    #La ligne print("-------------...") serve à avoir une meilleur mise en page au niveau de la console
    print("-------------------------------------------------------------------------------------------------------")

    if reponse == 1:#choix 1 puis encore une fois choix 1
        print(" Vous avez choisi d'ouvrir la porte en bronze richement décorée. À l'intérieur, vous découvrez \n"
              "une immense chambre aux murs couverts de joyaux étincelants. Au centre de la pièce se trouve \n"
              "un trésor incroyablement précieux. Cependant, dès que vous vous approchez, un mécanisme de \n"
              "défense se déclenche, refermant la porte derrière vous. Vous êtes maintenant piégé dans la \n"
              "chambre du trésor : \n"
              "1 : Chercher un moyen de désactiver le mécanisme de défense... \n"
              "2 : Essayer de prendre autant de trésors que possible et tenter de forcer la porte...")
        reponse = int(input(" Faites votre choix ( tapez 1 pour choix 1 et tapez 2 pour choix 2 ) : "))
        #La ligne print("-------------...") serve à avoir une meilleur mise en page au niveau de la console
        print("---------------------------------------------------------------------------------------------------")

        if reponse == 1 :#choix 1 puis choix 1 et de nouveau choix 1
            print("Vous avez choisi de chercher un moyen de désactiver le mécanisme de défense. Après un certain \n"
                  "temps, vous parvenez à déchiffrer un message qui révèle comment désactiver le mécanisme de \n"
                  "défense. Il indique que vous devez trouver une clé spéciale cachée dans la salle. Vous \n"
                  "fouillez la pièce avec soin et découvrez un petit compartiment secret contenant la clé. \n"
                  "Vous récupérez tout le trésor. Avec la clé en main, vous retournez rapidement vers la porte \n"
                  "en bronze et l'insérez dans la serrure. La porte s'ouvre lentement, vous permettant de \n"
                  "quitter la salle piégée... \n"
                  "FIN")
        elif reponse == 2 :#choix 1 puis choix 1 et choix 2
            print("Vous avez choisi d'essayer de prendre autant de trésors que possible et tenter de forcer la \n"
                  "porte. Une fois tout le trésor mit dans un énorme sac, il ne vous reste plus qu'à sortir de \n"
                  "cette pièce, vous essayer de toutes les manières mais vous ne réussissez pas. Vous allez \n"
                  "mourir de faim avec le tésor à vos côtés...\n"
                  "FIN")
        else:
            #Massage d'erreur pour dire de mettre que 1 ou 2
            print("Veuillez réessayer avec le chiffre 1 ou 2")

    elif reponse == 2:#choix 1 puis choix 2
        print("Vous avez choisi d'ouvrir la porte en pierre brute, simple et robuste. À l'intérieur du temple, \n"
              "vous découvrez une salle sombre et impressionnante. Au milieu de la pièce, il y a un grand \n"
              "autel en or massif. Soudain, vous entendez un bruit sourd derrière vous. Vous réalisez que la \n"
              "porte en pierre se referme lentement, vous enfermant à l'intérieur du temple. Vous devez \n"
              "maintenant prendre une décision rapide : \n"
              "1 : Tenter de bloquer la porte en pierre avec un objet trouvé dans la salle...\n"
              "2 : Récupérer le trésor, puis trouver une solution pour sortir...")
        reponse = int(input(" Faites votre choix ( tapez 1 pour choix 1 et tapez 2 pour choix 2 ) : "))
        #La ligne print("-------------...") serve à avoir une meilleur mise en page au niveau de la console
        print("---------------------------------------------------------------------------------------------------")

        if reponse == 1 :#chox 1 puis choix 2 et choix 1
            print("Vous avez choisi de tenter de bloquer la porte en pierre avec un objet trouvé dans la salle, \n"
                  "vous trouvez une statue en pierre pour bloquer la porte. Vous arrivez à la déplacer et la \n"
                  "placer devant la porte. Vous voyez tout le trésor devant vous mais n'y touchez pas car vous \n"
                  "êtes un explorateur bienveillant et vous voulez juste découvrir cette merveille. Vous rentrez \n"
                  "chez vous et vous écrivez un livre sur cette merveilleuse aventure...\n"
                  "FIN")
        elif reponse == 2 :#choix 1 puis choix 2 et encore choix 2
            print("Vous avez choisi de récupérer le trésor, puis trouvez une solution pour sortir. Après avoir \n"
                  "tout récupéré vous vous rendez compte que la porte en pierre est totalement fermée, vous \n"
                  "marchez sur une pierre qui va activer un mécanisme de défense du trésor qui va ouvrir \n"
                  "des valves d'eaux et vous allez mourir de noyade...\n"
                  "FIN")
        else:
            # Massage d'erreur pour dire de mettre que 1 ou 2
            print("Veuillez réessayer avec le chiffre 1 ou 2")
    else:
        # Massage d'erreur pour dire de mettre que 1 ou 2
        print("Veuillez réessayer avec le chiffre 1 ou 2")

elif reponse == 2: #choix 2
    print("Vous avez choisi d'emprunter le sentier caché et mystérieux à travers la jungle, qui semble mener \n"
          "directement au temple. Le sentier est étroit et obscur, mais vous avez l'impression que cela vous \n"
          "rapproche du trésor tant convoité. Après une marche longue et difficile, vous arrivez enfin au \n"
          "temple. Vous êtes maintenant confronté à deux portes :\n"
          "1 : Une porte ornée de symboles mystérieux en or massif...\n"
          "2 : Une porte en bois simple et usée par le temps...")
    reponse = int(input(" Faites votre choix ( tapez 1 pour choix 1 et tapez 2 pour choix 2 ) : "))
    #La ligne print("-------------...") serve à avoir une meilleur mise en page au niveau de la console
    print("-------------------------------------------------------------------------------------------------------")

    if reponse == 1:#choix 2 puis choix 1
        print(" vous avez choisi la porte ornée de symboles mystérieux en or massif. À l'intérieur, vous \n"
              "découvrez une salle richement décorée de trésors et de pierres anciennes. Cependant, au milieu \n"
              "de la pièce, il y a un socle avec une énigme écrite en des caractères étranges que vous ne \n"
              "comprenez pas. Votre prochain choix est crucial :\n"
              "1 : Tenter de résoudre l'énigme en utilisant vos connaissances et compétences...\n"
              "2 : Ignorer l'énigme et continuer à explorer la salle en quête de trésors...")
        reponse = int(input(" Faites votre choix ( tapez 1 pour choix 1 et tapez 2 pour choix 2 ) : "))
        #La ligne print("-------------...") serve à avoir une meilleur mise en page au niveau de la console
        print("---------------------------------------------------------------------------------------------------")

        if reponse == 1 : #choix 2 puis 1 et encore choix 1
            print("Vous avez choisi de tenter de résoudre l'énigme. Vous examinez les caractères mystérieux et \n"
                  "commencez à réfléchir à leur signification. Après de longues minutes de réflexion, vous avez \n"
                  "une révélation soudaine. Les symboles forment une série de chiffres, et vous comprenez que \n"
                  "l'énigme est en réalité un code. Vous entrez les chiffres dans l'ordre correct, et soudain, \n"
                  "un mécanisme secret s'active. La pièce s'ouvre pour révéler une salle encore plus grande, \n"
                  "remplie de trésors inestimables. Vous avez réussi à déverrouiller le passage secret du temple \n"
                  "et récupérer le trésor...\n"
                  "FIN ")
        elif reponse == 2 :#choix 2 puis choix 1 et choix 2
            print ("Vous avez choisi d'ignorer l'énigme et continuer à explorer la salle en quête de trésors.\n"
                   "Vous trouvez de nombreuses richesses, mais soudain, un mécanisme antique se déclenche, \n"
                   "refermant la porte derrière vous et activant un piège mortel. Vous êtes piégé dans la \n"
                   "salle, et le temps presse. Et vous aller mourir écrasé entre deux murs...\n"
                   "FIN")
        else:
            # Massage d'erreur pour dire de mettre que 1 ou 2
            print("Veuillez réessayer avec le chiffre 1 ou 2")

    elif reponse == 2:#choix 2 puis choix 2
        print("Vous avez choisi d'ouvrir la porte en bois simple et usée par le temps. À l'intérieur, vous \n"
              "découvrez une pièce sombre et mystérieuse. Au fond de la pièce, il y a deux couloirs obscurs \n"
              "qui s'étendent dans des directions différentes. Vous êtes à nouveau confronté à un choix :\n"
              "1 : Prendre le couloir de gauche...\n"
              "2 : Prendre le couloir de droite...")
        reponse = int(input(" Faites votre choix ( tapez 1 pour choix 1 et tapez 2 pour choix 2 ) : "))
        #La ligne print("-------------...") serve à avoir une meilleur mise en page au niveau de la console
        print("---------------------------------------------------------------------------------------------------")

        if reponse == 1 :#choix 2 puis choix 2 et choix 1
            print("Vous avez choisi de prendre le couloir de gauche. Après quelques minutes, le couloir se \n"
                  "divise en plusieurs directions. Vous vous retrouvez dans un labyrinthe souterrain complexe. \n"
                  "À un moment donné, vous entendez un bruit étrange venant des deux nouvelles directions, \n"
                  "vous décidez de rebrousser chemin et de rentrer chez vous...\n"
                  "FIN")
        elif reponse == 2 :#choix 2 puis choix 2 et encore choix 2
            print("Vous avez choisi de prendre le couloir de droite. Celui-ci vous conduit à une grande salle \n"
                  "sacrée au cœur du temple. Au centre de la pièce, vous trouvez un autel sur lequel repose une \n"
                  "relique ancienne et brillante. Cependant, la salle est gardée par une créature mystérieuse, \n"
                  "à moitié homme, à moitié serpent. Elles vont vous modrent et vous allez mourir du poison \n"
                  "très venimeux...\n"
                  "FIN")
        else:
            # Massage d'erreur pour dire de mettre que 1 ou 2
            print("Veuillez réessayer avec le chiffre 1 ou 2")
    else:
        # Massage d'erreur pour dire de mettre que 1 ou 2
        print("Veuillez réessayer avec le chiffre 1 ou 2")
else:
    # Massage d'erreur pour dire de mettre que 1 ou 2
    print("Veuillez réessayer avec le chiffre 1 ou 2")