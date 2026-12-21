#!/usr/bin/env python3
"""Installs Slopchik as the command `slop`.
    python3 install.py              install
    python3 install.py --dir DIR    install into DIR
    python3 install.py --uninstall  remove"""
import os, shutil, stat, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
win = os.name == "nt"


def find_pyz():
    p = os.path.join(here, "slop.pyz")
    if not os.path.exists(p) and os.path.exists(os.path.join(here, "build.py")):
        subprocess.check_call([sys.executable, os.path.join(here, "build.py")])
    if not os.path.exists(p):
        sys.exit("slop.pyz not found next to install.py")
    return p


def main(argv):
    target = None
    if "--dir" in argv:
        target = argv[argv.index("--dir") + 1]
    if target is None:
        target = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Slopchik") if win \
            else os.path.expanduser("~/.local/bin")
    exe = os.path.join(target, "slop.pyz" if win else "slop")
    if "--uninstall" in argv:
        for f in (exe, os.path.join(target, "slop.cmd")):
            if os.path.exists(f):
                os.remove(f)
                print("removed", f)
        return 0
    os.makedirs(target, exist_ok=True)
    shutil.copyfile(find_pyz(), exe)
    if win:
        with open(os.path.join(target, "slop.cmd"), "w") as f:
            f.write('@python "%~dp0slop.pyz" %*\n')
    else:
        os.chmod(exe, os.stat(exe).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    print(f"installed: {exe}")
    if target not in os.environ.get("PATH", "").split(os.pathsep):
        print(f"\nПапка {target} не в PATH. Добавь её, и команда `slop` заработает везде.")
        if not win:
            print(f'  echo \'export PATH="{target}:$PATH"\' >> ~/.profile   # потом открой терминал заново')
        print(f"А пока можно запускать напрямую: {exe} программа.slop")
    else:
        print("Проверь: slop doctor")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
