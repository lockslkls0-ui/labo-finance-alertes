extends Control

var closes = []
var p_min = 0.0
var p_max = 100.0
var titre = ""

func ligne_pointillee(x1, y1, x2, y2, col):
	var x = x1
	while x < x2:
		draw_line(Vector2(x, y1), Vector2(min(x + 6.0, x2), y2), col, 1.5)
		x += 11.0

func _draw():
	var w = rect_size.x; var h = rect_size.y; var pad = 32.0
	var font = get_font("font")
	draw_rect(Rect2(0, 0, w, h), Color("#161b22"))
	draw_rect(Rect2(0, 0, w, h), Color("#30363d"), false, 2.0)
	if closes.size() < 2 or p_max <= p_min:
		return
	draw_string(font, Vector2(14, 18), titre, Color("#58a6ff"))
	ligne_pointillee(pad, pad + 10.0, w - pad, pad + 10.0, Color("#f85149"))
	draw_string(font, Vector2(pad + 4, pad + 6), "Resistance 6m : " + str(p_max), Color("#f85149"))
	ligne_pointillee(pad, h - pad, w - pad, h - pad, Color("#3fb950"))
	draw_string(font, Vector2(pad + 4, h - pad + 13), "Support 6m : " + str(p_min), Color("#3fb950"))
	var pts_prix = PoolVector2Array()
	var pts_mm20 = PoolVector2Array()
	for i in range(closes.size()):
		var x = pad + (float(i) / float(closes.size() - 1)) * (w - 2.0 * pad)
		var y = (h - pad) - ((float(closes[i]) - p_min) / (p_max - p_min)) * (h - 2.0 * pad - 12.0)
		pts_prix.append(Vector2(x, y))
		var deb = max(0, i - 19); var somme = 0.0
		for j in range(deb, i + 1): somme += float(closes[j])
		var mm = somme / float(i - deb + 1)
		var ymm = (h - pad) - ((mm - p_min) / (p_max - p_min)) * (h - 2.0 * pad - 12.0)
		pts_mm20.append(Vector2(x, ymm))
	draw_polyline(pts_mm20, Color("#d29922"), 1.8)
	draw_polyline(pts_prix, Color("#58a6ff"), 2.5)
	var dernier = pts_prix[pts_prix.size() - 1]
	draw_circle(dernier, 4.5, Color("#ffffff"))
	draw_arc(dernier, 4.5, 0, TAU, 16, Color("#58a6ff"), 1.5)
	draw_string(font, Vector2(12, h - 5), "Bleu: Prix | Orange: MM20 | Rouge: Plafond 6m | Vert: Plancher 6m", Color("#c9d1d9"))
