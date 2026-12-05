# Rifare l'estrazione di FeedLab-core

Serve se `main` di FeedLab-mm cambia (es. PR #1 «241 GHz») prima che la PR #2 sia unita.

1. Storia dei moduli del core (dal nuovo `main`, con le modifiche nuove):
   ```
   git clone --no-local --single-branch -b main <FeedLab-mm> /tmp/corehist && cd /tmp/corehist
   git filter-repo --force $(for m in $(cat core_modules.txt); do echo --path feedlab/$m.py; done) \
       --path-rename feedlab/:feedlab_core/
   python3 rewrite_imports.py core_modules.txt . --core
   ```
   Poi rimetti `product.py`, i ritocchi a `__init__/project/sim_export/report/drawing/deep_analysis/
   openems_local/i18n` (vedi FeedLab-core PR #1, commit e544e3d e 28f56d2) e `README.md/pyproject.toml/LICENSE`.
   Un modulo nuovo del motore (es. per 241 GHz) va aggiunto a `core_modules.txt`.
2. Nel programma: `git rm feedlab/<moduli del core>.py`, poi
   `python3 tools/core_extract/rewrite_imports.py tools/core_extract/core_modules.txt .`
   (riscrive `from . import X` / `feedlab.X` in `feedlab_core`); negli script `fdtd/ tools/ docs/manual/tools`
   va `import feedlab` prima di `feedlab_core` (mette `core/` nel path).
3. Riporta le modifiche della PR #2 fuori dal core (feedlab/__init__.py, texts.py, app.py, installer, CI,
   test) e aggiorna il submodule `core/` al nuovo commit del core.
4. `pytest -q` (583 test in 1.1.0 + quelli nuovi).
