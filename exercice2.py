#Fonction calcul_moyenne(liste_notes)
def calcul_moyenne (liste_notes):
    if len (liste_notes) == 0:
        return 0
    Som = sum(liste_notes)
    Moy = Som / len(liste_notes)
    return Moy
#Attribution des mentions
def mention (Moy):
    if Moy < 10:
       return "Ajourné"
    elif Moy < 12:
        return "Passable"
    elif Moy <14:
        return "Bien"
    else:
        return "Tres Bien"
    
#Test avec les listes
notes1 =[10,14,9]
notes2 =[18,4,12]
notes3 =[16,15,18]
notes4 =[8,10,7]
notes5 =[3,20,6]

listes =[notes1, notes2, notes3, notes4, notes5]
for notes in listes:
    Moy = calcul_moyenne(notes)
    ment = mention(Moy)
    print(f"Notes : {notes}")
    print(f"Moyenne :{Moy:2f}")
    print(f"Mention :{ment}")
    print ("-" * 45)



