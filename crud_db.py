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

    sql = "SELECT * FROM voiture"
    curseur.execute(sql)

    resultats = curseur.fetchall()

    curseur.close()
    connexion.close()

    return resultats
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