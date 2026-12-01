#!/usr/bin/env bash
DATE_H=$(date +"%Y-%m-%d_%Hh%M")
BUREAU=$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")
[ ! -d "$BUREAU" ] && BUREAU="$HOME/Bureau"

OUT_DIR="$BUREAU/Export_Labo_Finance_${DATE_H}"
mkdir -p "$OUT_DIR"

F_CODE="$OUT_DIR/1_INTEGRALITE_SCRIPTS_LABO_FINANCE.txt"
F_ROAD="$OUT_DIR/2_FEUILLE_DE_ROUTE_ET_ARCHITECTURE.md"

cat << 'EOM' > "$F_ROAD"
# 📊 FEUILLE DE ROUTE & ARCHITECTURE — LABO FINANCE & ALERTES
**Créateur :** lockslkls | **Système :** Linux (Core i3 / 8 Go RAM) | **Mode :** Analyse, Simulation Fictive & Alertes Seuils

## ✅ PHASE 1 : SOCLE & MODULES ACTIFS (VALIDÉ)
* **Architecture modulaire (`~/labo_finance/`) :** Dossiers `modules/`, `donnees/`, `logs/`.
* **Module 1 (`modules/sonde_entreprise.py`) :** Récupération temps réel des cours, support/résistance 30j, trésorerie, dettes, marge nette et verdict de solidité.
* **Module 2 (`modules/simulateur_bot.py`) :** Moteur de simulation Backtest sur 6 mois avec capital fictif (1 000 000 F CFP), calcul du RSI (14j), Stop-Loss (-5 %) et Take-Profit (+10 %).
* **Module 3 (`modules/alerte_seuil.py`) :** Surveillance des points hauts/supports et envoi de notifications Linux (`notify-send`) en cas de recul critique.
* **Interface Graphique (`app_trading_labo.py`) :** Tableau de bord centralisé avec raccourcis rapides et guide d'apprentissage intégré.
* **Super-Audit (`super_audit_finance.py`) :** Banc de test en 5 étapes (arborescence, compilation Python, dépendances, test réseau et sécurité).

## 🚀 PHASE 2 : PROCHAINES AMÉLIORATIONS (ÉDUCATIF & ALERTES)
* **Palier 2.1 — Scanner Multi-Entreprises (Watchlist) :** Analyser automatiquement une liste de 20 sociétés (CAC 40, Tech US, Matières premières) pour classer les meilleures solidités financières.
* **Palier 2.2 — Journal de Bord des Alertes (`logs/historique_alertes.csv`) :** Archiver chaque signal détecté avec date, prix et indicateur RSI pour suivre la précision des seuils dans le temps.
* **Palier 2.3 — Graphique Visuel des Cours & Seuils :** Afficher la courbe des prix sur 6 mois avec les lignes horizontales de Support, Résistance et Alertes.
EOM

echo "=== LABO FINANCE & ALERTES — INTÉGRALITÉ ABSOLUE DU CODE ($DATE_H) ===" > "$F_CODE"
find "$HOME/labo_finance" -type f \( -name "*.py" -o -name "*.sh" -o -name "*.md" -o -name "*.json" \) | sort | while read -r f; do
    echo -e "\n====================================================================" >> "$F_CODE"
    echo "FICHIER : $f | DATE : $DATE_H" >> "$F_CODE"
    echo -e "====================================================================\n" >> "$F_CODE"
    cat "$f" >> "$F_CODE"
done

zenity --info --title="📂 Export Labo Finance" --text="✅ Export intégral généré sur ton Bureau !\n\nDossier : Export_Labo_Finance_${DATE_H}\n• 1_INTEGRALITE_SCRIPTS_LABO_FINANCE.txt\n• 2_FEUILLE_DE_ROUTE_ET_ARCHITECTURE.md" --width=440 2>/dev/null
nemo "$OUT_DIR" >/dev/null 2>&1 &
