extends Control

var cash = 1000000.0; var mois = 1; var prestige = 0
var actions = {}; var biens = []; var journal = []
var save_path = "user://save_finance_v1.json"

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

var courbe_box = null
var courbe_w = null

func init_courbe():
	courbe_box = VBoxContainer.new(); courbe_box.visible = false; courbe_box.rect_min_size = Vector2(0, 220)
	var btn_f = Button.new(); btn_f.text = "Fermer le graphique"; btn_f.connect("pressed", self, "fermer_courbe")
	courbe_w = Control.new(); courbe_w.set_script(load("res://CourbeWidget.gd")); courbe_w.size_flags_vertical = SIZE_EXPAND_FILL
	courbe_box.add_child(btn_f); courbe_box.add_child(courbe_w)
	$PanneauPC.add_child(courbe_box); $PanneauPC.move_child(courbe_box, 4)

func fermer_courbe():
	if courbe_box: courbe_box.visible = false

func _ready():
	init_courbe()
	http.use_threads = true
	appliquer_theme_pc()
	ecran2d.visible = false
	panneau.visible = true
	charger()
	maj_hud()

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
			if cols[k] == "#f59e0b": b.add_color_override("font_color", Color("#000000"))

func charger():
	var f = File.new()
	if f.file_exists(save_path):
		f.open(save_path, File.READ); var d = parse_json(f.get_as_text()); f.close()
		if typeof(d) == TYPE_DICTIONARY:
			cash = float(d.get("cash", 1000000.0)); mois = int(d.get("mois", 1)); prestige = int(d.get("prestige", 0)); actions = d.get("actions", {}); biens = d.get("biens", []); journal = d.get("journal", [])

func sauver():
	var f = File.new(); f.open(save_path, File.WRITE); f.store_string(to_json({"cash": cash, "mois": mois, "prestige": prestige, "actions": actions, "biens": biens, "journal": journal})); f.close(); maj_hud()

func maj_hud():
	var txt = "%d F | M%d | %d pts" % [int(cash), mois, prestige]
	hud.text = txt; hud2d.text = txt; baie.biens = biens
	baie.actions = actions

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
	var d = {"ok": false}
	if OS.get_name() == "Android":
		out.text = "Connexion bourse en direct (" + sym_courant + ")..."
		http.request("https://yahoo.com" + sym_courant + "?interval=1d&range=1mo", ["User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)"])
		return
	if OS.get_name() != "Android":
		var res = []
		OS.execute("python3", ["/home/user/labo_finance/modules/prix_direct.py", sym_courant], true, res)
		var brut = res.pop_front() if res.size() > 0 else "{}"
		var parsed = parse_json(brut)
		if typeof(parsed) == TYPE_DICTIONARY and parsed.get("ok", false):
			d = parsed
	if not d.get("ok", false):
		var sec = {"TTE.PA": [80.45, "EUR", 9600, 76.85, 85.33], "AIR.PA": [162.4, "EUR", 19379, 155.0, 170.0], "ERA.PA": [19.01, "EUR", 2268, 15.61, 39.82], "MC.PA": [589.6, "EUR", 70357, 574.0, 625.0], "AAPL": [234.0, "USD", 25740, 225.0, 240.0], "NVDA": [142.5, "USD", 15675, 130.0, 150.0]}
		var v = sec.get(sym_courant, [100.0, "EUR", 11933, 95.0, 105.0])
		d = {"ok": true, "prix": v[0], "dev": v[1], "cfp": v[2], "min": v[3], "max": v[4]}
	traiter_donnees(d)

func _on_HTTPRequest_request_completed(result, response_code, headers, body):
	if response_code == 200:
		var json = parse_json(body.get_string_from_utf8())
		if typeof(json) == TYPE_DICTIONARY and json.has("chart"):
			var res = json["chart"]["result"].pop_front()
			var meta = res["meta"]
			var p = float(meta["regularMarketPrice"])
			var dev = str(meta["currency"])
			var closes = res["indicators"]["quote"].pop_front()["close"]
			var p_min = p; var p_max = p
			for v in closes:
				if v != null:
					if float(v) < p_min: p_min = float(v)
					if float(v) > p_max: p_max = float(v)
			traiter_donnees({"ok": true, "prix": p, "dev": dev, "cfp": round(p * (119.33 if dev == "EUR" else 110.0)), "min": stepify(p_min, 0.01), "max": stepify(p_max, 0.01)})
			return
	var sec = {"TTE.PA": [80.45, "EUR", 9600, 76.85, 85.33], "AIR.PA": [162.4, "EUR", 19379, 155.0, 170.0], "ERA.PA": [19.01, "EUR", 2268, 15.61, 39.82], "MC.PA": [589.6, "EUR", 70357, 574.0, 625.0], "AAPL": [234.0, "USD", 25740, 225.0, 240.0], "NVDA": [142.5, "USD", 15675, 130.0, 150.0]}
	var v = sec.get(sym_courant, [100.0, "EUR", 11933, 95.0, 105.0])
	traiter_donnees({"ok": true, "prix": v, "dev": v, "cfp": v, "min": v, "max": v})

func traiter_donnees(d):
	var p = float(d["prix"]); var dev = str(d["dev"]); var cfp = float(d["cfp"])
	var p_min = float(d["min"]); var p_max = float(d["max"])
	var recul = ((p - p_max) / p_max) * 100.0
	if mode_http == "sonde":
		var nom_ent = str(d.get("nom", sym_courant))
		var bilan_txt = ""
		if d.has("marge"):
			bilan_txt = "\nTresorerie : " + str(d["cash"]) + " | Dettes : " + str(d["dettes"]) + "\nMarge nette : " + str(d["marge"]) + "% | Verdict : " + str(d["verdict"])
		out.text = "Entreprise : " + nom_ent + " (" + sym_courant + ")\nPrix actuel : " + str(p) + " " + dev + " (" + str(int(cfp)) + " F CFP)\nSupport 30j : " + str(p_min) + " | Resistance 30j : " + str(p_max) + bilan_txt
	elif mode_http == "graph":
		var cl = d.get("closes", [p_min, p, p_max])
		courbe_w.closes = cl; courbe_w.p_min = p_min; courbe_w.p_max = p_max
		courbe_w.titre = "COURBE 6 MOIS : " + sym_courant + " (" + str(p) + " " + dev + ")"
		courbe_box.visible = true; courbe_w.update()
		out.text = "Graphique 6 mois affiche pour " + sym_courant + " (Min: " + str(p_min) + " | Max: " + str(p_max) + ")"
	elif mode_http == "alerte":
		var al = "ALERTE BAISSE (-5%)" if recul <= -5.0 else "Cours stable"
		journal.append(sym_courant + " : " + al); sauver()
		out.text = "SEUIL — " + sym_courant + "\nEcart sommet : " + str(stepify(recul, 0.01)) + "% -> " + al
	elif mode_http == "simu":
		out.text = "SIMULATION BOT : " + sym_courant + "\nCapital fictif : 1 000 000 F\nStop-Loss -5% | Take-Profit +10%"
	elif mode_http == "scanner":
		scan_res += sym_courant + " | " + str(p) + " " + dev + " (" + str(int(cfp)) + " F)\n"; suite_scan()
	elif mode_http == "acheter":
		var q = max(1, int(qte_in.text)); var cout = cfp * q
		if cash >= cout:
			cash -= cout; actions[sym_courant] = int(actions.get(sym_courant, 0)) + q; sauver()
			out.text = "Achat OK : " + str(q) + " x " + sym_courant + " (-" + str(int(cout)) + " F)"
		else:
			out.text = "Cash insuffisant (" + str(int(cout)) + " F requis)."
	elif mode_http == "vendre":
		var q = max(1, int(qte_in.text))
		if int(actions.get(sym_courant, 0)) >= q:
			var gain = cfp * q; actions[sym_courant] = int(actions[sym_courant]) - q; cash += gain; sauver()
			out.text = "Vente OK : " + str(q) + " x " + sym_courant + " (+" + str(int(gain)) + " F)"
		else:
			out.text = "Actions insuffisantes."

func suite_scan():
	scan_idx += 1
	if scan_idx < scan_list.size():
		lancer_http("scanner", scan_list[scan_idx])
	else:
		out.text = "SCANNER WATCHLIST (10 valeurs) :\n\n" + scan_res

func b1_sonde(): lancer_http("sonde")
func b2_graph(): lancer_http("graph")
func b3_scan():
	scan_idx = 0
	scan_res = ""
	lancer_http("scanner", scan_list.pop_front())
func b4_simu(): lancer_http("simu")
func b5_div(): out.text = "PORTEFEUILLE DIVERSIFIE : Repartis ton capital sur Energie, Industrie et Tech."
func b6_alerte(): lancer_http("alerte")
func b7_rapport(): out.text = "RAPPORT MARCHE : Utilise le bouton 3 pour scanner les 10 valeurs."
func b8_journal(): out.text = "JOURNAL :\n" + (PoolStringArray(journal).join("\n") if journal.size() > 0 else "Aucune alerte.")
func b9_express(): out.text = "GUIDE EXPRESS : 1. Action = part d'entreprise. 2. Regle des 2 feux verts. 3. Stop-Loss -5% & Diversification."
func b10_acad(): out.text = "ACADEMIE : Ch1 Offre/Demande. Ch2 Fondamental vs Technique. Ch3 Backtest. Ch4 Limites."
func b11_regles(): out.text = "REGLES : Flux publics Yahoo Finance, 0 acces bancaire, usage educatif."
func b12_reset():
	sym_in.text = "TTE.PA"
	qte_in.text = "1"
	out.text = "Symbole reinitialise sur TTE.PA."

func jeu_profil():
	var txt = "PROFIL (Mois #" + str(mois) + ")\nCash : " + str(int(cash)) + " F | Prestige : " + str(prestige) + " pts\nBIENS : " + (PoolStringArray(biens).join(", ") if biens.size() > 0 else "Aucun")
	txt += "\nBOUTIQUE : Velo (150k), Clio (950k), Hilux (4.5M), Studio (18M), Catamaran (35M), Villa (85M)"
	out.text = txt

func jeu_travailler():
	var sal = 3500000 if cash >= 60000000 else (1200000 if cash >= 20000000 else (550000 if cash >= 5000000 else (320000 if cash >= 1500000 else 180000)))
	var rente = (350000 if biens.has("Villa") else 0) + (95000 if biens.has("Studio") else 0)
	var net = sal + rente - 85000
	cash += net
	mois += 1
	prestige += 2
	sauver()
	out.text = "MOIS TRAVAILLE : +" + str(net) + " F CFP net !"

func jeu_acheter(): lancer_http("acheter")
func jeu_vendre(): lancer_http("vendre")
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
			out.text = "Bien acquis : " + nom + " !"
			return
	out.text = "Cash insuffisant pour le prochain bien."
