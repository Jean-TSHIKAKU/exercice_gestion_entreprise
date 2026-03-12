import json
from datetime import datetime
from time import sleep
from os import system
import sys

def nettoyer():
    if sys.platform.lower() != 'windows':
        system('clear')
    else:
        system('cls')

def enregistrer():
    print("Bienvenue dans le menu d'enregistrement...")
    sleep(2)
    return main()

def supprimer():
    print("Bienvenue dans le menu de suppression des données...")
    sleep(2)
    return main()

def afficher():
    print("Bienvenue dans le menu d'affichage des données...")
    sleep(2)
    return main()

def main():
    nettoyer()
    choix = int(input("Entrez le numéro de l'opération : \n\t(1) Enregistrer \n\t(2) Voir les données \n\t(3) Supprimer \n\t(4) Quitter \n\t>>>>>  "))
    nettoyer()
    if choix == 1:
        enregistrer()
    elif choix == 2:
        afficher()
    elif choix == 3:
        supprimer()
    elif choix == 4:
        print("Au-revoir")
        exit()
    else:
        print("Vous avez saisi une valeur inattendue. Reessayez...") 
        sleep(2)
        return main()

main()