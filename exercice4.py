#  Demander une phrase à l'utilisateur
phrase = input("Entrez une phrase : ")

#  le nombre de mots
mots = phrase.split()
nombre_mots = len(mots)

# le mot le plus long
mot_plus_long = mots[0]
for mot in mots:
    if len(mot) > len(mot_plus_long):
        mot_plus_long = mot

# si la phrase est un palindrome
phrase_sans_espace = phrase.replace(" ", "").lower()
if phrase_sans_espace == phrase_sans_espace[::-1]:
    palindrome = True
else:
    palindrome = False

# résultats
print("Nombre de mots :", nombre_mots)
print("Mot le plus long :", mot_plus_long)
print("Palindrome :", palindrome)