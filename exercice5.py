
#  fichier notes.txt et écriture des notes
fichier_notes = open("notes.txt", "w")
fichier_notes.write("12\n14\n10\n16\n8")
fichier_notes.close()

# Lecture du fichier notes.txt
fichier_notes = open("notes.txt", "r")

notes = []
for ligne in fichier_notes:
    note = float(ligne.strip())
    notes.append(note)

fichier_notes.close()

#  Calcul de la moyenne
moyenne = sum(notes) / len(notes)

# Écriture du résultat dans resultat.txt
fichier_resultat = open("resultat.txt", "w")
fichier_resultat.write("La moyenne des notes est : " + str(moyenne))
fichier_resultat.close()

# Affichage à l'écran
print("Notes :", notes)
print("Moyenne :", moyenne)
print("Résultat enregistré dans resultat.txt")