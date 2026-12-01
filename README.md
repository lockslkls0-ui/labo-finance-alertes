# 📊 Labo Finance & Alertes v1.0 Pro

Outil modulaire sous Linux d'analyse fondamentale, graphique technique vectoriel, simulation en capital fictif (*Backtest*) et alertes de seuils critiques.

## 🛡️ Transparence & Sécurité
* **0 accès bancaire :** Aucune connexion à un courtier ou compte réel.
* **Usage éducatif et analytique :** Calculs basés sur des flux publics (`yfinance`) pour apprendre et simuler sans risque financier.

## 🧩 Architecture
* `app_trading_labo.py` : Interface graphique principale (`tkinter`).
* `modules/sonde_entreprise.py` : Analyse comptable (Trésorerie vs Dettes, marge nette, support/résistance 30j).
* `modules/graphique_cours.py` : Courbe vectorielle sur 6 mois avec Moyenne Mobile 20j, Support et Résistance.
* `modules/scanner_marche.py` : Scanner comparatif multi-entreprises avec archivage CSV.
* `modules/simulateur_bot.py` : Moteur de simulation Backtest (RSI 14j, Stop-Loss -5 %, Take-Profit +10 %).
* `modules/alerte_seuil.py` : Détection de recul critique et notification bureau Linux (`notify-send`).
* `super_audit_finance.py` : Banc de test automatisé en 5 étapes.
* `export_integral_finance.sh` : Générateur de sauvegarde horodatée complète.
