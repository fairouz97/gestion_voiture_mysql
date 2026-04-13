from voiture import Voiture
from crud_db import ajouter_voiture, supprimer_voiture, recuperer_voitures, modifier_voiture


# 🔹 Ajouter plusieurs voitures
v1 = Voiture("BMW", "X5", 2022, 50000)
v2 = Voiture("Audi", "A4", 2021, 30000)

ajouter_voiture(v1)
ajouter_voiture(v2)

# 🔹 Afficher les voitures
print("Liste des voitures :")
voitures = recuperer_voitures()

for v in voitures:
    voiture = Voiture(v[1], v[2], v[3], float(v[4]), v[0])
    voiture.afficher_voiture()

# 🔹 Modifier une voiture (id = 1)
v_modifiee = Voiture("Audi", "A6", 2023, 35000, 1)
modifier_voiture(v_modifiee)

# 🔹 Afficher après modification
print("Après modification :")
voitures = recuperer_voitures()

for v in voitures:
    voiture = Voiture(v[1], v[2], v[3], float(v[4]), v[0])
    voiture.afficher_voiture()

# 🔹 Supprimer une voiture (id = 2)
supprimer_voiture(2)

# 🔹 Afficher après suppression
print("Après suppression :")
voitures = recuperer_voitures()

for v in voitures:
    voiture = Voiture(v[1], v[2], v[3], float(v[4]), v[0])
    voiture.afficher_voiture()