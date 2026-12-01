print("=== Calculateur Éducatif de Santé Financière ===")

actifs = float(input("Total des actifs de l'entreprise : "))
dettes = float(input("Total des dettes : "))
benefices = float(input("Bénéfices annuels : "))

ratio_solidite = (actifs - dettes) / actifs
print(f"Ratio de solidité : {ratio_solidite:.2f}")

if ratio_solidite > 0.5:
    print("Résultat : L'entreprise a plus d'actifs que de dettes.")
else:
    print("Résultat : Attention, niveau d'endettement élevé.")
