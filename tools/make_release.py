"""Release bauen: Handbuch-PDFs (DE/EN), EXE (PyInstaller, eine Datei, ohne Konsole) und ZIP.

Aufruf aus dem Repository-Ordner:  python tools/make_release.py
Ergebnis:  dist/AL15-Flow-Builder-v<Version>.zip  (EXE, Handbuch DE/EN, LIESMICH.txt)
"""
import glob
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
BUILD = os.path.join(ROOT, "build")


def main_script():
    found = sorted(glob.glob(os.path.join(ROOT, "AL15FlowBuilder_*.py")))
    if len(found) != 1:
        sys.exit("Genau eine Datei AL15FlowBuilder_*.py erwartet, gefunden: %s" % [os.path.basename(f) for f in found])
    return found[0]


def load(path):
    spec = importlib.util.spec_from_file_location("al15fb", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["al15fb"] = mod
    spec.loader.exec_module(mod)
    return mod


def manuals(mod, out):
    """Handbuch DE/EN als PDF – ohne die lokalen Einstellungen des Erstellers."""
    tmp = tempfile.mkdtemp(prefix="al15hb_")
    mod.config_path = lambda: os.path.join(tmp, "keine_einstellungen.json")
    names = {}
    for lang, pattern in (("de", "AL15_Flow_Builder_Handbuch_%s_de.pdf"), ("en", "AL15_Flow_Builder_Manual_%s_en.pdf")):
        mod.LANG = lang
        pdf, html = mod.handbook_export_pdf(lang, tmp)
        if not pdf:
            sys.exit("Kein PDF erzeugt (Edge oder Chrome nötig). HTML liegt hier: %s" % html)
        names[lang] = pattern % mod.VERSION_FILE
        shutil.copyfile(pdf, os.path.join(out, names[lang]))
        print("Handbuch:", names[lang])
    shutil.rmtree(tmp, ignore_errors=True)
    return names


def exe(script, name):
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onefile", "--windowed",
           "--name", name, "--distpath", DIST, "--workpath", BUILD, "--specpath", BUILD, script]
    subprocess.check_call(cmd)
    path = os.path.join(DIST, name + ".exe")
    if not os.path.isfile(path):
        sys.exit("EXE fehlt: %s" % path)
    print("EXE:", os.path.basename(path))
    return path


def main():
    script = main_script()
    mod = load(script)
    os.makedirs(DIST, exist_ok=True)
    name = os.path.splitext(os.path.basename(script))[0]
    pdfs = manuals(mod, DIST)
    exe_path = exe(script, name)
    with open(os.path.join(ROOT, "release", "LIESMICH.txt"), encoding="utf-8") as fh:
        readme = fh.read().format(version=mod.VERSION, exe=os.path.basename(exe_path),
                                  pdf_de=pdfs["de"], pdf_en=pdfs["en"])
    zpath = os.path.join(DIST, "AL15-Flow-Builder-v%s.zip" % mod.VERSION)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(exe_path, os.path.basename(exe_path))
        for f in pdfs.values():
            z.write(os.path.join(DIST, f), f)
        z.writestr("LIESMICH.txt", "﻿" + readme.replace("\n", "\r\n"))
    print("ZIP:", zpath)


if __name__ == "__main__":
    main()
