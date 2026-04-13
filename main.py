from crud_db import connecter_db

connexion = connecter_db()
print("Connexion réussie via config.json")
connexion.close()
print("Connexion fermée")