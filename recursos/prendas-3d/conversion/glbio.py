"""Lectura y escritura mínima de .glb (sin compresión ni cuantizar) para los scripts de la Oversize."""
import json
import struct

import numpy as np

CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}


def read(path):
    data = open(path, 'rb').read()
    n = struct.unpack_from('<I', data, 12)[0]
    gj = json.loads(data[20:20 + n])
    off = 20 + n
    blen = struct.unpack_from('<I', data, off)[0]
    binb = data[off + 8: off + 8 + blen]
    return gj, binb


def accessor(gj, binb, i):
    a = gj['accessors'][i]
    bv = gj['bufferViews'][a['bufferView']]
    dt = CT[a['componentType']]
    nc = NC[a['type']]
    start = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    stride = bv.get('byteStride', 0)
    item = np.dtype(dt).itemsize * nc
    if stride and stride != item:
        raw = np.frombuffer(binb, dtype=np.uint8, count=stride * a['count'], offset=start).reshape(a['count'], stride)[:, :item]
        arr = np.frombuffer(raw.tobytes(), dtype=dt).reshape(a['count'], nc)
    else:
        arr = np.frombuffer(binb, dtype=dt, count=a['count'] * nc, offset=start).reshape(a['count'], nc)
    arr = arr.astype(np.float64) if dt != np.uint32 and a['type'] != 'SCALAR' else arr
    if a.get('normalized'):
        mx = {np.int8: 127, np.uint8: 255, np.int16: 32767, np.uint16: 65535}[dt]
        arr = np.maximum(arr / mx, -1.0)
    return arr if nc > 1 else arr.reshape(-1)


def node_matrix(node):
    if 'matrix' in node:
        return np.array(node['matrix']).reshape(4, 4).T
    t = np.array(node.get('translation', [0, 0, 0]))
    r = node.get('rotation', [0, 0, 0, 1])
    s = np.array(node.get('scale', [1, 1, 1]))
    x, y, z, w = r
    R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                  [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                  [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    M = np.eye(4)
    M[:3, :3] = R * s
    M[:3, 3] = t
    return M


def primitives(path):
    """[{material, pos (world), uv, idx}] de todos los nodos con malla."""
    gj, binb = read(path)
    out = []
    for node in gj['nodes']:
        if 'mesh' not in node:
            continue
        M = node_matrix(node)
        for p in gj['meshes'][node['mesh']]['primitives']:
            pos = accessor(gj, binb, p['attributes']['POSITION'])
            pos = (np.c_[pos, np.ones(len(pos))] @ M.T)[:, :3]
            uv = accessor(gj, binb, p['attributes']['TEXCOORD_0']) if 'TEXCOORD_0' in p['attributes'] else None
            idx = accessor(gj, binb, p['indices']).astype(np.int64)
            mat = gj['materials'][p['material']]['name'] if 'material' in p else ''
            out.append({'material': mat, 'pos': pos, 'uv': uv, 'idx': idx.reshape(-1, 3)})
    return out


def _pad(b, ch=b'\0'):
    return b + ch * ((4 - len(b) % 4) % 4)


def write(path, prims, texture_png=None):
    """prims: [{name, pos, nor, uv, idx, color(rgba), roughness}] → un .glb con una malla por pieza."""
    binb = b''
    gj = {'asset': {'version': '2.0', 'generator': 'vexa oversize'}, 'scene': 0, 'scenes': [{'nodes': []}],
          'nodes': [], 'meshes': [], 'materials': [], 'accessors': [], 'bufferViews': [], 'buffers': []}

    def add(arr, ctype, typ, target=None, minmax=False):
        nonlocal binb
        raw = np.ascontiguousarray(arr).tobytes()
        bv = {'buffer': 0, 'byteOffset': len(binb), 'byteLength': len(raw)}
        if target:
            bv['target'] = target
        gj['bufferViews'].append(bv)
        binb = _pad(binb + raw)
        acc = {'bufferView': len(gj['bufferViews']) - 1, 'componentType': ctype, 'count': len(arr), 'type': typ}
        if minmax:
            acc['min'] = arr.min(axis=0).tolist()
            acc['max'] = arr.max(axis=0).tolist()
        gj['accessors'].append(acc)
        return len(gj['accessors']) - 1

    for p in prims:
        attrs = {'POSITION': add(p['pos'].astype(np.float32), 5126, 'VEC3', 34962, True)}
        if p.get('nor') is not None:
            attrs['NORMAL'] = add(p['nor'].astype(np.float32), 5126, 'VEC3', 34962)
        if p.get('uv') is not None:
            attrs['TEXCOORD_0'] = add(p['uv'].astype(np.float32), 5126, 'VEC2', 34962)
        ind = add(p['idx'].astype(np.uint32).reshape(-1), 5125, 'SCALAR', 34963)
        gj['materials'].append({'name': p['name'], 'doubleSided': True, 'pbrMetallicRoughness': {
            'baseColorFactor': list(p.get('color', [1, 1, 1, 1])), 'metallicFactor': 0, 'roughnessFactor': p.get('roughness', 0.9)}})
        gj['meshes'].append({'name': p['name'], 'primitives': [{'attributes': attrs, 'indices': ind, 'material': len(gj['materials']) - 1}]})
        gj['nodes'].append({'name': p['name'], 'mesh': len(gj['meshes']) - 1})
        gj['scenes'][0]['nodes'].append(len(gj['nodes']) - 1)
    gj['buffers'].append({'byteLength': len(binb)})
    js = _pad(json.dumps(gj, separators=(',', ':')).encode(), b' ')
    total = 12 + 8 + len(js) + 8 + len(binb)
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, total))
        f.write(struct.pack('<II', len(js), 0x4E4F534A) + js)
        f.write(struct.pack('<II', len(binb), 0x004E4942) + binb)
