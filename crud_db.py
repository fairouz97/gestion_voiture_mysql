import mysql.connector
import json


def connecter_db():
    with open("config.json", "r") as fichier:
        config = json.load(fichier)

    connexion = mysql.connector.connect(**config)
    return connexion
from crud_db import connecter_db

connexion = connecter_db()
print("Connexion réussie via config.json")
connexion.close()
print("Connexion fermée")

from voiture import Voiture


def ajouter_voiture(voiture):
    connexion = connecter_db()
    curseur = connexion.cursor()

    curseur.execute("""
        CREATE TABLE IF NOT EXISTS voiture (
            id INT AUTO_INCREMENT PRIMARY KEY,
            marque VARCHAR(50),
            modele VARCHAR(50),
            annee INT,
            prix DECIMAL(10,2)
        )
    """)

    requete = """
        INSERT INTO voiture (marque, modele, annee, prix)
        VALUES (%s, %s, %s, %s)
    """
    valeurs = (voiture.marque, voiture.modele, voiture.annee, voiture.prix)

    curseur.execute(requete, valeurs)
    connexion.commit()

    print("Voiture ajoutée")

    curseur.close()
    connexion.close()
def supprimer_voiture(id):
    connexion = connecter_db()
    curseur = connexion.cursor()

    requete = "DELETE FROM voiture WHERE id = %s"
    curseur.execute(requete, (id,))
    connexion.commit()

    print("Voiture supprimée")

    curseur.close()
    connexion.close()
def recuperer_voitures():
    connexion = connecter_db()
    curseur = connexion.cursor()

    curseur.execute("SELECT * FROM voiture")
    resultats = curseur.fetchall()

    liste_voitures = []

    for ligne in resultats:
        voiture = Voiture(
            id=ligne[0],
            marque=ligne[1],
            modele=ligne[2],
            annee=ligne[3],
            prix=ligne[4]
        )
        liste_voitures.append(voiture)

    curseur.close()
    connexion.close()
def modifier_voiture(voiture):
    connexion = connecter_db()
    curseur = connexion.cursor()

    requete = """
        UPDATE voiture
        SET marque = %s, modele = %s, annee = %s, prix = %s
        WHERE id = %s
    """
    valeurs = (voiture.marque, voiture.modele, voiture.annee, voiture.prix, voiture.id)

    curseur.execute(requete, valeurs)
    connexion.commit()

    print("Voiture modifiée")

    curseur.close()
    connexion.close()