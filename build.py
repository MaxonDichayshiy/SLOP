#!/usr/bin/env python3
"""Builds slop.pyz: the WHOLE language in one file. Copy it anywhere and run:
    python3 slop.pyz program.slop      (or ./slop.pyz program.slop on Linux/macOS)"""
import os, shutil, tempfile, zipapp

here = os.path.dirname(os.path.abspath(__file__))
stage = tempfile.mkdtemp()
shutil.copytree(os.path.join(here, "slopchik"), os.path.join(stage, "slopchik"),
                ignore=shutil.ignore_patterns("__pycache__"))
with open(os.path.join(stage, "__main__.py"), "w") as f:
    f.write("import sys\nfrom slopchik.cli import main\nsys.exit(main(sys.argv))\n")
out = os.path.join(here, "slop.pyz")
zipapp.create_archive(stage, out, interpreter="/usr/bin/env python3", compressed=True)
shutil.rmtree(stage)
print(f"built {out} ({os.path.getsize(out) // 1024} KB)")
