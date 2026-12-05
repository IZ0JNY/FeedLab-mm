"""Rewrite imports after moving core modules to the feedlab_core package.
usage: rewrite.py CORE_MODS_FILE ROOT [--core]   (ROOT files are edited in place)"""
import re, sys, os
core = set(open(sys.argv[1]).read().split()) - {"__init__"}
root = sys.argv[2]; in_core = "--core" in sys.argv
alt = "|".join(sorted(core, key=len, reverse=True))
EXT = (".py", ".ps1", ".sh", ".yml", ".txt", ".iss", ".toml", ".cfg", ".ini", ".md")
changed = []
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d not in (".git", "core", "__pycache__", "docs", "results")]
    for f in fn:
        if not f.endswith(EXT): continue
        p = os.path.join(dp, f); s = open(p, encoding="utf-8").read(); o = s
        rel = os.path.relpath(p, root)
        is_app_pkg = rel.startswith("feedlab" + os.sep) and not in_core
        if is_app_pkg:
            # relative imports of core modules inside the app package
            s = re.sub(rf"from \.({alt})\b", r"from feedlab_core.\1", s)
            def fix_from_dot(m):
                names = [n.strip() for n in m.group(1).replace("(", "").replace(")", "").split(",") if n.strip()]
                c = [n for n in names if n.split(" as ")[0].strip() in core]
                a = [n for n in names if n not in c]
                out = []
                if a: out.append("from . import " + ", ".join(a))
                if c: out.append("from feedlab_core import " + ", ".join(c))
                return ("\n" + m.group(0)[:len(m.group(0)) - len(m.group(0).lstrip())]).join(out) if out else m.group(0)
            s = re.sub(r"(?m)^[ \t]*from \. import ([^\n(]+|\([^)]*\))", lambda m: m.group(0)[:len(m.group(0))-len(m.group(0).lstrip())] + fix_from_dot(m), s)
        # absolute "from feedlab import a, b" -> split
        def fix_from_abs(m):
            ind = m.group(1); names = [n.strip() for n in m.group(2).replace("(", "").replace(")", "").split(",") if n.strip()]
            c = [n for n in names if n.split(" as ")[0].strip() in core]
            a = [n for n in names if n not in c]
            out = []
            if a: out.append(f"{ind}from feedlab import " + ", ".join(a))
            if c: out.append(f"{ind}from feedlab_core import " + ", ".join(c))
            return "\n".join(out)
        s = re.sub(r"(?m)^([ \t]*)from feedlab import ([^\n(]+|\([^)]*\))", fix_from_abs, s)
        # dotted references feedlab.X (imports, monkeypatch strings, -m feedlab.X, attribute access)
        s = re.sub(rf"\bfeedlab\.({alt})\b", r"feedlab_core.\1", s)
        # file paths feedlab/X.py
        s = re.sub(rf"\bfeedlab/({alt})\.py\b", r"core/feedlab_core/\1.py", s)
        if in_core:
            s = s.replace("from feedlab_core import", "from . import").replace("from feedlab_core.", "from .")
        if s != o:
            open(p, "w", encoding="utf-8").write(s); changed.append(rel)
print(len(changed), "files changed"); print("\n".join(changed))
