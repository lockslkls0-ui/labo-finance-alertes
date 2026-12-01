import os, glob, py_compile, json

ROOT = os.path.expanduser("~/labo_finance")
print("=== 🛡️ AUDIT INTÉGRAL — LABO FINANCE & SIMULATION ===")
ok, err = 0, 0

for d in ("modules", "donnees", "logs"):
    p = os.path.join(ROOT, d)
    if os.path.isdir(p):
        print(f"✔ [DOSSIER] {d}/ présent")
        ok += 1
    else:
        print(f"✘ [ERREUR ] Dossier {d}/ manquant -> Solution : mkdir -p {p}")
        err += 1

for py in sorted(glob.glob(f"{ROOT}/**/*.py", recursive=True)):
    rel = os.path.relpath(py, ROOT)
    try:
        py_compile.compile(py, doraise=True)
        lignes = len(open(py, encoding="utf-8").readlines())
        print(f"✔ [SCRIPT ] {rel:<30} | {lignes} lignes | Syntaxe OK")
        ok += 1
    except Exception as e:
        print(f"✘ [ERREUR ] {rel} -> {e}")
        print(f"   ↳ Solution : Vérifier l'indentation ou restaurer {rel}")
        err += 1

print(f"\n📊 BILAN AUDIT : {ok} validation(s) OK | {err} erreur(s) détectée(s)\n")
