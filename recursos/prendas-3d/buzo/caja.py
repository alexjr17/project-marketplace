"""Malla inicial (boxmesh) de un diseño para ver la colocación. Uso: caja.py <design.yaml> <nombre>"""
import sys, yaml
sys.path.insert(0,'.')
from assets.garment_programs.meta_garment import MetaGarment
from assets.bodies.body_params import BodyParameters
from pygarment.meshgen.boxmeshgen import BoxMesh
from pygarment.meshgen.sim_config import PathCofig
from pathlib import Path
name=sys.argv[2]; OUT=Path('D:/herramientas/gc-out/_caja')
body=BodyParameters('D:/herramientas/gc-bodies-v25/mean_male33s.yaml')
design=yaml.safe_load(open(sys.argv[1]))['design']
g=MetaGarment(name,body,design); pat=g.assembly()
fol=Path(pat.serialize(OUT,to_subfolder=True,with_3d=False,with_text=False,view_ids=False))
paths=PathCofig(in_element_path=fol,out_path=OUT,in_name=name,body_name='mean_male33s',smpl_body=False,add_timestamp=False)
box=BoxMesh(paths.in_g_spec,1.0); box.load(); box.serialize(paths,store_panels=False,uv_config={})
print(paths.g_box_mesh)
