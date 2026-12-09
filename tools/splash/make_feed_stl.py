# Feed of the splash: Axial Corrugated 47.088 GHz, f/D 0.4, round WR-22 flange, from the program geometry.
# python tools/splash/make_feed_stl.py feed47.stl
import sys; sys.path[:0]=[str(__import__("pathlib").Path(__file__).resolve().parents[2]), str(__import__("pathlib").Path(__file__).resolve().parents[2] / "core")]
from feedlab_core import geometry, cad
geometry.MOUNT["wg"]="WR-22"
g=geometry.build("axial_corrugated",47.088,fD=0.4)
print(g.params); print("mount",getattr(g,"mount",None) and [ (h.kind,h.dia) for h in g.mount.feed_holes])
print(len(g.polygons))
cad.export_stl(g,sys.argv[1] if len(sys.argv) > 1 else "feed47.stl",tol=0.005)

