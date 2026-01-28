#Demande de nom et age
nom = input(f"\nVotre nom :")
age = input("Votre age")
if age.isdigit():
   age = int(age)
   if age < 18 :
    print("vous etes mineur")
   else:
    print("vous etes majeur")
else:
  print("veillez ressaisir votre age")
   #Affichage de nombre paire
for nombre in range(1,101) :
  if nombre % 2 == 0 :
   print("voilà les nombres paires:", nombre)