# --- 1. CONFIGURATION ---
notes = []
nombre_de_notes = int(input("Combien de notes veux-tu saisir ? "))

# --- 2. SAISIE DES NOTES (avec float pour les virgules) ---
for i in range(nombre_de_notes):
    # On utilise float() au lieu de int() ici !
    note = float(input(f"Entre la note n°{i + 1} : "))
    notes.append(note)

# --- 3. AFFICHAGE ET CALCULS ---
print("\n--- Récapitulatif ---")
print("Notes saisies :", notes)

somme = 0
for n in notes:
    somme += n  # Correction de l'erreur : on utilise bien 'n' et pas 'n2'

moyenne = somme / len(notes)

# --- 4. BONUS (Meilleure et moins bonne note) ---
plus_haute = notes[0]
plus_basse = notes[0]

for n in notes:
    if n > plus_haute:
        plus_haute = n
    if n < plus_basse:
        plus_basse = n

# --- 5. RÉSULTATS ---
print(f"Somme totale : {somme}")
print(f"Moyenne : {moyenne:.2f}/20")
print(f"Meilleure note : {plus_haute}")
print(f"Moins bonne note : {plus_basse}")

if moyenne < 10:
    print("Résultat : Insuffisant")
elif 10 <= moyenne < 14:
    print("Résultat : Assez bien")
else:
    print("Résultat : Très bien")