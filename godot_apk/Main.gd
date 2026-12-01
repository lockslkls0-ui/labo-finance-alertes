extends Control

var cash = 1000000.0; var mois = 1; var prestige = 0
var actions = {}; var biens = []; var journal = []
var save_path = "user://save_finance_pro_v2.json"

onready var panneau = $PanneauPC
onready var ecran2d = $EcranJeu2D
onready var baie = $EcranJeu2D/Baie25D
onready var hud = $PanneauPC/BarreJeu/HUD
onready var hud2d = $EcranJeu2D/Top2D/HUD2D
onready var sym_in = $PanneauPC/LigneSym/Sym
onready var qte_in = $PanneauPC/LigneSym/Qte
onready var out = $PanneauPC/Scroll/Out
onready var http = $HTTPRequest

var mode_http = "sonde"; var sym_courant = "TTE.PA"
var scan_list = ["TTE.PA", "MC.PA", "AIR.PA", "SAN.PA", "BNP.PA", "ERA.PA", "AAPL", "MSFT", "NVDA", "GOLD"]
var scan_idx = 0; var scan_res = ""
var courbe_box = null; var courbe_w = null

func _ready():
	http.use_threads = true
	appliquer_theme_pc()
	init_courbe()
	ecran2d.visible = false
	panneau.visible = true
	charger()
	maj_hud()

func init_courbe():
	courbe_box = VBoxContainer.new(); courbe_box.visible = false; courbe_box.rect_min_size = Vector2(0, 230)
	var btn_f = Button.new(); btn_f.text = "Fermer le graphique"; btn_f.connect("pressed", self, "fermer_courbe")
	courbe_w = Control.new(); courbe_w.set_script(load("res://CourbeWidget.gd")); courbe_w.size_flags_vertical = SIZE_EXPAND_FILL
	courbe_box.add_child(btn_f); courbe_box.add_child(courbe_w)
	$PanneauPC.add_child(courbe_box); $PanneauPC.move_child(courbe_box, 4)

func fermer_courbe():
	if courbe_box:
		courbe_box.visible = false

func appliquer_theme_pc():
	var bg = ColorRect.new(); bg.color = Color("#0d1117"); bg.anchor_right = 1; bg.anchor_bottom = 1; add_child(bg); move_child(bg, 0)
	var sb_hdr = StyleBoxFlat.new(); sb_hdr.bg_color = Color("#161b22"); sb_hdr.set_corner_radius_all(6)
	$PanneauPC/Scroll.add_stylebox_override("bg", sb_hdr)
	var sb_in = StyleBoxFlat.new(); sb_in.bg_color = Color("#21262d"); sb_in.set_corner_radius_all(5)
	sym_in.add_stylebox_override("normal", sb_in); qte_in.add_stylebox_override("normal", sb_in)
	$PanneauPC/Titre.add_color_override("font_color", Color("#58a6ff"))
	$PanneauPC/SousTitre.add_color_override("font_color", Color("#8b949e"))
	hud.add_color_override("font_color", Color("#3fb950"))
	var cols = {"PanneauPC/Grid12/B1":"#1f6feb","PanneauPC/Grid12/B2":"#0969da","PanneauPC/Grid12/B3":"#8957e5","PanneauPC/Grid12/B4":"#238636","PanneauPC/Grid12/B5":"#2ea043","PanneauPC/Grid12/B6":"#d29922","PanneauPC/Grid12/B7":"#30363d","PanneauPC/Grid12/B8":"#30363d","PanneauPC/Grid12/B9":"#21262d","PanneauPC/Grid12/B10":"#21262d","PanneauPC/Grid12/B11":"#21262d","PanneauPC/Grid12/B12":"#21262d","PanneauPC/BarreJeu/BtnMode2D":"#f59e0b","PanneauPC/BarreJeu/BtnProfil":"#21262d","PanneauPC/BarreJeu/BtnTrav":"#238636","PanneauPC/BarreJeu/BtnAch":"#1f6feb","PanneauPC/BarreJeu/BtnVen":"#da3633","PanneauPC/BarreJeu/BtnBien":"#8957e5"}
	for k in cols.keys():
		var b = get_node_or_null(k)
		if b:
			var sb = StyleBoxFlat.new(); sb.bg_color = Color(cols[k]); sb.set_corner_radius_all(6)
			b.add_stylebox_override("normal", sb); b.add_stylebox_override("hover", sb)
			if cols[k] == "#f59e0b":
				b.add_color_override("font_color", Color("#000000"))

func charger():
	var f = File.new()
	if f.file_exists(save_path):
		f.open(save_path, File.READ); var d = parse_json(f.get_as_text()); f.close()
		if typeof(d) == TYPE_DICTIONARY:
			cash = float(d.get("cash", 1000000.0)); mois = int(d.get("mois", 1)); prestige = int(d.get("prestige", 0)); actions = d.get("actions", {}); biens = d.get("biens", []); journal = d.get("journal", [])

func sauver():
	var f = File.new(); f.open(save_path, File.WRITE)
	f.store_string(to_json({"cash": cash, "mois": mois, "prestige": prestige, "actions": actions, "biens": biens, "journal": journal}))
	f.close(); maj_hud()

func maj_hud():
	var txt = "%d F | M%d | %d pts" % [int(cash), mois, prestige]
	hud.text = txt; hud2d.text = txt; baie.biens = biens; baie.actions = actions

func set_sym(s): sym_in.text = s
func ouvrir_jeu_2d():
	panneau.visible = false
	ecran2d.visible = true
func fermer_jeu_2d():
	ecran2d.visible = false
	panneau.visible = true

func lancer_http(mode, s = ""):
	mode_http = mode
	sym_courant = s if s != "" else sym_in.text.strip_edges().to_upper()
	if sym_courant == "":
		sym_courant = "TTE.PA"
	out.text = "Analyse temps reel (6 mois) de " + sym_courant + "..."
	if OS.get_name() == "Android":
		http.request("https://yahoo.com" + sym_courant + "?interval=1d&range=6mo", ["User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)"])
	else:
		var res = []
		OS.execute("python3", ["/home/user/labo_finance/modules/prix_direct.py", sym_courant], true, res)
		var parsed = parse_json(res.pop_front() if res.size() > 0 else "{}")
		if typeof(parsed) == TYPE_DICTIONARY and parsed.get("ok", false):
			traiter_donnees(parsed)
		else:
			out.text = "Erreur recuperation donnees pour " + sym_courant

func _on_HTTPRequest_request_completed(result, response_code, headers, body):
	if response_code == 200:
		var json = parse_json(body.get_string_from_utf8())
		if typeof(json) == TYPE_DICTIONARY and json.has("chart"):
			var r = json["chart"]["result"].pop_front(); var meta = r["meta"]
			var raw_c = r["indicators"]["quote"].pop_front()["close"]
			var closes = []
			for v in raw_c:
				if v != null:
					closes.append(stepify(float(v), 0.01))
			var p = closes[closes.size() - 1]; var dev = str(meta["currency"])
			var p_min = p; var p_max = p
			for c in closes:
				if c < p_min: p_min = c
				if c > p_max: p_max = c
			traiter_donnees({"ok": true, "nom": sym_courant, "prix": p, "dev": dev, "cfp": round(p * (119.33 if dev == "EUR" else 110.0)), "min": p_min, "max": p_max, "closes": closes})
			return
	out.text = "Connexion Internet requise sur le telephone pour actualiser " + sym_courant

func calc_rsi(closes):
	if closes.size() < 15:
		return 50.0
	var g = 0.0; var l = 0.0
	for i in range(closes.size() - 14, closes.size()):
		var diff = float(closes[i]) - float(closes[i - 1])
		if diff > 0:
			g += diff
		else:
			l -= diff
	if l == 0:
		return 100.0
	return stepify(100.0 - (100.0 / (1.0 + (g / l))), 0.1)

func traiter_donnees(d):
	var p = float(d["prix"]); var dev = str(d["dev"]); var cfp = float(d["cfp"])
	var p_min = float(d["min"]); var p_max = float(d["max"])
	var closes = d.get("closes", [p_min, p, p_max])
	var rsi = calc_rsi(closes)
	var recul = ((p - p_max) / p_max) * 100.0
	var sig = "Zone Achat (RSI bas)" if rsi < 35.0 else ("Zone Haute (RSI haut)" if rsi > 70.0 else "Neutre")
	if mode_http == "sonde":
		var bilan = ""
		if d.has("marge"):
			bilan = "\nTresorerie : " + str(d["cash"]) + " | Dettes : " + str(d["dettes"]) + "\nMarge nette : " + str(d["marge"]) + "% | Verdict : " + str(d["verdict"])
		out.text = "Entreprise : " + str(d.get("nom", sym_courant)) + " (" + sym_courant + ")\nPrix actuel : " + str(p) + " " + dev + " (" + str(int(cfp)) + " F CFP)\nSupport 6m : " + str(p_min) + " | Resistance 6m : " + str(p_max) + "\nRSI 14j : " + str(rsi) + " -> " + sig + bilan
	elif mode_http == "graph":
		courbe_w.closes = closes; courbe_w.p_min = p_min; courbe_w.p_max = p_max
		courbe_w.titre = "COURBE 6 MOIS : " + sym_courant + " (" + str(p) + " " + dev + ")"
		courbe_box.visible = true; courbe_w.update()
		out.text = "Graphique 6 mois : " + sym_courant + " | Min: " + str(p_min) + " | Max: " + str(p_max) + " | RSI: " + str(rsi)
	elif mode_http == "alerte":
		var al = "ALERTE BAISSE (-5%)" if recul <= -5.0 else "Cours stable"
		journal.append(sym_courant + " : " + al + " (" + str(stepify(recul, 0.1)) + "%)"); sauver()
		out.text = "SURVEILLANCE SEUIL : " + sym_courant + "\nPrix : " + str(p) + " | Sommet : " + str(p_max) + " (" + str(stepify(recul, 0.01)) + "%)\nVerdict : " + al
	elif mode_http == "simu":
		var cap = 1000000.0; var act = 0.0; var pa = 0.0; var tr = 0; var log_t = ""
		for i in range(14, closes.size()):
			var px = float(closes[i]); var r_i = calc_rsi(closes.slice(0, i))
			if act == 0.0 and r_i < 35.0:
				act = cap / px; pa = px; cap = 0.0; tr += 1; log_t += "  [ACHAT] a " + str(px) + " (RSI " + str(r_i) + ")\n"
			elif act > 0.0:
				var pf = (px - pa) / pa
				if pf >= 0.10 or pf <= -0.05 or r_i > 70.0:
					cap = act * px; act = 0.0; log_t += "  [VENTE] a " + str(px) + " (" + str(stepify(pf*100, 0.1)) + "%)\n"
		var fin = cap + act * p
		out.text = "BACKTEST 6 MOIS : " + sym_courant + " (" + str(tr) + " trades)\n" + log_t + "Capital final : " + str(int(fin)) + " F (" + str(stepify(((fin-1000000.0)/10000.0), 0.01)) + "%)"
	elif mode_http == "scanner":
		scan_res += sym_courant + " | " + str(p) + " " + dev + " | RSI " + str(rsi) + " | " + sig + "\n"; suite_scan()
	elif mode_http == "acheter":
		var q = max(1, int(qte_in.text)); var cout = cfp * q
		if cash >= cout:
			cash -= cout; actions[sym_courant] = int(actions.get(sym_courant, 0)) + q; sauver(); out.text = "Achat OK : " + str(q) + " x " + sym_courant + " (-" + str(int(cout)) + " F)"
		else:
			out.text = "Cash insuffisant (" + str(int(cout)) + " F requis)."
	elif mode_http == "vendre":
		var q = max(1, int(qte_in.text))
		if int(actions.get(sym_courant, 0)) >= q:
			var gain = cfp * q; actions[sym_courant] = int(actions[sym_courant]) - q; cash += gain; sauver(); out.text = "Vente OK : " + str(q) + " x " + sym_courant + " (+" + str(int(gain)) + " F)"
		else:
			out.text = "Actions insuffisantes."

func suite_scan():
	scan_idx += 1
	if scan_idx < scan_list.size():
		lancer_http("scanner", scan_list[scan_idx])
	else:
		out.text = "SCANNER WATCHLIST (10 VALEURS) :\n\n" + scan_res

func b1_sonde():
	lancer_http("sonde")

func b2_graph():
	lancer_http("graph")

func b3_scan():
	scan_idx = 0
	scan_res = ""
	lancer_http("scanner", scan_list[0])

func b4_simu():
	lancer_http("simu")

func b5_div():
	out.text = "PORTEFEUILLE DIVERSIFIE :\nRepartis toujours ton capital sur plusieurs secteurs (Energie TTE.PA, Industrie AIR.PA, Tech AAPL/NVDA) pour limiter le risque."

func b6_alerte():
	lancer_http("alerte")

func b7_rapport():
	out.text = "RAPPORT MARCHE :\nUtilise le bouton 3 (Scanner Watchlist) pour analyser en direct les 10 valeurs avec calcul du RSI 14 jours."

func b8_journal():
	out.text = "HISTORIQUE DES ALERTES :\n" + (PoolStringArray(journal).join("\n") if journal.size() > 0 else "Aucune alerte archivee.")

func b9_express():
	out.text = "\u26a1 GUIDE EXPRESS \u2014 L'ESSENTIEL DE LA BOURSE EN 5 MINUTES\n====================================================================\n\n1. QU'EST-CE QU'UNE ACTION ?\n   \u2022 Quand tu ach\u00e8tes une action (ex : Airbus ou Apple), tu ach\u00e8tes une minuscule part de l'entreprise.\n   \u2022 Si l'entreprise vend beaucoup de produits et fait des b\u00e9n\u00e9fices, sa valeur monte.\n   \u2022 Si elle s'endette trop ou perd de l'argent (comme Eramet actuellement), le prix de son action chute.\n\n2. COMMENT LIRE LE TABLEAU DU SCANNER (BOUTON 3) ?\n   \u2022 PRIX : Le prix actuel d'une action (en Euros pour '.PA', en Dollars pour les actions US).\n   \u2022 SOLIDIT\u00c9 : V\u00e9rifie si l'entreprise a plus d'argent en caisse que de dettes.\n     - \ud83d\udfe2 SOLIDE : Entreprise saine et rentable.\n     - \ud83d\udfe1 MOYEN : Entreprise rentable mais endett\u00e9e.\n     - \ud83d\udd34 FRAGILE : Attention, pertes financi\u00e8res ou dettes tr\u00e8s lourdes.\n   \u2022 RSI 14J (Indicateur de vitesse de 0 \u00e0 100) :\n     - Sous 35 (\ud83d\udfe2 Zone Achat) : L'action a beaucoup baiss\u00e9 ces derniers jours, elle est peut-\u00eatre brad\u00e9e.\n     - Entre 35 et 70 (\u26aa Neutre) : Le prix \u00e9volue normalement.\n     - Au-dessus de 70 (\ud83d\udd34 Zone Haute) : L'action a tr\u00e8s vite mont\u00e9, risque de baisse prochaine.\n\n3. LA R\u00c8GLE D'OR DES 2 FEUX VERTS :\n   \u2022 Ne regarde jamais un prix bas tout seul ! Un prix bas sur une entreprise \ud83d\udd34 FRAGILE est souvent un pi\u00e8ge.\n   \u2022 Un bon signal d'\u00e9tude combine : \ud83d\udfe2 SOLIDE + \ud83d\udfe2 Zone Achat (RSI < 35).\n\n4. PROT\u00c9GER SON CAPITAL (STOP-LOSS & DIVERSIFICATION) :\n   \u2022 Stop-Loss (-5 %) : En simulation, si une action baisse de 5 %, le robot coupe la position pour \u00e9viter une catastrophe.\n   \u2022 Diversification : On r\u00e9partit toujours son capital sur plusieurs entreprises (Bouton 5) plut\u00f4t que tout miser sur une seule.\n"

func b10_acad():
	out.text = "\ud83c\udf93 ACAD\u00c9MIE BOURSE COMPL\u00c8TE \u2014 COMPRENDRE TOUTE LA M\u00c9CANIQUE\n====================================================================\n\nCHAPITRE 1 : COMMENT FONCTIONNE LE PRIX EN BOURSE ?\n\u2022 La bourse (Euronext Paris, NASDAQ \u00e0 New York) est un grand march\u00e9 d'occasion permanent.\n\u2022 Il n'y a pas de prix fix\u00e9 par une banque : le prix affich\u00e9 est simplement le montant du dernier \u00e9change entre un acheteur et un vendeur.\n\u2022 S'il y a plus d'acheteurs que de vendeurs, le prix monte. S'il y a plus de vendeurs (panique, mauvaise nouvelle), le prix baisse.\n\nCHAPITRE 2 : LES DEUX M\u00c9THODES D'ANALYSE DES PROFESSIONNELS\n1) L'Analyse Fondamentale (La sant\u00e9 r\u00e9elle de la soci\u00e9t\u00e9) :\n   \u2022 On regarde la Tr\u00e9sorerie (cash disponible), les Dettes et la Marge Nette (b\u00e9n\u00e9fice r\u00e9el sur 100 \u20ac de ventes).\n   \u2022 Exemple concret dans ton scanner : TotalEnergies (TTE.PA) a 10,46 % de marge nette -> \ud83d\udfe2 SOLIDE. Eramet (ERA.PA) a -17,3 % de marge -> \ud83d\udd34 FRAGILE.\n\n2) L'Analyse Technique (L'\u00e9tude des courbes et graphiques \u2014 Bouton 2) :\n   \u2022 Support (ligne verte) : Le prix plancher o\u00f9 les acheteurs ont l'habitude de revenir.\n   \u2022 R\u00e9sistance (ligne rouge) : Le prix plafond o\u00f9 les investisseurs vendent pour encaisser leurs gains.\n   \u2022 Moyenne Mobile 20 jours (ligne orange) : La tendance moyenne du mois \u00e9coul\u00e9. Si le prix bleu passe au-dessus, la tendance est haussi\u00e8re.\n\nCHAPITRE 3 : COMMENT FONCTIONNE LE SIMULATEUR DE BOT (BOUTON 4) ?\n\u2022 Le simulateur remonte 6 mois en arri\u00e8re sur les vrais cours historiques avec 1 000 000 F CFP fictifs.\n\u2022 D\u00e8s que le RSI passe sous 35, il simule un achat.\n\u2022 Il surveille ensuite chaque jour : si le gain atteint +10 % (Take-Profit) ou si la perte atteint -5 % (Stop-Loss), il vend automatiquement.\n\u2022 Exemple sur Apple (AAPL) que tu viens de lancer : il a coup\u00e9 une perte \u00e0 -6,51 %, puis pris deux gains \u00e0 +10,18 % et +6,51 %, terminant \u00e0 1 097 127 F (+9,71 %).\n\nCHAPITRE 4 : POURQUOI AUCUN ROBOT N'EST INFAILLIBLE ?\n\u2022 Les calculs math\u00e9matiques analysent le pass\u00e9, mais ne peuvent pas deviner une gr\u00e8ve, une guerre, un scandale ou une crise \u00e9conomique demain matin.\n\u2022 Si une mauvaise nouvelle tombe la nuit, l'action peut ouvrir le matin \u00e0 -15 % d'un coup, sautant par-dessus le Stop-Loss de -5 %.\n"

func b11_regles():
	out.text = "\u2696\ufe0f R\u00c8GLES, FIABILIT\u00c9 DES DONN\u00c9ES & S\u00c9CURIT\u00c9 DE L'APPLICATION\n====================================================================\n\n1. LES DONN\u00c9ES SONT-ELLES R\u00c9ELLES ?\n   \u2022 OUI : Tous les prix, bilans comptables et graphiques proviennent en direct des flux financiers publics de Yahoo Finance.\n   \u2022 D\u00e9calage : Sur certaines places boursi\u00e8res (comme Euronext Paris '.PA'), le cours peut avoir un l\u00e9ger d\u00e9calage de 15 minutes par rapport \u00e0 la salle de march\u00e9.\n   \u2022 Les donn\u00e9es de bilan (dettes, tr\u00e9sorerie) sont mises \u00e0 jour chaque trimestre lors des publications officielles des entreprises.\n\n2. LES R\u00c9SULTATS DU SIMULATEUR GARANTISSENT-ILS DES GAINS EN VRAI ?\n   \u2022 NON : En finance, les performances pass\u00e9es ne garantissent jamais les performances futures.\n   \u2022 De plus, dans la r\u00e9alit\u00e9, un courtier pr\u00e9l\u00e8ve des frais de transaction (courtages et taxes) \u00e0 chaque achat et chaque vente.\n\n3. S\u00c9CURIT\u00c9 & ISOLATION BANCAIRE :\n   \u2022 Cette application est un outil strictement \u00e9ducatif et analytique.\n   \u2022 Elle ne contient aucune connexion bancaire, ne demande aucun mot de passe financier et ne peut passer aucun ordre r\u00e9el.\n"

func b12_reset():
	sym_in.text = "TTE.PA"
	qte_in.text = "1"
	out.text = "Watchlist et symbole reinitialises sur TTE.PA."

func jeu_profil():
	var txt = "PROFIL VIE & BOURSE (Mois #" + str(mois) + ")\nCash : " + str(int(cash)) + " F | Prestige : " + str(prestige) + " pts\n\nACTIONS DETENUES :\n"
	for k in actions.keys():
		if int(actions[k]) > 0:
			txt += " - " + str(k) + " : " + str(actions[k]) + " action(s)\n"
	txt += "\nBIENS ACQUIS : " + (PoolStringArray(biens).join(", ") if biens.size() > 0 else "Aucun")
	txt += "\n\nBOUTIQUE : Velo (150k), Clio (950k), Hilux (4.5M), Studio (18M | +95k/m), Catamaran (35M), Villa (85M | +350k/m)"
	out.text = txt

func jeu_travailler():
	var sal = 3500000 if cash >= 60000000 else (1200000 if cash >= 20000000 else (550000 if cash >= 5000000 else (320000 if cash >= 1500000 else 180000)))
	var rente = (350000 if biens.has("Villa") else 0) + (95000 if biens.has("Studio") else 0)
	var net = sal + rente - 85000
	cash += net
	mois += 1
	prestige += 2
	sauver()
	out.text = "MOIS TRAVAILLE : Salaire +" + str(sal) + " F + Rentes +" + str(rente) + " F - Vie 85k = +" + str(net) + " F !"

func jeu_acheter():
	lancer_http("acheter")

func jeu_vendre():
	lancer_http("vendre")

func jeu_bien():
	var cat = [["Velo", 150000, 5], ["Clio", 950000, 12], ["Hilux", 4500000, 30], ["Studio", 18000000, 60], ["Catamaran", 35000000, 100], ["Villa", 85000000, 250000]]
	for it in cat:
		var nom = it.pop_front()
		var px = it.pop_front()
		var pr = it.pop_front()
		if not biens.has(nom) and cash >= px:
			cash -= px
			biens.append(nom)
			prestige += pr
			sauver()
			out.text = "FELICITATIONS ! Bien acquis : " + nom + " !"
			return
	out.text = "Cash insuffisant pour le prochain bien."
