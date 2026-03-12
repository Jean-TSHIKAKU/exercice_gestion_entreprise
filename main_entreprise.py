from time import sleep
from datetime import datetime as dt
from os import system
from random import randint
import platform
import json

def nettoyer():
    if platform.system().lower() == "windows":
        system("cls")
    else:
        system("clear")

class operation:
    def __init__(self):
        if platform.system().lower() != "windows":
            self.info_bdd = "datas/ENTREPRISE_database.json"
            self.info_entreprise = "datas/ENTREPRISE_table_Info_entreprise.json"
            self.clients = "datas/ENTREPRISE_table_Client.json"
            self.fournisseurs = "datas/ENTREPRISE_table_Fournisseur.json"
            self.fiche_Paie = "datas/ENTREPRISE_table_Fiche_Paie.json"
            self.panier = "datas/ENTREPRISE_table_Panier.json"
            self.finance = "datas/ENTREPRISE_table_Finance.json"
            self.personnel = "datas/ENTREPRISE_table_Personnel.json"
            self.produit = "datas/ENTREPRISE_table_Produit.json"
            self.facture = "datas/ENTREPRISE_table_Facture.json"
            self.paiement = "datas/ENTREPRISE_table_Paiement.json"
        else:
            self.info_bdd = "datas\\ENTREPRISE_database.json"
            self.info_entreprise = "datas\\ENTREPRISE_table_Info_entreprise.json"
            self.clients = "datas\\ENTREPRISE_table_Client.json"
            self.fournisseurs = "datas\\ENTREPRISE_table_Fournisseur.json"
            self.fiche_Paie = "datas\\ENTREPRISE_table_Fiche_Paie.json"
            self.panier = "datas\\ENTREPRISE_table_Panier.json"
            self.finance = "datas\\ENTREPRISE_table_Finance.json"
            self.personnel = "datas\\ENTREPRISE_table_Personnel.json"
            self.produit = "datas\\ENTREPRISE_table_Produit.json"
            self.facture = "datas\\ENTREPRISE_table_Facture.json"
            self.paiement = "datas\\ENTREPRISE_table_Paiement.json"
    
    def attendre(self):
        passer = int(input("\nVoulez-vous mintenant continuer ? \n\t(1) OUI \n\t(2) Pas encore \n>>>>>> "))
        if passer == 1:
            return self.main()
        else:
            return self.attendre()
    
    def consulter(self, fichier):
        try: 
            with open(fichier, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
                print("Chargement terminé.")
                return self.data
        except FileNotFoundError:
            print("La base des données n'est pas accessible pour le moment. Contactez le service client de l'entreprise pour une maintenance.")
            return ""
        except json.decoder.JSONDecodeError:
            print("Catastrophe ! La base des données a été reinitialiser. Contctez le service client de l'entreprise.")
            return ""

    def valider(self):
        mdp = input("Entrez le code de sécurité pour effectuer cette opération :  ")
        self.dec = ""
        datas = self.consulter(self.info_bdd)
        code = datas[1]['mdp']
        t = 0
        if mdp == code:
            self.dec = "Accès autorisé"
            print(self.dec)
            sleep(1)
        else:
            while True:
                t += 1
                sleep(0.5)
                nettoyer()
                mdp = input(f"{t}e tentative. Vous avez fourni un code de sécurité érroné, reéssayez pour garantir votre opération :  ")
                if t == 3:
                    sleep(0.5)
                    nettoyer()
                    self.dec = "Accès interdit"
                    print(f"{self.dec}. Vous n'êtes pas garanti à effetuer cette opération.")
                    sleep(1.5)
                    break
                        
                if code == mdp:
                    sleep(1)
                    nettoyer()
                    self.dec = "Accès autorisé"
                    print(self.dec)
                    sleep(1)
                    break
        return self.dec

    def afficher(self,fichier):
        nettoyer()
        datas = self.consulter(fichier)
        print(f"Lecture dans la table {fichier}")
        sleep(2)
        nettoyer()
        if fichier == self.info_entreprise:
            print(f"Voici les infos disponibles sur cette entreprise \n {'*'*20}")
            for i in datas['data']:
                print(f"\n\tIDENTIFIANT : {i['identr']} \n\t\tDENOMINATION : {i['denomination']} \n\t\tSIEGE SOCIAL : {i['siege_social']} \n\t\tADRESSES : \n\t\t\tPHYSIQUE : {i['adresse']} \n\t\t\tELECTRONIUES : {i['num_tel']} / {i['e-mail']} \n\t\tDATE DE CREATION : {i['date_creation']} \n{'-'*50}")
                sleep(0.5)
        elif fichier == self.clients:
            v = self.valider()
            if v != "Accès autorisé":
                return self.main()
            else:
                sleep(1)
                nettoyer()
                print(f"Voici les infos disponibles sur tous nos clients \n {'*'*30}")
                for i in datas['data']:
                    print(f"\n\tIDENTIFIANT : {i['idclient']} \n\t\tNOMS : {i['noms']} \n\t\tGENRE : {i['genre']} \n\t\tAGE : {dt.now().year - int(i['date_naiss'])} ans \n{'-'*50}")
                    sleep(0.5)
        elif fichier == self.fournisseurs:
            v = self.valider()
            if v != "Accès autorisé":
                return self.main()
            else:
                sleep(1)
                nettoyer()
                print(f"\nVoici les infos disponibles sur tous nos fournisseurs \n {'*'*30}")
                for i in datas['data']:
                    print(f"\n\tIDENTIFIANT : {i['idfourn']} \n\t\tNOMS : {i['noms']} \n\t\tGENRE : {i['genre']} \n\t\tAGE : {dt.now().year - int(i['annee_nais'])} ans \n{'-'*50}")
                    sleep(0.5)
        elif fichier == self.produit:
            print(f"\nVoici les infos disponibles sur tous nos produits \n {'*'*30}")
            for i in datas['data']:
                print(f"\n\tIDENTIFIANT : {i['idprod']} \n\t\tNOM OU MARQUE : {i['nom_marque']} \n\t\tVERSION : {i['version']} \n\t\tPRIX UNITAIRE : {i['prix_u']} \n\t\tSTOCK DISPONIBLE : {i['stock_dispo']} \n\t\tDATE DE FABRICATION : {i['date_fab']} \n\t\tDATE D'EXPIRATION : {i['date_exp']} \n\t\tTYPE DE PRODUIT : {i['type_pro']} \n\t\tCATEGORIE DU PRODUIT : {i['categorie_pro']}\n\t{'-'*50}")
                sleep(0.5)
        elif fichier == self.personnel:
            v = self.valider()
            if v != "Accès autorisé":
                return self.main()
            else:
                sleep(1)
                nettoyer()
                print(f"\nVoici les infos disponibles sur tous nos personnels \n {'*'*30}")
                for i in datas['data']:
                    print(f"\n\tMATRICULE : {i['matricule']} \n\t\tNOM : {i['nom']} \n\t\tPRENOM : {i['prenom']} \n\t\tGENRE : {i['genre']} \n\t\tAGE : {dt.now().year - int(i['date_naiss'][:4])} ans  \n\t\tNUMERO TELEPHONE : {i['num_tel']} \n\t\tADRESSE : {i['adresse']} \n\t\tFONCTION : {i['fonction']} \n\t\tDUREE DU CONCTRAT : {i['duree_contrat']} \n\t{'-'*50}")
                    sleep(0.5)
        else:
            print("Les données que vous recherchez ne sont pas disponibles dans nos bases des données.")
        
        self.attendre()
    
    def rechercher(self, fichier):
        nettoyer()
        datas = self.consulter(fichier)
        trouve = False
        verif = int(input("Par quel moyen voulez-vous faire votre recherche ? \n\t(1) Par l'id ou le matricule \n\t(2) Par le nom \n>>>>>>  "))

        id_r, nom_r = ""

        if verif == 1:
            id_r = input("Entrez l'id ou le matricule de ce (celui) que vous recherchez :  ").upper()
        else:
            nom_r = input("Entrez le nom (marque) de ce (celui) que vous cherchez :  ").upper()
        
        sleep(1)
        nettoyer()
        if fichier == self.clients:
            v = self.valider()
            if v != "Accès autorisé":
                return self.main()
            else:
                sleep(1)
                nettoyer()
                for i in datas['data']:
                    if len(id_r) > len(nom_r):    
                        if i['idclient'].upper() == id_r:
                            print(f"Voici les infos disponibles sur le client matriculé {id_r} \n {'*'*30}")
                            trouve = True
                            print(f"\n\tIDENTIFIANT : {i['idclient']} \n\t\tNOMS : {i['noms']} \n\t\tGENRE : {i['genre']} \n\t\tAGE : {dt.now().year - int(i['date_naiss'])} ans \n{'-'*50}")
                            sleep(0.5)
                        if not trouve:
                            print(f"L'identifiant {id_r} ne correspond à aucun client.")

                    else:
                        donnees = []
                        print(f"Voici les infos disponibles sur le client du nom de {nom_r} \n {'*'*30}")
                        for j in nom_r.upper().split(' '):
                            for h in i['noms'].upper().split(' '):
                                if j in h:
                                    trouve = True
                                    for k in donnees:
                                        if i['idprod'] == k['idprod']:
                                            ex = True
                                    if not ex:
                                        donnees.append(i)
                        if trouve:
                            for o in donnees:
                                print(f"\n\tIDENTIFIANT : {o['idclient']} \n\t\tNOMS : {o['noms']} \n\t\tGENRE : {o['genre']} \n\t\tAGE : {dt.now().year - int(o['date_naiss'])} ans \n{'-'*50}")
                                sleep(0.5)
                        else:
                            print(f"Le client du nom de {nom_r} n'a pas été retrouvé. Vérifiez l'orthographe et reessayez.")
        elif fichier == self.fournisseurs:
            v = self.valider()
            if v != "Accès autorisé":
                return self.main()
            else:
                sleep(1)
                nettoyer()
                for i in datas['data']:
                    if len(id_r) > len(nom_r):
                        if i['idfourn'].upper() == id_r:
                            print(f"\nVoici les infos disponibles sur le fournisseur matriculé {id_r} \n {'*'*30}")
                            trouve = True
                            print(f"\n\tIDENTIFIANT : {i['idfourn']} \n\t\tNOMS : {i['noms']} \n\t\tGENRE : {i['genre']} \n\t\tAGE : {dt.now().year - int(i['annee_nais'])} ans \n{'-'*50}")
                            sleep(0.5)
                    else:
                        donnees = []
                        print(f"\nVoici les infos disponibles sur le fournisseur du nom de {nom_r} \n {'*'*30}")
                        for j in nom_r.upper().split(' '):
                            for h in i['noms'].upper().split(' '):
                                if j in h:
                                    trouve = True
                                    for k in donnees:
                                        if i['idprod'] == k['idprod']:
                                            ex = True
                                    if not ex:
                                        donnees.append(i)
                        if trouve:
                            for o in donnees:
                                print(f"\n\tIDENTIFIANT : {o['idfourn']} \n\t\tNOMS : {o['noms']} \n\t\tGENRE : {o['genre']} \n\t\tAGE : {dt.now().year - int(o['annee_nais'])} ans \n{'-'*50}")
                                sleep(0.5)
        elif fichier == self.produit:
            for i in datas['data']:
                if len(id_r) > len(nom_r):
                    if i['idprod'].upper() == id_r:
                        print(f"\nVoici les infos disponibles sur le produit identifié par {id_r} \n {'*'*30}")
                        trouve = True
                        print(f"\n\tIDENTIFIANT : {i['idprod']} \n\t\tNOM OU MARQUE : {i['nom_marque']} \n\t\tVERSION : {i['version']} \n\t\tPRIX UNITAIRE : {i['prix_u']} \n\t\tSTOCK DISPONIBLE : {i['stock_dispo']} \n\t\tDATE DE FABRICATION : {i['date_fab']} \n\t\tDATE D'EXPIRATION : {i['date_exp']} \n\t\tTYPE DE PRODUIT : {i['type_pro']} \n\t\tCATEGORIE DU PRODUIT : {i['categorie_pro']}\n\t{'-'*50}")
                        sleep(0.5)
                    if not trouve:
                        print(f"L'identifiant {id_r} ne correspond à aucun produit. Veillez revoir l'orthographe ou essayez avec un autre moyen.")
                else:
                    donnees = []
                    ex = False
                    print(f"\nVoici les infos disponibles sur le produit nommé ou de la marque {nom_r} \n {'*'*30}")
                    for j in nom_r.upper().split(' '):
                        for h in i['nom_marque'].upper().split(' '):
                            if j in h:
                                trouve = True
                                for k in donnees:
                                    if i['idprod'] == k['idprod']:
                                        ex = True
                                if not ex:
                                    donnees.append(i)
                    if trouve:
                        for d in donnees:
                            print(f"\n\tIDENTIFIANT : {d['idprod']} \n\t\tNOM OU MARQUE : {d['nom_marque']} \n\t\tVERSION : {d['version']} \n\t\tPRIX UNITAIRE : {d['prix_u']} \n\t\tSTOCK DISPONIBLE : {d['stock_dispo']} \n\t\tDATE DE FABRICATION : {d['date_fab']} \n\t\tDATE D'EXPIRATION : {d['date_exp']} \n\t\tTYPE DE PRODUIT : {d['type_pro']} \n\t\tCATEGORIE DU PRODUIT : {d['categorie_pro']}\n\t{'-'*50}")
                            sleep(0.5)
        elif fichier == self.personnel:
            v = self.valider()
            if v != "Accès autorisé":
                return self.main()
            else:
                sleep(1)
                nettoyer()
                for i in datas['data']:
                    if len(id_r) > len(nom_r):
                        if i['matricule'].upper() == id_r:
                            print(f"\nVoici les infos disponibles sur le personnel matriculé {id_r} \n {'*'*30}")
                            trouve = True
                            print(f"\n\tMATRICULE : {i['matricule']} \n\t\tNOM : {i['nom']} \n\t\tPRENOM : {i['prenom']} \n\t\tGENRE : {i['genre']} \n\t\tAGE : {dt.now().year - int(i['date_naiss'][:4])} ans  \n\t\tNUMERO TELEPHONE : {i['num_tel']} \n\t\tADRESSE : {i['adresse']} \n\t\tFONCTION : {i['fonction']} \n\t\tDUREE DU CONCTRAT : {i['duree_contrat']} \n\t{'-'*50}")
                            sleep(0.5)
                    else:
                        donnees = []
                        ex = False
                        print(f"\nVoici les infos disponibles sur le personnel matriculé {id_r} \n {'*'*30}")
                        for j in nom_r.upper().split(' '):
                            for h in (i['nom'].upper(), i['prenom'].upper()):
                                if j == h:
                                    trouve = True
                                    for k in donnees:
                                        if i['matricule'] == k['matricule']:
                                            ex = True
                                    if not ex:
                                        donnees.append(i)
                        if trouve:
                            for d in donnees:
                                print(f"\n\tMATRICULE : {d['matricule']} \n\t\tNOM : {d['nom']} \n\t\tPRENOM : {d['prenom']} \n\t\tGENRE : {d['genre']} \n\t\tAGE : {dt.now().year - int(d['date_naiss'][:4])} ans  \n\t\tNUMERO TELEPHONE : {d['num_tel']} \n\t\tADRESSE : {d['adresse']} \n\t\tFONCTION : {d['fonction']} \n\t\tDUREE DU CONCTRAT : {d['duree_contrat']} \n\t{'-'*50}")
                                sleep(0.5)
                        else:
                            print(f"Le nom (s) {nom_r} ne correspond à aucun personnem de notre entreprise.")
        else:
            print("Les données que vous recherchez ne sont pas disponibles dans nos bases des données.")
        
        self.attendre()
    
    def enregistrer(self):
        choix = int(input("Quel enregistrement voulez-vous effectuer ? \n\t(1) Facture \n\t(2) Recrutement \n\t(3) Annuler l'enregistrement \n>>>>>  "))
        nettoyer()

        if choix == 1:
            type_fact = ""
            t_f = int(input("Quel type de facture voulez-vous enregistrer ? \n\t(1) D'achat \n\t(2) D'achat de vente \n>>>>>>  "))
            if t_f == 1:
                type_fact = "Achat"
            else:
                type_fact = "Vente"

                    
    def main(self):
        oper = operation()
        nettoyer()
        print(f"{'*'*10} Bienvenue dans le gestionnaire de stock {'*'*10}")
        sleep(2)
        choix = int(input("Faites un choix : \n\t(1) Voir les infos \n\t(2) Acheter \n\t(3) Commander \n\t(4) Quitter la boutique \n\n===> "))

        if choix == 1:
            sleep(1)
            nettoyer()
            b = int(input("Que voulez-vous voir ? \n\t(1) Les infos de l'entreprise \n\t(2) Les clients \n\t(3) Les fournisseurs \n\t(4) Les produits \n\t(5) Les personnels \n\t(6) Annuler l'opération \n>>>>> "))
            if b == 1:
                oper.afficher(self.info_entreprise)
            elif b == 2:
                oper.afficher(self.clients)
            elif b == 3:
                oper.afficher(self.fournisseurs)
            elif b == 4:
                oper.afficher(self.produit)
            elif b == 5:
                oper.afficher(self.personnel)
            elif b == 6:
                print("Annulation de l'opértion et retour au menu principal ...")
                sleep(2)
            else:
                print("Valeur inattendue. Retour au menu principal...")
                sleep(2)
                
        
        if choix == 2:
            print("Que voulez-vous acheter ? ")
            sleep(2)
            nettoyer()

        if choix == 3:
            print("Passer votre commande : ")
            sleep(2)
            nettoyer()

        if choix == 4:
            print("Au-revoir ! ")
            sleep(2)
            nettoyer()

        if choix > 4 or choix < 1:
            print("Mauvaise saisie.")
            sleep(1)
            nettoyer()

            return self.main()

lanceur = operation()
lanceur.main()