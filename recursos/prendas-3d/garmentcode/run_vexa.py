"""Prenda de la tienda con GarmentCode: patrón por medidas sobre el maniquí de Vexa y caída simulada.
Uso: python run_vexa.py <nombre> <design.yaml> [cuerpo]"""
import sys, yaml, shutil
from pathlib import Path
sys.path.insert(0, '.')
from assets.garment_programs.meta_garment import MetaGarment
from assets.bodies.body_params import BodyParameters
from pygarment.data_config import Properties
from pygarment.meshgen.boxmeshgen import BoxMesh
from pygarment.meshgen.simulation import run_sim
from pygarment.meshgen.sim_config import PathCofig

def main():
    name, design_path = sys.argv[1], sys.argv[2]
    body_name = sys.argv[3] if len(sys.argv) > 3 else 'tripo'
    BODIES = Path(__import__('os').environ.get('VEXA_BODIES', 'D:/herramientas/gc-bodies'))
    OUT = Path('D:/herramientas/gc-out')
    OUT.mkdir(exist_ok=True)
    body = BodyParameters(str(BODIES / f'{body_name}.yaml'))
    design = yaml.safe_load(open(design_path))['design']
    g = MetaGarment(name, body, design)
    pattern = g.assembly()
    if g.is_self_intersecting():
        print('AVISO: el patrón se cruza consigo mismo')
    folder = Path(pattern.serialize(OUT, to_subfolder=True, with_3d=False, with_text=False, view_ids=False, with_printable=True))
    body.save(folder)
    shutil.copy(design_path, folder)
    spec = folder / f'{name}_specification.json'
    print('patrón:', spec)

    props = Properties(__import__('os').environ.get('VEXA_PROPS', './assets/Sim_props/vexa_sim_props.yaml'))
    props.set_section_stats('sim', fails={}, sim_time={}, spf={}, fin_frame={}, body_collisions={}, self_collisions={})
    props.set_section_stats('render', render_time={})
    sysp = Properties('./system.json')
    paths = PathCofig(in_element_path=folder, out_path=OUT, in_name=name, body_name=body_name, smpl_body=False, add_timestamp=False)
    box = BoxMesh(paths.in_g_spec, props['sim']['config']['resolution_scale'])
    box.load()
    box.serialize(paths, store_panels=False, uv_config=props['render']['config']['uv_texture'])
    props.serialize(paths.element_sim_props)
    run_sim(box.name, props, paths, save_v_norms=False, store_usd=False, optimize_storage=False, verbose=False)
    props.serialize(paths.element_sim_props)
    print('listo:', paths.out_el)


if __name__ == '__main__':   # Windows: el proceso que vigila el primer cuadro no debe volver a correr todo
    main()
