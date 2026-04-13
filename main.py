from voiture import Voiture
from crud_db import ajouter_voiture

v1 = Voiture("BMW", "X5", 2022, 50000)
v2 = Voiture("Audi", "A4", 2021, 30000)

ajouter_voiture(v1)
ajouter_voiture(v2)