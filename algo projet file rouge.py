"""Etape 2 du projet file rouge"""

"""1. crée un interface pour :
     - le reglement du jeu
     - pour lancer ou quitter le jeu 
"""
#module random pour la fonction aleatoire:
import random

def aleatoir(n):
    return random.randint(1, n)
#def par choix:
def reglement():
    #le reglement offre plusieurs choix
    print("--REGLEMENT : --")
    print("Le but du jeu est de trouver le code couleur de 4 couleurs.")
    print("Parfaits = la bonne couleur plus la bonne position")
    print("Partiel = bonne couleur mais mauvaise position")
    print("Tu as 20 tentatives maximum.")
#definition pour le jeu et son programme
def le_jeu():
    statutDuJoueur = 'perdant'
    couleur = ["vert", "rouge", "bleu", "jaune", "blanc", "noir"] #list sous forme de str
    #les variables pour le code
    clr_code1 = couleur[aleatoir(6) - 1]
    clr_code2 = couleur[aleatoir(6) - 1]
    clr_code3 = couleur[aleatoir(6) - 1]
    clr_code4 = couleur[aleatoir(6) - 1]
    essais = 0
    max_essais=2 #jusqu'a 20 essais
    while essais < max_essais: #la boucle du jeu
        essais += 1
        #les variables par proposition
        clr_pro1=input("couleur 1:").strip().lower()
        clr_pro2=input("couleur 2:").strip().lower()
        clr_pro3=input("couleur 3:").strip().lower()
        clr_pro4=input("couleur 4:").strip().lower()
        proposition = [clr_pro1, clr_pro2, clr_pro3, clr_pro4] #proposition du joueur en list de variable
        code_secret=[clr_code1, clr_code2, clr_code3, clr_code4] #code secret en list de variable
        parfais=0
        parciel=0
        if any(c not in couleur for c in proposition):
            """
            on veut les couleurs demander comme vert et bleu mais pas de violet
            """
            print("Erreur : toutes les couleurs doivent être dans la liste :", couleur)
            essais -= 1  # on ne compte pas cette tentative
            continue
        for i in range(4):
            if proposition[i] == code_secret[i]:
                """
                si la position d'une couleur dans la list proposition
                est à la même position que dans la list du code secret
                alors on ajoute +1 a parfait
                
                """
                parfais += 1
                #on oublie alors la position trouvé pour évité un deuxième parfait
                proposition[i] = None
                code_secret[i] = None

        for i in range(4):
            if proposition[i] is not None and proposition[i] in code_secret:
                """
                Si une couleur est bonne dans la liste de propostion mais 
                qu'elle n'est pas a la bonne place par rapport au code secret
                alors on ajoute +1 à partiel
                """
                parciel += 1
                #pour eviter d'oublier un doublon on retire la couleur trouvée
                code_secret[code_secret.index(proposition[i])] =None # on retourne la valeur à none où l'indice de
                                                                    # proposition est de même couleur
        #on affiche le nombres de couleur parfait et partiel
        print(f"Couleurs parfaites: {parfais}")
        print(f"Couleurs partiel : {parciel}")
        print('Statut du joueur est'+ " "+ statutDuJoueur)

        if parfais == 4:
            """
            si le joueur trouve 4 parfaits alors il a fini le jeu et 
            des choix s'offre à lui
            soit il rejoue
            soit il retourne au menu
            """
            statutDuJoueur = 'gagnant'
            print("fin du jeu")
            print('Statut du joueur est '+" "+ statutDuJoueur)
            choix2=input("veux tu rejouer ?:")
            if choix2 == "oui":
                le_jeu() #retour nouvelle partie
            else:
                menu_console() #retour menu
    else:
        print("Statut du joueur est"+" "+statutDuJoueur)#test de fonctionnement

# lancement du menu qui lancera le jeu si choix = 2
def menu_console():
    while True:
        """
        boucle infini pour le menu
        """
        print(" -- MENU : --")
        print("1. Règlement")
        print("2. Jouer")
        print("3. Quitter")
        choix = input("Choisis une option : ")
        if choix == "1":
            reglement()
        elif choix == "2":
            le_jeu()
        elif choix == "3":
            print("Tu as quitter le jeu !")
            break
        else:
            print("Option invalide, recommence.\n")

# lancement du menu pour le jeu
menu_console()
