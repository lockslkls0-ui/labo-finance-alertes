import json, os

guides = {
    "express": (
        "⚡ GUIDE EXPRESS — L'ESSENTIEL DE LA BOURSE EN 5 MINUTES\n"
        "====================================================================\n\n"
        "1. QU'EST-CE QU'UNE ACTION ?\n"
        "   • Quand tu achètes une action (ex : Airbus ou Apple), tu achètes une minuscule part de l'entreprise.\n"
        "   • Si l'entreprise vend beaucoup de produits et fait des bénéfices, sa valeur monte.\n"
        "   • Si elle s'endette trop ou perd de l'argent (comme Eramet actuellement), le prix de son action chute.\n\n"
        "2. COMMENT LIRE LE TABLEAU DU SCANNER (BOUTON 3) ?\n"
        "   • PRIX : Le prix actuel d'une action (en Euros pour '.PA', en Dollars pour les actions US).\n"
        "   • SOLIDITÉ : Vérifie si l'entreprise a plus d'argent en caisse que de dettes.\n"
        "     - 🟢 SOLIDE : Entreprise saine et rentable.\n"
        "     - 🟡 MOYEN : Entreprise rentable mais endettée.\n"
        "     - 🔴 FRAGILE : Attention, pertes financières ou dettes très lourdes.\n"
        "   • RSI 14J (Indicateur de vitesse de 0 à 100) :\n"
        "     - Sous 35 (🟢 Zone Achat) : L'action a beaucoup baissé ces derniers jours, elle est peut-être bradée.\n"
        "     - Entre 35 et 70 (⚪ Neutre) : Le prix évolue normalement.\n"
        "     - Au-dessus de 70 (🔴 Zone Haute) : L'action a très vite monté, risque de baisse prochaine.\n\n"
        "3. LA RÈGLE D'OR DES 2 FEUX VERTS :\n"
        "   • Ne regarde jamais un prix bas tout seul ! Un prix bas sur une entreprise 🔴 FRAGILE est souvent un piège.\n"
        "   • Un bon signal d'étude combine : 🟢 SOLIDE + 🟢 Zone Achat (RSI < 35).\n\n"
        "4. PROTÉGER SON CAPITAL (STOP-LOSS & DIVERSIFICATION) :\n"
        "   • Stop-Loss (-5 %) : En simulation, si une action baisse de 5 %, le robot coupe la position pour éviter une catastrophe.\n"
        "   • Diversification : On répartit toujours son capital sur plusieurs entreprises (Bouton 5) plutôt que tout miser sur une seule.\n"
    ),
    "academie": (
        "🎓 ACADÉMIE BOURSE COMPLÈTE — COMPRENDRE TOUTE LA MÉCANIQUE\n"
        "====================================================================\n\n"
        "CHAPITRE 1 : COMMENT FONCTIONNE LE PRIX EN BOURSE ?\n"
        "• La bourse (Euronext Paris, NASDAQ à New York) est un grand marché d'occasion permanent.\n"
        "• Il n'y a pas de prix fixé par une banque : le prix affiché est simplement le montant du dernier échange entre un acheteur et un vendeur.\n"
        "• S'il y a plus d'acheteurs que de vendeurs, le prix monte. S'il y a plus de vendeurs (panique, mauvaise nouvelle), le prix baisse.\n\n"
        "CHAPITRE 2 : LES DEUX MÉTHODES D'ANALYSE DES PROFESSIONNELS\n"
        "1) L'Analyse Fondamentale (La santé réelle de la société) :\n"
        "   • On regarde la Trésorerie (cash disponible), les Dettes et la Marge Nette (bénéfice réel sur 100 € de ventes).\n"
        "   • Exemple concret dans ton scanner : TotalEnergies (TTE.PA) a 10,46 % de marge nette -> 🟢 SOLIDE. Eramet (ERA.PA) a -17,3 % de marge -> 🔴 FRAGILE.\n\n"
        "2) L'Analyse Technique (L'étude des courbes et graphiques — Bouton 2) :\n"
        "   • Support (ligne verte) : Le prix plancher où les acheteurs ont l'habitude de revenir.\n"
        "   • Résistance (ligne rouge) : Le prix plafond où les investisseurs vendent pour encaisser leurs gains.\n"
        "   • Moyenne Mobile 20 jours (ligne orange) : La tendance moyenne du mois écoulé. Si le prix bleu passe au-dessus, la tendance est haussière.\n\n"
        "CHAPITRE 3 : COMMENT FONCTIONNE LE SIMULATEUR DE BOT (BOUTON 4) ?\n"
        "• Le simulateur remonte 6 mois en arrière sur les vrais cours historiques avec 1 000 000 F CFP fictifs.\n"
        "• Dès que le RSI passe sous 35, il simule un achat.\n"
        "• Il surveille ensuite chaque jour : si le gain atteint +10 % (Take-Profit) ou si la perte atteint -5 % (Stop-Loss), il vend automatiquement.\n"
        "• Exemple sur Apple (AAPL) que tu viens de lancer : il a coupé une perte à -6,51 %, puis pris deux gains à +10,18 % et +6,51 %, terminant à 1 097 127 F (+9,71 %).\n\n"
        "CHAPITRE 4 : POURQUOI AUCUN ROBOT N'EST INFAILLIBLE ?\n"
        "• Les calculs mathématiques analysent le passé, mais ne peuvent pas deviner une grève, une guerre, un scandale ou une crise économique demain matin.\n"
        "• Si une mauvaise nouvelle tombe la nuit, l'action peut ouvrir le matin à -15 % d'un coup, sautant par-dessus le Stop-Loss de -5 %.\n"
    ),
    "regles": (
        "⚖️ RÈGLES, FIABILITÉ DES DONNÉES & SÉCURITÉ DE L'APPLICATION\n"
        "====================================================================\n\n"
        "1. LES DONNÉES SONT-ELLES RÉELLES ?\n"
        "   • OUI : Tous les prix, bilans comptables et graphiques proviennent en direct des flux financiers publics de Yahoo Finance.\n"
        "   • Décalage : Sur certaines places boursières (comme Euronext Paris '.PA'), le cours peut avoir un léger décalage de 15 minutes par rapport à la salle de marché.\n"
        "   • Les données de bilan (dettes, trésorerie) sont mises à jour chaque trimestre lors des publications officielles des entreprises.\n\n"
        "2. LES RÉSULTATS DU SIMULATEUR GARANTISSENT-ILS DES GAINS EN VRAI ?\n"
        "   • NON : En finance, les performances passées ne garantissent jamais les performances futures.\n"
        "   • De plus, dans la réalité, un courtier prélève des frais de transaction (courtages et taxes) à chaque achat et chaque vente.\n\n"
        "3. SÉCURITÉ & ISOLATION BANCAIRE :\n"
        "   • Cette application est un outil strictement éducatif et analytique.\n"
        "   • Elle ne contient aucune connexion bancaire, ne demande aucun mot de passe financier et ne peut passer aucun ordre réel.\n"
    )
}

p = os.path.expanduser("~/labo_finance/donnees/guides_pedagogiques.json")
os.makedirs(os.path.dirname(p), exist_ok=True)
json.dump(guides, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("✔ Guides pédagogiques complets générés avec succès !")
