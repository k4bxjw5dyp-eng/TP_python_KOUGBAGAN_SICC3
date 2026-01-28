#Liste étudiant
etudiants =[
    {"nom": "Yolande", "age": 20, "moyenne": 11},
    {"nom": "Kpèzorr", "age": 23, "moyenne": 8},
    {"nom": "Kanklo", "age": 18, "moyenne": 17},
    {"nom": "Abdel", "age": 9 ,"moyenne": 9},

]
print("Etudiants admis :")
for étudiant in etudiants:
    if étudiant["moyenne"] >= 10:
        print(f"-{étudiant['nom']} ({étudiant['moyenne']})")
som = 0
for étudiant in etudiants:
    som += étudiant["moyenne"]
moyenne_general = som / len(étudiant)
print(f"moyenne generale de la salle :{moyenne_general:.2f}")