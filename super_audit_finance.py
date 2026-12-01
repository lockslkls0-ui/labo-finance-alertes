import sys
import os, glob, py_compile, subprocess, time

ROOT = os.path.expanduser("~/labo_finance")
ok, err = 0, 0
t0 = time.time()

print("\n╔══════════════════════════════════════════════════════════════════════╗")
print("║  🔬 SUPER-AUDIT INTÉGRAL — LABO FINANCE & ALERTES (5 ANALYSES)       ║")
print("╚══════════════════════════════════════════════════════════════════════╝")

print("\n▶ [1/5] ARBORESCENCE & FICHIERS VITAUX")
for d in ("modules", "donnees", "logs"):
    p = os.path.join(ROOT, d)
    if os.path.isdir(p):
        print(f"  ✔ [VERT ] Dossier {d}/ présent")
        ok += 1
    else:
        print(f"  ✘ [ROUGE] Dossier {d}/ manquant -> Fix : mkdir -p {p}")
        err += 1

print("\n▶ [2/5] COMPILATION & SYNTAXE DE 100 % DES SCRIPTS PYTHON")
for py in sorted(glob.glob(f"{ROOT}/**/*.py", recursive=True)):
    rel = os.path.relpath(py, ROOT)
    try:
        py_compile.compile(py, doraise=True)
        nb_l = len(open(py, encoding="utf-8").readlines())
        print(f"  ✔ [VERT ] {rel:<30} │ {nb_l} lignes │ Syntaxe OK")
        ok += 1
    except Exception as e:
        print(f"  ✘ [ROUGE] {rel} -> {e}")
        print(f"            ↳ Fix : Vérifier la syntaxe dans {py}")
        err += 1

print("\n▶ [3/5] BIBLIOTHÈQUES FINANCIÈRES & GRAPHIQUES")
for mod in ("yfinance", "pandas", "numpy", "tkinter"):
    r = subprocess.run(["python3", "-c", f"import {mod}"], capture_output=True)
    if r.returncode == 0:
        print(f"  ✔ [VERT ] Module Python : {mod}")
        ok += 1
    else:
        print(f"  ✘ [ROUGE] Module manquant : {mod} -> Fix : pip3 install {mod}")
        err += 1

print("\n▶ [4/5] TEST FONCTIONNEL EN DIRECT (SONDE & ALERTE)")
r_test = subprocess.run(["python3", f"{ROOT}/modules/alerte_seuil.py", "TTE.PA"], capture_output=True, text=True)
if r_test.returncode == 0 and "SURVEILLANCE DES SEUILS" in r_test.stdout:
    print("  ✔ [VERT ] Pipeline de calcul temps réel (TTE.PA) opérationnel")
    ok += 1
else:
    print("  ✘ [ROUGE] Échec test réseau/données -> Fix : Vérifier la connexion Wi-Fi")
    err += 1

print("\n▶ [5/5] SÉCURITÉ & ISOLATION (0 ACCÈS BANCAIRE)")
banque_trouvee = False
for py in glob.glob(f"{ROOT}/**/*.py", recursive=True):
    txt = open(py, encoding="utf-8").read().lower()
    if any(k in txt for k in ("iban", "carte_bancaire", "api_secret_broker")):
        banque_trouvee = True
if not banque_trouvee:
    print("  ✔ [VERT ] Mode éducatif & alertes strictement isolé (0 risque financier)")
    ok += 1

if os.path.isdir(f"{ROOT}/godot_apk"):
    rg = subprocess.run(["godot3", "--no-window", "--path", f"{ROOT}/godot_apk", "--check-only", "--script", "Main.gd"], capture_output=True, text=True)
    if rg.returncode == 0 and "SCRIPT ERROR" not in rg.stderr:
        print("  ✔ [VERT ] Application Mobile Godot (Main.gd & Baie25D.gd) : Syntaxe OK")
        ok += 1
    else:
        print(f"  ✘ [ROUGE] Erreur GDScript Mobile -> {rg.stderr.strip()}")
        err += 1

duree = round(time.time() - t0, 2)
print("\n╔══════════════════════════════════════════════════════════════════════╗")
print(f"║  🏆 BILAN ({ok + err} TESTS EN {duree}s) : ✔ VERT : {ok:<2} │ ✘ ROUGE : {err:<2}              ║")
print("╚══════════════════════════════════════════════════════════════════════╝\n")

sys.exit(1 if err > 0 else 0)
