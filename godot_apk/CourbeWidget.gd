extends Control

var closes = []
var p_min = 0.0
var p_max = 100.0
var titre = ""

func _draw():
	var w = rect_size.x; var h = rect_size.y; var pad = 25.0
	var font = get_font("font")
	draw_rect(Rect2(0, 0, w, h), Color("#161b22"))
	draw_rect(Rect2(0, 0, w, h), Color("#30363d"), false, 2.0)
	if closes.size() < 2 or p_max <= p_min:
		draw_string(font, Vector2(20, h*0.5), "Clique sur 2. Graphique 6m pour tracer la courbe", Color("#8b949e"))
		return
	draw_string(font, Vector2(15, 18), titre, Color("#58a6ff"))
	draw_line(Vector2(pad, pad+10), Vector2(w-pad, pad+10), Color("#f85149"), 1.5)
	draw_string(font, Vector2(pad, pad+6), "Resistance: " + str(p_max), Color("#f85149"))
	draw_line(Vector2(pad, h-pad), Vector2(w-pad, h-pad), Color("#3fb950"), 1.5)
	draw_string(font, Vector2(pad, h-pad+14), "Support: " + str(p_min), Color("#3fb950"))
	var pts = PoolVector2Array()
	for i in range(closes.size()):
		var x = pad + (float(i) / float(closes.size() - 1)) * (w - 2.0 * pad)
		var y = (h - pad) - ((float(closes[i]) - p_min) / (p_max - p_min)) * (h - 2.0 * pad - 10.0)
		pts.append(Vector2(x, y))
	draw_polyline(pts, Color("#58a6ff"), 2.5)
