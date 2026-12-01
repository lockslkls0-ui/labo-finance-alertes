extends Control

var biens = []
var actions = {}
var vx = 80.0
var tick = 0.0

func _process(delta):
	tick += delta * 4.0
	vx += 75.0 * delta
	if vx > rect_size.x + 60:
		vx = -120.0
	update()

func _draw():
	var w = rect_size.x; var h = rect_size.y
	var font = get_font("font")
	draw_rect(Rect2(0, 0, w, h*0.41), Color("#38bdf8"))
	draw_rect(Rect2(0, 0, w, h*0.20), Color("#0284c7"))
	draw_circle(Vector2(w*0.88, h*0.14), 26, Color("#fef08a"))
	# Mêmes formes exactes de montagnes que sur PC, mais en VERT
	draw_colored_polygon(PoolVector2Array([Vector2(0, h*0.41), Vector2(w*0.16, h*0.25), Vector2(w*0.35, h*0.41)]), Color("#14532d"))
	draw_colored_polygon(PoolVector2Array([Vector2(w*0.23, h*0.41), Vector2(w*0.46, h*0.21), Vector2(w*0.71, h*0.41)]), Color("#15803d"))
	draw_colored_polygon(PoolVector2Array([Vector2(w*0.58, h*0.41), Vector2(w*0.80, h*0.27), Vector2(w, h*0.41)]), Color("#16a34a"))
	# Lagon, vagues, plage et route
	draw_rect(Rect2(0, h*0.41, w, h*0.20), Color("#06b6d4"))
	for i in range(5):
		var wx = fmod(i * 120.0 + sin(tick + i) * 10.0, w)
		draw_line(Vector2(wx, h*0.48 + (i%2)*14), Vector2(wx + 42, h*0.48 + (i%2)*14), Color("#cffafe"), 2.0)
	draw_rect(Rect2(0, h*0.61, w, h*0.16), Color("#fde68a"))
	draw_rect(Rect2(0, h*0.77, w, h*0.23), Color("#1e293b"))
	draw_line(Vector2(0, h*0.77), Vector2(w, h*0.77), Color("#94a3b8"), 3.0)
	for rx in range(12, int(w), 70):
		draw_rect(Rect2(rx, h*0.88, 36, 5), Color("#f8fafc"))
	# Panneau boursier lumineux + texte en direct
	draw_rect(Rect2(w*0.70, h*0.39, 9, h*0.27), Color("#334155"))
	draw_rect(Rect2(w*0.58, h*0.24, w*0.26, h*0.17), Color("#090d16"))
	draw_rect(Rect2(w*0.58, h*0.24, w*0.26, h*0.17), Color("#38bdf8"), false, 2.0)
	draw_string(font, Vector2(w*0.60, h*0.30), "BOURSE EN DIRECT", Color("#38bdf8"))
	var act_txt = "Aucune action"
	for k in actions.keys():
		if int(actions[k]) > 0:
			act_txt = str(k) + ": " + str(actions[k]) + " act."
			break
	draw_string(font, Vector2(w*0.60, h*0.37), act_txt, Color("#4ade80"))
	# Cocotiers exacts avec palmes étalées
	for cx in [w*0.05, w*0.38, w*0.93]:
		draw_line(Vector2(cx, h*0.66), Vector2(cx+6, h*0.49), Color("#78350f"), 6.0)
		for p in [Vector2(-22, -4), Vector2(24, -3), Vector2(-16, -15), Vector2(18, -14), Vector2(0, -19)]:
			draw_circle(Vector2(cx+6, h*0.49) + p, 9, Color("#15803d"))
	# Logement exact en 2.5D (Tente 2 pans orange + marron avec contour noir)
	if biens.has("Villa"):
		draw_rect(Rect2(w*0.12, h*0.41, 130, 75), Color("#f8fafc"))
		draw_colored_polygon(PoolVector2Array([Vector2(w*0.10, h*0.41), Vector2(w*0.12+65, h*0.26), Vector2(w*0.12+140, h*0.41)]), Color("#ef4444"))
		draw_rect(Rect2(w*0.12+145, h*0.66, 55, 18), Color("#38bdf8"))
		draw_string(font, Vector2(w*0.12, h*0.23), "VILLA VUE MER", Color("#0f172a"))
	elif biens.has("Studio"):
		draw_rect(Rect2(w*0.14, h*0.35, 95, 85), Color("#e2e8f0"))
		draw_string(font, Vector2(w*0.14, h*0.31), "STUDIO ANSE VATA", Color("#0f172a"))
	else:
		var t_face = PoolVector2Array([Vector2(w*0.12, h*0.66), Vector2(w*0.18, h*0.51), Vector2(w*0.24, h*0.66)])
		var t_cote = PoolVector2Array([Vector2(w*0.18, h*0.51), Vector2(w*0.24, h*0.66), Vector2(w*0.27, h*0.63), Vector2(w*0.21, h*0.49)])
		draw_colored_polygon(t_face, Color("#f97316"))
		draw_colored_polygon(t_cote, Color("#c2410c"))
		draw_polyline(PoolVector2Array([t_face[0], t_face[1], t_face[2], t_face[0]]), Color("#0f172a"), 1.5)
		draw_polyline(PoolVector2Array([t_cote[0], t_cote[1], t_cote[2], t_cote[3], t_cote[0]]), Color("#0f172a"), 1.5)
		draw_string(font, Vector2(w*0.12, h*0.47), "CAMPEMENT DEBUTANT", Color("#0f172a"))
	# Catamaran + Véhicule / Personnage exacts avec contours noirs
	if biens.has("Catamaran"):
		draw_rect(Rect2(w*0.48, h*0.53, 65, 11), Color("#ffffff"))
		draw_colored_polygon(PoolVector2Array([Vector2(w*0.54, h*0.52), Vector2(w*0.54, h*0.36), Vector2(w*0.60, h*0.52)]), Color("#fef08a"))
	if biens.has("Hilux"):
		draw_rect(Rect2(vx, h*0.79, 95, 24), Color("#16a34a"))
		draw_circle(Vector2(vx+18, h*0.91), 9, Color("#090d16")); draw_circle(Vector2(vx+75, h*0.91), 9, Color("#090d16"))
		draw_string(font, Vector2(vx, h*0.75), "4x4 HILUX", Color("#ffffff"))
	elif biens.has("Clio"):
		draw_rect(Rect2(vx, h*0.80, 76, 22), Color("#ef4444"))
		draw_circle(Vector2(vx+16, h*0.91), 8, Color("#090d16")); draw_circle(Vector2(vx+60, h*0.91), 8, Color("#090d16"))
		draw_string(font, Vector2(vx, h*0.76), "CITADINE", Color("#ffffff"))
	else:
		draw_circle(Vector2(vx+10, h*0.75), 7, Color("#fde047"))
		draw_arc(Vector2(vx+10, h*0.75), 7, 0, TAU, 24, Color("#0f172a"), 1.5)
		draw_rect(Rect2(vx+3, h*0.78, 14, 22), Color("#3b82f6"))
		draw_rect(Rect2(vx+3, h*0.78, 14, 22), Color("#0f172a"), false, 1.5)
		draw_string(font, Vector2(vx-20, h*0.71), "INVESTISSEUR", Color("#ffffff"))
