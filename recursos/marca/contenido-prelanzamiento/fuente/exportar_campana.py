"""
Pasa el contenido de marca antes del lanzamiento a la app: arma la campaña de marca «Antes del
lanzamiento» (Social -> Campañas) con las piezas de PLAN.md y sus archivos, y la deja en
api/database/seeders/data/toclex/campanas/antes-del-lanzamiento (campana.json + archivos).
En producción se carga con:  php artisan db:seed --class=ToclexCampanasMarcaSeeder --force

Cada publicación se parte en dos piezas: la del feed (post, carrusel o reel, con su caption) y la
historia (con el texto corto para el estado de WhatsApp, que queda como tarea a mano). Las piezas
marcadas como PENDIENTE en PLAN.md no se exportan.

Uso:  python exportar_campana.py
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO = ROOT.parents[2]
OUT = REPO / 'api' / 'database' / 'seeders' / 'data' / 'toclex' / 'campanas' / 'antes-del-lanzamiento'

NAMES = {
    '01': 'Hola, somos TOCLEX',
    '02': 'Diseña tu suéter en 3 pasos',
    '03': 'Estrena el año con tu diseño',
    '04': 'Cómo pedir',
    '05': 'La tela',
    '06': '¿Qué talla soy?',
    '07': 'Ya casi está',
    '08': 'Esta semana',
}
MONTHS = {'dic': 12, 'ene': 1}


def blocks(text: str):
    parts = re.split(r'^### ', text, flags=re.M)
    for p in parts[1:]:
        head, _, body = p.partition('\n')
        m = re.match(r'(\d\d) · (\d+) (\w+) (\d{4}).*?· (\d{1,2}:\d\d)', head)
        if m:
            yield m, head, body


def code_after(body: str, label: str) -> str:
    m = re.search(r'\*\*' + re.escape(label) + r'[^*]*\*\*\s*```\n(.*?)```', body, flags=re.S)
    return m.group(1).strip() if m else ''


def main() -> int:
    text = (ROOT / 'PLAN.md').read_text(encoding='utf-8')
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    pieces = []
    for m, head, body in blocks(text):
        num, day, mon, year, time = m.groups()
        if 'PENDIENTE' in head or re.search(r'PENDIENTE', body.split('**Caption')[0]):
            print(f'{num}: pendiente, no se exporta')
            continue
        date = f'{year}-{MONTHS[mon]:02d}-{int(day):02d}'
        time = f'{int(time.split(":")[0]):02d}:{time.split(":")[1]}'
        redes = (re.search(r'\*\*Redes:\*\*(.*)', body) or [None, ''])[1].lower()
        fmt = (re.search(r'\*\*Formato:\*\*(.*)', body) or [None, ''])[1].lower()
        purpose = (re.search(r'\*\*Objetivo:\*\*(.*)', body) or [None, ''])[1].strip()
        files = re.findall(r'`([^`]+\.(?:jpg|png|mp4))`', (re.search(r'\*\*Archivos:\*\*(.*)', body) or [None, ''])[1])
        caption = code_after(body, 'Caption')
        estado = code_after(body, 'Estado de WhatsApp')
        name = NAMES.get(num, num)
        folder = OUT / num
        folder.mkdir()

        def take(rel: str, label: str):
            src = ROOT / rel
            if not src.is_file():
                print(f'  falta {rel}', file=sys.stderr)
                return None
            shutil.copy2(src, folder / src.name)
            return {'file': f'{num}/{src.name}', 'label': label}

        stories = [f for f in files if 'historia' in f]
        feed = [f for f in files if f not in stories]
        social = [c for c in ('instagram', 'facebook') if c in redes]
        if feed:
            if 'reel' in fmt:
                kind = 'reel'
                assets = [take(f, 'Reel 9:16' if f.endswith('.mp4') else 'Portada') for f in feed]
            elif 'carrusel' in fmt:
                kind = 'carrusel'
                assets = [take(f, f'Lámina {i + 1}') for i, f in enumerate(feed)]
            else:
                kind = 'post'
                assets = [take(f, 'Post 4:5') for f in feed]
            pieces.append({
                'type': kind, 'title': name, 'purpose': purpose, 'phase': 'expectativa', 'date': date, 'time': time,
                'format': fmt.strip()[:120], 'channels': social + (['tiktok'] if 'tiktok' in redes else []),
                'copy': caption, 'assets': [a for a in assets if a],
            })
        if stories:
            assets = [take(f, f'Historia {i + 1}') for i, f in enumerate(stories)]
            pieces.append({
                'type': 'historia', 'title': f'{name} · historia' if feed else name, 'purpose': purpose, 'phase': 'expectativa',
                'date': date, 'time': time, 'format': 'Historia 9:16', 'channels': social + (['whatsapp'] if 'whatsapp' in redes else []),
                'copy': estado or caption, 'assets': [a for a in assets if a],
            })
        print(f'{num}: {name} ({date} {time})')

    data = {
        'name': 'Antes del lanzamiento',
        'kind': 'marca',
        'summary': 'Contenido de marca del 29 de diciembre al 10 de enero: presentar TOCLEX y el personalizador antes de la primera colección.',
        'startDate': pieces[0]['date'] if pieces else None,
        'pieces': pieces,
    }
    (OUT / 'campana.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'Listo: {len(pieces)} piezas en {OUT}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
