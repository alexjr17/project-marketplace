"""Estampa los diseños de una colección siguiendo la tela, con los puntos y ajustes guardados (editor-tela).

  python -I lote_tela.py cs|ng [NN ...]      (sin números: los 12)

Salida: <colección>/fotos-pareja/NN-slug/. Ver colecciones_tela.py y estampar_tela.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import colecciones_tela as ct  # noqa: E402

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ct.COLECCIONES:
        raise SystemExit('uso: lote_tela.py cs|ng [NN ...]')
    col = sys.argv[1]
    for n in [int(x) for x in sys.argv[2:]] or list(ct.COLECCIONES[col]['nombres']):
        print('listo', ct.hacer(col, n).name, 'poses', ct.combo(col, n))
