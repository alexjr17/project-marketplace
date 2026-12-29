/**
 * CONSTRUCTED SPIRITS v2 (dic-2026): el lenguaje del MÁRMOL, propio de la colección 1.
 * «Se construye a la vista»: el bloque se parte a golpes y adentro está la camiseta; las lascas caen y rebotan
 * una vez; todo cae y se asienta con peso (lo contrario de NO GRAVITY, donde todo flota).
 * Firma gráfica: la VETA grafito que se vuelve lima al llegar a lo que se vende (escudo, número o llamado),
 * el HALO de semitono cobalto detrás del escudo, el BLOQUE y las LASCAS de mármol real (recortado de la
 * imagen principal de la colección, sin IA). El mármol vive solo en la imagen: los textos no lo nombran.
 * Sin voz, sin IA y sin créditos. Assets en public/cs/v2 (tools/cs_v2_assets.py y tools/cs_v2_marmol.py).
 */
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Audio, Easing, Img, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from 'remotion';
import { SLOGAN_MAYUS } from '../marca';
import { CS, HEAD, SERIF, nn } from '../base';

export { CS, HEAD, SERIF, nn };

/**
 * Barlow Condensed y Source Serif 4 (OFL, en public/cs/fonts). Suelta el cuadro solo DESPUÉS de volver a pintar con la
 * fuente cargada: los titulares se miden con la fuente real y, sin esto, el primer cuadro (y las portadas) salen
 * medidos con la letra de reemplazo.
 */
export const useFuentesCS = () => {
  const [h] = useState(() => delayRender('Fuentes CONSTRUCTED SPIRITS v2'));
  const [listas, setListas] = useState(false);
  useEffect(() => {
    const defs: [string, string, FontFaceDescriptors][] = [
      ['Barlow Condensed', 'BarlowCondensed-Bold.ttf', { weight: '700' }],
      ['Barlow Condensed', 'BarlowCondensed-SemiBold.ttf', { weight: '600' }],
      ['Source Serif 4', 'SourceSerif4-Italic.ttf', { style: 'italic', weight: '200 900' }],
    ];
    Promise.all(defs.map(([fam, file, d]) => new FontFace(fam, `url(${staticFile('cs/fonts/' + file)})`, d).load().then((ff) => { document.fonts.add(ff); })))
      .catch((e) => console.error(e))
      .finally(() => setListas(true));
  }, []);
  useEffect(() => { if (listas) requestAnimationFrame(() => continueRender(h)); }, [listas, h]);
  return listas;
};
export const v2 = (f: string) => staticFile('cs/v2/' + f);
export const cs = (f: string) => staticFile('cs/' + f);
export const GRAFITO = '#4E4945';
export const CIERRE_CS = `CONSTRUCTED SPIRITS · TOCLEX · ${SLOGAN_MAYUS}`;

// ---------------------------------------------------------------- datos de los 12 (plan de campaña §0)
export type Caja = [number, number, number, number];
export type DisenoCS = {
  n: number; slug: string; nombre: string; palabra: string; gancho: string; acento: string; ingles: string;
  colores: string[];
  /** recorte del detalle (en % del PNG), medido a mano para el cuadro 900x980: ninguna letra ni sello partido, ni al empezar ni con el empuje */
  detalle: Caja;
  /** lado quebrado del fragmento: el que no corta lo importante del detalle */
  roto: 'der' | 'izq';
  arte: [number, number]; escudo: [number, number];
  /** enfoque de la espalda en la foto de cerca de la pareja (fracción x, y del centro del estampado) */
  zoom: [number, number];
};
const C1 = ['blanco', 'beige', 'vinotinto'], C2 = ['blanco', 'azul-marino', 'beige'];
export const DISENOS_CS: DisenoCS[] = [
  { n: 1, slug: 'the-signature', nombre: 'THE SIGNATURE', palabra: 'FIRMAR', gancho: 'NADIE FIRMA', acento: 'por ti.', ingles: 'NO ONE CAN SIGN YOUR NAME FOR YOU.', colores: C1, detalle: [48, 0, 80, 39.7], roto: 'der', arte: [1800, 1581], escudo: [813, 900], zoom: [0.3, 0.4] },
  { n: 2, slug: 'ascend', nombre: 'ASCEND', palabra: 'SUBIR', gancho: 'SUBIR ES', acento: 'disciplina.', ingles: 'DISCIPLINE IS A QUIET WAY OF LOVING WHO YOU ARE BECOMING.', colores: C2, detalle: [24, 42, 76, 82], roto: 'izq', arte: [1274, 1800], escudo: [900, 756], zoom: [0.28, 0.38] },
  { n: 3, slug: 'the-watcher', nombre: 'THE WATCHER', palabra: 'MIRAR', gancho: 'VES LO QUE', acento: 'otros no ven.', ingles: 'THE SURFACE IS ONLY WHERE THE STORY BEGINS.', colores: C1, detalle: [22, 26.5, 76, 68.3], roto: 'izq', arte: [1279, 1800], escudo: [650, 900], zoom: [0.29, 0.38] },
  { n: 4, slug: 'the-guardian', nombre: 'THE GUARDIAN', palabra: 'PROTEGER', gancho: 'LA FUERZA QUE', acento: 'no grita.', ingles: "STRENGTH DOESN'T NEED TO RAISE ITS VOICE.", colores: C1, detalle: [38, 34.5, 68, 66], roto: 'izq', arte: [1691, 1800], escudo: [900, 877], zoom: [0.7, 0.37] },
  { n: 5, slug: 'rooted', nombre: 'ROOTED', palabra: 'DE AQUÍ', gancho: 'SOY DE', acento: 'aquí.', ingles: 'WHERE I COME FROM IS WHAT HOLDS ME UP.', colores: C2, detalle: [22, 29.5, 78, 68.1], roto: 'der', arte: [1138, 1800], escudo: [649, 900], zoom: [0.28, 0.4] },
  { n: 6, slug: 'unfinished', nombre: 'UNFINISHED', palabra: 'EN PROCESO', gancho: 'EN PROCESO,', acento: 'y está bien.', ingles: 'I AM NOT DONE. EVERY MARK IS PART OF THE SHAPE.', colores: C2, detalle: [35, 23.3, 95, 66.7], roto: 'izq', arte: [1195, 1800], escudo: [882, 900], zoom: [0.29, 0.42] },
  { n: 7, slug: 'boundary', nombre: 'BOUNDARY', palabra: 'MIS LÍMITES', gancho: 'MIS LÍMITES', acento: 'los pongo yo.', ingles: 'KNOWING WHERE YOU END IS HOW YOU KNOW WHO YOU ARE.', colores: C2, detalle: [49, 12, 88, 50.8], roto: 'der', arte: [1644, 1800], escudo: [707, 900], zoom: [0.29, 0.4] },
  { n: 8, slug: 'mended', nombre: 'MENDED', palabra: 'REPARARSE', gancho: 'MÁS FUERTE POR', acento: 'la cicatriz.', ingles: 'WHAT BROKE ME IS WHERE THE LIGHT GOT IN.', colores: C2, detalle: [20, 32, 66, 66.8], roto: 'izq', arte: [1250, 1800], escudo: [848, 900], zoom: [0.29, 0.43] },
  { n: 9, slug: 'kindred', nombre: 'KINDRED', palabra: 'JUNTOS', gancho: 'NADIE SE CONSTRUYE', acento: 'solo.', ingles: 'WE WERE NEVER MEANT TO CARRY IT ALONE.', colores: C2, detalle: [26, 3, 74, 51.7], roto: 'der', arte: [1676, 1800], escudo: [822, 900], zoom: [0.7, 0.4] },
  { n: 10, slug: 'signal', nombre: 'SIGNAL', palabra: 'DECIDIR', gancho: 'CUANDO DECIDO,', acento: 'se nota.', ingles: 'IN A WORLD OF NOISE, BE THE ONE CLEAR SIGN.', colores: C1, detalle: [22, 2, 78, 41], roto: 'izq', arte: [1150, 1800], escudo: [487, 900], zoom: [0.7, 0.4] },
  { n: 11, slug: 'leap', nombre: 'LEAP', palabra: 'SALTAR', gancho: 'SALTA SIN', acento: 'esperar permiso.', ingles: 'READY IS A FEELING THAT ARRIVES AFTER YOU JUMP.', colores: C1, detalle: [18, 51, 62, 85.5], roto: 'der', arte: [1296, 1800], escudo: [601, 900], zoom: [0.28, 0.4] },
  { n: 12, slug: 'horizon', nombre: 'HORIZON', palabra: 'IR POR MÁS', gancho: 'VOY', acento: 'por más.', ingles: 'THE LONG VIEW IS A PROMISE YOU MAKE TO YOURSELF.', colores: C1, detalle: [22.5, 44, 77.5, 84], roto: 'izq', arte: [1204, 1800], escudo: [804, 900], zoom: [0.3, 0.4] },
];
export const D = (n: number) => DISENOS_CS[n - 1];
const NOMBRE_COLOR: Record<string, string> = { blanco: 'Blanco', beige: 'Beige', vinotinto: 'Vinotinto', 'azul-marino': 'Azul marino' };
export const nombreColor = (c: string) => NOMBRE_COLOR[c] ?? c;
/** Color que mejor contrasta con el gris del set (va adelante). */
export const colorPrincipal = (d: DisenoCS) => (d.colores.includes('vinotinto') ? 'vinotinto' : 'azul-marino');

// ---------------------------------------------------------------- utilidades
const ease = Easing.out(Easing.cubic);
export const entra = (f: number, d = 0, dur = 10) => interpolate(f, [d, d + dur], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease });
export const lin = (f: number, a: number, b: number, v0: number, v1: number, e?: (t: number) => number) => interpolate(f, [a, b], [v0, v1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e });
/** Número pseudoaleatorio estable (0..1) para una semilla. */
export const azar = (s: number) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

let lienzo: CanvasRenderingContext2D | null = null;
/** Ancho real de un texto con la fuente ya cargada (para que nada se corte). */
export const mide = (txt: string, font: string, esp = 0) => {
  if (typeof document === 'undefined') return txt.length * 40;
  lienzo = lienzo ?? document.createElement('canvas').getContext('2d');
  lienzo!.font = font;
  const px = parseFloat(font.match(/(\d+(\.\d+)?)px/)?.[1] ?? '40');
  return lienzo!.measureText(txt).width + esp * px * Math.max(0, txt.length - 1);
};
const cabe = (txt: string, fam: string, peso: string, estilo: string, max: number, ancho: number, esp = 0) => {
  const w = mide(txt, `${estilo} ${peso} 100px ${fam}`, esp);
  return Math.min(max, Math.floor((ancho / w) * 100));
};

// ---------------------------------------------------------------- golpe: la cámara recibe el impacto
/** Sacudida corta y seca en cada golpe (6 cuadros), con un empujón de escala. Nada de rebote elástico. */
export const golpeCam = (f: number, ts: number[], fuerza = 1) => {
  let x = 0, y = 0, s = 0;
  for (const t of ts) {
    const k = f - t;
    if (k < 0 || k > 7) continue;
    const a = (1 - k / 7) * fuerza;
    x += Math.sin(k * 2.7 + t) * 7 * a; y += Math.cos(k * 3.1 + t) * 9 * a; s += 0.022 * a;
  }
  return { x, y, s };
};
export const Camara: React.FC<{ golpes: number[]; fuerza?: number; children: React.ReactNode }> = ({ golpes, fuerza, children }) => {
  const f = useCurrentFrame();
  const g = golpeCam(f, golpes, fuerza);
  return <AbsoluteFill style={{ transform: `translate(${g.x}px, ${g.y}px) scale(${1 + g.s})` }}>{children}</AbsoluteFill>;
};

// ---------------------------------------------------------------- fondos
/** La pared de papel gris piedra del set, con la cámara que empuja apenas. */
export const Papel: React.FC<{ zoom?: [number, number]; dur?: number }> = ({ zoom = [1, 1.04], dur = 90 }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: CS.paper }}>
      <Img src={cs('paper-9x16.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${lin(f, 0, dur, zoom[0], zoom[1])})` }} />
    </AbsoluteFill>
  );
};
/** Tela negra (el fondo de los estampados): negro cálido con viñeta, nunca un negro plano de pantalla. */
export const Tela: React.FC = () => (
  <AbsoluteFill style={{ background: 'radial-gradient(ellipse 90% 70% at 42% 40%, #222020 0%, #161515 55%, #0d0c0c 100%)' }} />
);

// ---------------------------------------------------------------- foto encuadrada (la cámara se acerca a la prenda)
/**
 * Foto que llena su caja W×H. `ver` es qué fracción del ancho de la foto se ve (de [inicio, fin]: la cámara empuja)
 * y (fx, fy) el punto de la prenda que queda al centro. Nunca deja ver el borde de la foto.
 */
export const Encuadre: React.FC<{ img: string; iw: number; ih: number; W: number; H: number; fx?: number; fy?: number; ver?: [number, number]; dur?: number; delay?: number; style?: React.CSSProperties }> = ({ img, iw, ih, W, H, fx = 0.5, fy = 0.5, ver = [1, 1], dur = 60, delay = 0, style }) => {
  const f = useCurrentFrame();
  const v = lin(f, delay, delay + dur, ver[0], ver[1], Easing.inOut(Easing.sin));
  const k = Math.max(W / (iw * v), H / ih);
  const w = iw * k, h = ih * k;
  const left = Math.min(0, Math.max(W - w, W / 2 - fx * w));
  const top = Math.min(0, Math.max(H - h, H / 2 - fy * h));
  return (
    <div style={{ position: 'absolute', inset: 0, overflow: 'hidden', ...style }}>
      <Img src={img} style={{ position: 'absolute', left, top, width: w, height: h, maxWidth: 'none', display: 'block' }} />
    </div>
  );
};

/** Sombra de escultura: la luz viene de arriba a la izquierda, la sombra cae larga abajo a la derecha. */
export const SOMBRA = 'drop-shadow(10px 22px 18px rgba(40,34,30,.38)) drop-shadow(26px 54px 44px rgba(40,34,30,.22))';

// ---------------------------------------------------------------- cae y se asienta
/**
 * Lo que entra, entra cayendo: baja con aceleración (gravedad), golpea en `impacto` y se asienta con un aplaste
 * corto. Nunca flota. Envuelve una caja absoluta x,y,w,h.
 */
export const Cae: React.FC<{ x: number; y: number; w: number; h: number; desde?: number; impacto: number; caida?: number; rot?: number; sombra?: boolean; children: React.ReactNode; style?: React.CSSProperties }> = ({ x, y, w, h, desde = 800, impacto, caida = 12, rot = 0, sombra = true, children, style }) => {
  const f = useCurrentFrame();
  const t = lin(f, impacto - caida, impacto, 0, 1, Easing.in(Easing.quad));
  const dy = -(1 - t) * desde;
  const k = f - impacto;
  const aplaste = k >= 0 && k < 8 ? Math.sin((k / 8) * Math.PI) * 0.025 : 0;
  const r = rot * (1 - t * 0.6) + (k >= 0 ? rot * 0.4 : rot * 0.4);
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, transform: `translateY(${dy}px) rotate(${r}deg) scale(${1 + aplaste * 0.6}, ${1 - aplaste})`, transformOrigin: '50% 100%', filter: sombra ? SOMBRA : undefined, visibility: f < impacto - caida ? 'hidden' : 'visible', ...style }}>
      {children}
    </div>
  );
};

// ---------------------------------------------------------------- la veta (firma de la colección)
type P = [number, number];
const catmull = (pts: P[], paso = 5): P[] => {
  const p = [pts[0], ...pts, pts[pts.length - 1]];
  const out: P[] = [];
  for (let i = 1; i < p.length - 2; i++) {
    const [p0, p1, p2, p3] = [p[i - 1], p[i], p[i + 1], p[i + 2]];
    const n = Math.max(2, Math.floor(Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / paso));
    for (let j = 0; j < n; j++) {
      const t = j / n, t2 = t * t, t3 = t2 * t;
      const c = (a: number, b: number, cc: number, d: number) => 0.5 * (2 * b + (-a + cc) * t + (2 * a - 5 * b + 4 * cc - d) * t2 + (-a + 3 * b - 3 * cc + d) * t3);
      out.push([c(p0[0], p1[0], p2[0], p3[0]), c(p0[1], p1[1], p2[1], p3[1])]);
    }
  }
  out.push(pts[pts.length - 1]);
  return out;
};
/** Puntos de una veta: sigue los puntos guía con ondas largas y quiebres secos (la veta cambia de rumbo, no tiembla). */
export const vetaPuntos = (guia: P[], amp: number, semilla: number): P[] => {
  const c = catmull(guia);
  let s = 0;
  const largo = [0];
  for (let i = 1; i < c.length; i++) { s += Math.hypot(c[i][0] - c[i - 1][0], c[i][1] - c[i - 1][1]); largo.push(s); }
  const nudos: number[] = [0]; const vals: number[] = [0];
  let acc = 0, k = 0;
  while (acc < s) { acc += 70 + azar(semilla * 7 + k) * 100; nudos.push(acc); vals.push((azar(semilla * 13 + k) - 0.5) * 1.6); k++; }
  const quiebre = (u: number) => { let i = 0; while (i < nudos.length - 2 && nudos[i + 1] < u) i++; const t = (u - nudos[i]) / Math.max(1, nudos[i + 1] - nudos[i]); return vals[i] + (vals[i + 1] - vals[i]) * Math.min(1, t); };
  const f1 = azar(semilla) * 6.3, f2 = azar(semilla + 1) * 6.3;
  return c.map((q, i) => {
    const a = c[Math.max(0, i - 1)], b = c[Math.min(c.length - 1, i + 1)];
    const tx = b[0] - a[0], ty = b[1] - a[1], L = Math.hypot(tx, ty) || 1;
    const u = largo[i];
    const off = (Math.sin((u / 520) * 6.283 + f1) + 0.42 * Math.sin((u / 210) * 6.283 + f2) + quiebre(u)) * amp;
    return [q[0] - (ty / L) * off, q[1] + (tx / L) * off];
  });
};
const aD = (pts: P[]) => 'M ' + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' L ');

/**
 * La veta de mármol: grafito, con su velo gris y dos ramas que se afinan. Se dibuja de `desde` a `desde+dur`.
 * Desde `lima` (fracción del largo) se enciende en lima: es donde llega a lo que se vende.
 * Va siempre por detrás de las fotos y nunca encima del arte.
 */
export const Veta: React.FC<{ guia: P[]; ancho?: number; amp?: number; semilla?: number; desde?: number; dur?: number; lima?: number; ramas?: number; opacidad?: number }> = ({ guia, ancho = 6, amp = 9, semilla = 3, desde = 0, dur = 24, lima, ramas = 2, opacidad = 1 }) => {
  const f = useCurrentFrame();
  const pts = vetaPuntos(guia, amp, semilla);
  const p = lin(f, desde, desde + dur, 0, 1, Easing.inOut(Easing.cubic));
  if (p <= 0) return null;
  const corte = lima !== undefined ? Math.floor(pts.length * lima) : pts.length;
  const gris = pts.slice(0, corte + 1), verde = pts.slice(corte);
  const pg = lima !== undefined ? Math.min(1, p / lima) : p;
  const pl = lima !== undefined ? Math.max(0, (p - lima) / (1 - lima)) : 0;
  const brillo = lima !== undefined ? lin(f, desde + dur, desde + dur + 10, 0, 1) : 0;
  const ramasD = Array.from({ length: ramas }, (_, i) => {
    const j = Math.floor(gris.length * (0.25 + 0.5 * azar(semilla * 31 + i)));
    const o = gris[Math.min(j, gris.length - 1)], q = gris[Math.min(j + 6, gris.length - 1)];
    const ang = Math.atan2(q[1] - o[1], q[0] - o[0]) + (azar(semilla * 17 + i) > 0.5 ? 1 : -1) * (0.35 + 0.4 * azar(semilla + i * 5));
    const lg = 160 + azar(semilla * 3 + i) * 220;
    const g: P[] = [o, [o[0] + Math.cos(ang) * lg * 0.5, o[1] + Math.sin(ang) * lg * 0.5], [o[0] + Math.cos(ang + 0.15) * lg, o[1] + Math.sin(ang + 0.15) * lg]];
    return { d: aD(vetaPuntos(g, 3, semilla + i + 9)), t: j / gris.length };
  });
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', pointerEvents: 'none', opacity: opacidad }} width={1} height={1}>
      <path d={aD(gris)} pathLength={1} fill="none" stroke={GRAFITO} strokeOpacity={0.16} strokeWidth={ancho * 5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray="1 1" strokeDashoffset={1 - pg} style={{ filter: 'blur(6px)' }} />
      <path d={aD(gris)} pathLength={1} fill="none" stroke={GRAFITO} strokeWidth={ancho} strokeLinecap="round" strokeLinejoin="round" strokeDasharray="1 1" strokeDashoffset={1 - pg} />
      {ramasD.map((r, i) => pg > r.t && (
        <path key={i} d={r.d} pathLength={1} fill="none" stroke={GRAFITO} strokeWidth={Math.max(1.4, ancho * 0.38)} strokeLinecap="round" strokeDasharray="1 1" strokeDashoffset={1 - Math.min(1, (pg - r.t) / 0.25)} />
      ))}
      {lima !== undefined && pl > 0 && (
        <>
          <path d={aD(verde)} pathLength={1} fill="none" stroke={CS.mark} strokeOpacity={0.35 * brillo} strokeWidth={ancho * 4} strokeLinecap="round" strokeDasharray="1 1" strokeDashoffset={1 - pl} style={{ filter: 'blur(7px)' }} />
          <path d={aD(verde)} pathLength={1} fill="none" stroke={CS.mark} strokeWidth={ancho * 1.5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray="1 1" strokeDashoffset={1 - pl} />
        </>
      )}
    </svg>
  );
};

// ---------------------------------------------------------------- el halo de semitono cobalto
/** Puntos sólidos de una trama girada 22° que se achican hacia afuera, descentrado hacia la luz. Crece en `dur`. */
export const Halo: React.FC<{ cx: number; cy: number; rIn: number; rOut: number; paso?: number; desde?: number; dur?: number; dx?: number; dy?: number; color?: string }> = ({ cx, cy, rIn, rOut, paso = 15, desde = 0, dur = 16, dx = -0.09, dy = -0.1, color = CS.accent }) => {
  const f = useCurrentFrame();
  const p = lin(f, desde, desde + dur, 0, 1, ease);
  if (p <= 0) return null;
  const R = rIn + (rOut - rIn) * p;
  const ox = cx + dx * rOut, oy = cy + dy * rOut;
  const a = (22 * Math.PI) / 180;
  const n = Math.ceil(rOut / paso) + 1;
  const dots: React.ReactNode[] = [];
  for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) {
    const x = (i * Math.cos(a) - j * Math.sin(a)) * paso, y = (i * Math.sin(a) + j * Math.cos(a)) * paso;
    const dist = Math.hypot(x, y);
    if (dist > R) continue;
    const t = 1 - Math.max(0, dist - rIn * p) / Math.max(1, R - rIn * p);
    const rr = paso * 0.46 * Math.pow(t, 0.9);
    if (rr < 1.1) continue;
    dots.push(<circle key={`${i}_${j}`} cx={ox + x} cy={oy + y} r={rr} />);
  }
  return <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', pointerEvents: 'none' }} width={1} height={1}><g fill={color}>{dots}</g></svg>;
};

/** El escudo estampado en tela negra real, completo en su círculo, con su halo cobalto detrás. Cae y se asienta. */
export const Escudo: React.FC<{ n: number; cx: number; cy: number; d: number; impacto?: number; halo?: boolean }> = ({ n, cx, cy, d, impacto = 0, halo = true }) => {
  const f = useCurrentFrame();
  const p = lin(f, impacto - 8, impacto, 0, 1, Easing.in(Easing.quad));
  const k = f - impacto;
  const aplaste = k >= 0 && k < 6 ? Math.sin((k / 6) * Math.PI) * 0.04 : 0;
  return (
    <>
      {halo && <Halo cx={cx} cy={cy} rIn={d * 0.36} rOut={d * 0.66} desde={impacto} dur={14} />}
      <div style={{ position: 'absolute', left: cx - d / 2, top: cy - d / 2, width: d, height: d, transform: `translateY(${-(1 - p) * 700}px) scale(${1 + aplaste})`, filter: SOMBRA, visibility: f < impacto - 8 ? 'hidden' : 'visible' }}>
        <Img src={v2(`escudo/${nn(n)}.png`)} style={{ width: '100%', height: '100%', display: 'block' }} />
      </div>
    </>
  );
};

// ---------------------------------------------------------------- bloque, grieta y lascas
/** Silueta de bloque tallado a mano: un rectángulo con las esquinas y los bordes desportillados. */
export const silueta = (w: number, h: number, semilla: number): P[] => {
  const pts: P[] = [];
  const lado = (x0: number, y0: number, x1: number, y1: number, n: number, k: number) => {
    for (let i = 0; i < n; i++) {
      const t = i / n;
      const j = (azar(semilla * 11 + k * 7 + i) - 0.5) * 22;
      const nx = -(y1 - y0), ny = x1 - x0, L = Math.hypot(nx, ny);
      pts.push([x0 + (x1 - x0) * t + (nx / L) * j * (i === 0 ? 0 : 1), y0 + (y1 - y0) * t + (ny / L) * j * (i === 0 ? 0 : 1)]);
    }
  };
  const c = 26;
  lado(c, 0, w - c * 0.6, 0, 7, 1); lado(w, c * 0.8, w, h - c, 9, 2); lado(w - c, h, c * 0.7, h, 7, 3); lado(0, h - c * 0.6, 0, c, 9, 4);
  return pts;
};
const poli = (pts: P[]) => `polygon(${pts.map((p) => `${p[0].toFixed(1)}px ${p[1].toFixed(1)}px`).join(', ')})`;

/** Cara de mármol real (textura de la imagen principal) con la luz de escultura: arriba a la izquierda. */
export const Marmol: React.FC<{ w: number; h: number; pos?: string; luz?: boolean; style?: React.CSSProperties }> = ({ w, h, pos = '50% 30%', luz = true, style }) => (
  <div style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, backgroundImage: `url(${v2('marmol.jpg')})`, backgroundSize: 'cover', backgroundPosition: pos, ...style }}>
    {luz && <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(135deg, rgba(255,255,255,.18) 0%, rgba(255,255,255,0) 40%, rgba(60,52,46,.16) 100%)' }} />}
  </div>
);

/**
 * El bloque que se parte: una grieta lima lo recorre de arriba abajo (dos golpes) y en `abre` las dos mitades
 * se separan con peso, dejando ver lo que hay detrás (children, dentro de la misma caja). Suelta lascas.
 */
export const BloqueParte: React.FC<{ x: number; y: number; w: number; h: number; golpes: [number, number]; abre: number; semilla?: number; grieta?: number[]; children?: React.ReactNode; suelo?: number; apertura?: number; abreDur?: number }> = ({ x, y, w, h, golpes, abre, semilla = 4, grieta = [0.52, 0.46, 0.58, 0.49, 0.55, 0.47, 0.53], children, suelo = 1640, apertura = 0.62, abreDur = 22 }) => {
  const f = useCurrentFrame();
  const sil = silueta(w, h, semilla);
  const gp: P[] = grieta.map((gx, i) => [gx * w + (azar(semilla + i) - 0.5) * 30, (i / (grieta.length - 1)) * h]);
  gp[0][1] = -10; gp[gp.length - 1][1] = h + 10;
  const izq: P[] = [[-40, -40], ...gp, [-40, h + 40]];
  const der: P[] = [[w + 40, -40], ...gp, [w + 40, h + 40]];
  const dib = Math.min(lin(f, golpes[0], golpes[0] + 5, 0, 0.55), 0.55) + lin(f, golpes[1], golpes[1] + 5, 0, 0.45);
  const o = lin(f, abre, abre + abreDur, 0, 1, Easing.out(Easing.quad));
  const caeO = apertura < 0.4 ? 0 : lin(f, abre + 4, abre + abreDur + 2, 0, 1, Easing.in(Easing.quad));
  const mitad = (pts: P[], lado: -1 | 1) => (
    <div style={{ position: 'absolute', inset: 0, transform: `translate(${lado * o * w * apertura}px, ${caeO * 120}px) rotate(${lado * o * 7 * Math.min(1, apertura / 0.5)}deg)`, transformOrigin: lado < 0 ? '0% 100%' : '100% 100%', filter: SOMBRA }}>
      <div style={{ position: 'absolute', inset: 0, clipPath: poli(sil) }}>
        <div style={{ position: 'absolute', inset: 0, clipPath: poli(pts) }}>
          <Marmol w={w} h={h} pos={`${50 + semilla * 7}% 40%`} />
          {/* la cara de la fractura: más oscura y rugosa */}
          {o > 0 && <div style={{ position: 'absolute', inset: 0, boxShadow: `inset ${-lado * 18}px 0 26px rgba(70,62,55,.35)` }} />}
        </div>
      </div>
    </div>
  );
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h }}>
      {o > 0 && <div style={{ position: 'absolute', inset: 0 }}>{children}</div>}
      {apertura < 0.4 || o < 1 || f < abre + 40 ? (
        <>
          {mitad(izq, -1)}
          {mitad(der, 1)}
          {o < 0.3 && dib > 0 && (
            <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }} width={w} height={h}>
              <path d={aD(gp)} pathLength={1} fill="none" stroke={CS.mark} strokeOpacity={0.4} strokeWidth={16} strokeDasharray="1 1" strokeDashoffset={1 - dib} style={{ filter: 'blur(6px)' }} />
              <path d={aD(gp)} pathLength={1} fill="none" stroke={CS.mark} strokeWidth={6} strokeLinejoin="round" strokeDasharray="1 1" strokeDashoffset={1 - dib} />
            </svg>
          )}
        </>
      ) : null}
      <Lascas x={w / 2} y={h * 0.35} desde={abre} n={6} suelo={suelo - y} semilla={semilla} />
      <Polvo x={w / 2} y={h * 0.4} desde={golpes[0]} />
      <Polvo x={w / 2} y={h * 0.6} desde={abre} n={30} />
    </div>
  );
};

/**
 * Lascas de mármol: esquirlas que saltan desde (x, y), caen con gravedad, rebotan una vez en el suelo y se quedan.
 */
export const Lascas: React.FC<{ x: number; y: number; desde: number; n?: number; suelo: number; semilla?: number; fuerza?: number; tam?: number; hacia?: 1 | -1 }> = ({ x, y, desde, n = 5, suelo, semilla = 1, fuerza = 1, tam = 1, hacia }) => {
  const f = useCurrentFrame();
  const t0 = f - desde;
  if (t0 < 0) return null;
  return (
    <>
      {Array.from({ length: n }, (_, i) => {
        const r = (k: number) => azar(semilla * 97 + i * 13 + k);
        const vx = (hacia ? hacia * (4 + r(1) * 12) : (r(1) - 0.5) * 26) * fuerza, vy = -(8 + r(2) * 14) * fuerza, g = 1.6;
        const s = (34 + r(3) * 46) * tam;
        // tiempo hasta el suelo
        const piso = suelo - s * 0.4;
        const tc = (-vy + Math.sqrt(vy * vy + 2 * g * Math.max(1, piso - y))) / g;
        let px: number, py: number, rot: number;
        const w0 = (r(4) - 0.5) * 30;
        if (t0 < tc) { px = x + vx * t0; py = y + vy * t0 + 0.5 * g * t0 * t0; rot = w0 * t0; }
        else {
          const vb = -(vy + g * tc) * 0.32, tb = t0 - tc, tr = (-2 * vb) / g;
          const xb = x + vx * tc;
          if (tb < tr) { px = xb + vx * 0.4 * tb; py = piso + vb * tb + 0.5 * g * tb * tb; }
          else { px = xb + vx * 0.4 * tr; py = piso; }
          rot = w0 * tc + w0 * 0.3 * Math.min(tb, tr);
        }
        const forma: P[] = Array.from({ length: 6 }, (_, k) => { const a = (k / 6) * 6.283 + r(10 + k) * 0.6; const rr = s * (0.32 + r(20 + k) * 0.22); return [s / 2 + Math.cos(a) * rr, s / 2 + Math.sin(a) * rr * 0.8]; });
        return (
          <div key={i} style={{ position: 'absolute', left: px - s / 2, top: py - s / 2, width: s, height: s, transform: `rotate(${rot}deg)`, filter: 'drop-shadow(3px 6px 4px rgba(40,34,30,.35))' }}>
            <div style={{ position: 'absolute', inset: 0, clipPath: poli(forma) }}>
              <Marmol w={s} h={s} pos={`${r(5) * 100}% ${r(6) * 100}%`} />
            </div>
          </div>
        );
      })}
    </>
  );
};

/** Polvo del golpe: nube corta que se abre y se asienta (no brilla). */
export const Polvo: React.FC<{ x: number; y: number; desde: number; n?: number; ancho?: number }> = ({ x, y, desde, n = 22, ancho = 1 }) => {
  const f = useCurrentFrame();
  const t = f - desde;
  if (t < 0 || t > 34) return null;
  return (
    <>
      {Array.from({ length: n }, (_, i) => {
        const r = (k: number) => azar(desde * 3 + i * 7 + k);
        const a = r(1) * 6.283, v = (4 + r(2) * 10) * ancho;
        const p = 1 - Math.pow(1 - t / 34, 2);
        const px = x + Math.cos(a) * v * 34 * p * 0.5, py = y + Math.sin(a) * v * 14 * p * 0.5 + t * 0.8;
        const s = 10 + r(3) * 26 + t * 1.3;
        return <div key={i} style={{ position: 'absolute', left: px - s / 2, top: py - s / 2, width: s, height: s, borderRadius: '50%', background: '#efe9e0', opacity: 0.55 * (1 - t / 34), filter: 'blur(4px)' }} />;
      })}
    </>
  );
};

/** El bloque bajo del set (mármol real recortado) como base: la prenda se apoya en él. */
export const Pedestal: React.FC<{ cx: number; top: number; w: number }> = ({ cx, top, w }) => {
  const h = w * (684 / 1140);
  return <Img src={v2('bloque-bajo.png')} style={{ position: 'absolute', left: cx - w / 2, top, width: w, height: h, filter: SOMBRA }} />;
};

// ---------------------------------------------------------------- el fragmento (detalle del arte en piedra partida)
/**
 * Un recorte del arte (caja en % del PNG) sobre tela negra, dentro de una forma de piedra con UN solo borde quebrado
 * (el lado `roto`). El borde de mármol asoma por el lado quebrado. El quiebre nunca corta el detalle (va en el margen).
 */
export const Fragmento: React.FC<{ n: number; caja: Caja; W: number; H: number; roto?: 'der' | 'izq' | 'abajo'; ver?: [number, number]; dur?: number; semilla?: number; completo?: number }> = ({ n, caja, W, H, roto = 'der', ver = [1, 1.06], dur = 60, semilla = 2, completo }) => {
  const f = useCurrentFrame();
  const d = D(n);
  const [aw, ah] = d.arte;
  // el detalle LLENA la forma (nada fuera de su caja); en `completo` hay un CORTE SECO en el golpe al arte completo,
  // que CABE entero con margen (más ancho que el quiebre). Sin alejamiento intermedio: así ninguna letra se ve partida.
  const p = completo !== undefined && f >= completo ? 1 : 0;
  const z = lin(f, 0, dur, ver[0], ver[1], Easing.inOut(Easing.sin));
  const bw = ((caja[2] - caja[0]) / 100) * aw, bh = ((caja[3] - caja[1]) / 100) * ah;
  const asienta = p && completo !== undefined ? 1 + 0.035 * Math.max(0, 1 - (f - completo) / 8) : 1;
  const k = p ? Math.min(W / aw, H / ah) * 0.86 * asienta : Math.max(W / bw, H / bh) * z;
  const cx = (p ? 0.5 : (caja[0] + caja[2]) / 200) * aw, cy = (p ? 0.5 : (caja[1] + caja[3]) / 200) * ah;
  const q = 26; // margen del quiebre: el quiebre vive fuera del detalle
  const quiebre: P[] = Array.from({ length: 9 }, (_, i) => [i / 8, (azar(semilla * 5 + i) - 0.5) * 2]);
  let forma: P[];
  if (roto === 'der') forma = [[0, 0], [W - q, 0], ...quiebre.map(([t, j]) => [W - q + j * q, t * H] as P), [W - q, H], [0, H]];
  else if (roto === 'izq') forma = [[q, 0], [W, 0], [W, H], [q, H], ...quiebre.reverse().map(([t, j]) => [q + j * q, t * H] as P)];
  else forma = [[0, 0], [W, 0], [W, H - q], ...quiebre.reverse().map(([t, j]) => [t * W, H - q + j * q] as P), [0, H - q]];
  const borde = forma.map(([px, py]) => [px + (roto === 'der' ? 14 : roto === 'izq' ? -14 : 0), py + (roto === 'abajo' ? 14 : 0)] as P);
  return (
    <div style={{ position: 'absolute', inset: 0, filter: SOMBRA }}>
      <div style={{ position: 'absolute', inset: 0, clipPath: poli(borde) }}><Marmol w={W} h={H} pos="30% 60%" /></div>
      <div style={{ position: 'absolute', inset: 0, clipPath: poli(forma), background: '#151414', overflow: 'hidden' }}>
        <Img src={v2(`arte/${nn(n)}-espalda.png`)} style={{ position: 'absolute', left: W / 2 - cx * k, top: H / 2 - cy * k, width: aw * k, height: ah * k, maxWidth: 'none', display: 'block' }} />
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- textos
/**
 * Titular CS: Barlow Condensed bold en mayúsculas, alineado a la izquierda, y el acento en Source Serif itálica
 * cobalto. Se revela con un barrido diagonal, como un corte de cincel. Se mide con la fuente real (nada se corta).
 */
export const Titular: React.FC<{ linea?: string; acento?: string; x?: number; y: number; size?: number; accSize?: number; color?: string; accColor?: string; delay?: number; ancho?: number; quieto?: boolean; sale?: number }> = ({ linea, acento, x = 80, y, size = 150, accSize, color = CS.ink, accColor = CS.accent, delay = 0, ancho = 860, quieto, sale }) => {
  const f = useCurrentFrame();
  const lineas = linea ? linea.split('\n') : [];
  const s = lineas.length ? Math.min(...lineas.map((l) => cabe(l.toUpperCase(), '"Barlow Condensed"', '700', 'normal', size, ancho))) : 0;
  const a = acento ? cabe(acento, '"Source Serif 4"', '600', 'italic', accSize ?? Math.round(size * 0.8), ancho) : 0;
  const barre = (d: number) => (quieto ? 130 : lin(f, d, d + 9, -30, 130, Easing.out(Easing.quad)));
  const corte = (pct: number) => `polygon(0 0, ${pct}% 0, ${pct - 22}% 100%, 0 100%)`;
  const fuera = sale !== undefined && !quieto ? lin(f, sale, sale + 6, 0, 1, Easing.in(Easing.quad)) : 0;
  if (fuera >= 1) return null;
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: ancho, opacity: 1 - fuera, transform: `translateY(${fuera * 30}px)` }}>
      {lineas.map((l, i) => (
        <div key={i} style={{ fontFamily: HEAD, fontWeight: 700, fontSize: s, lineHeight: 0.92, textTransform: 'uppercase', color, whiteSpace: 'nowrap', clipPath: corte(barre(delay + i * 3)), letterSpacing: '-0.003em' }}>{l}</div>
      ))}
      {acento && <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600, fontSize: a, lineHeight: 1.1, color: accColor, whiteSpace: 'nowrap', clipPath: corte(barre(delay + lineas.length * 3 + 2)), marginTop: lineas.length ? a * 0.04 : 0 }}>{acento}</div>}
    </div>
  );
};

export const Micro: React.FC<{ texto: string; x?: number; y: number; color?: string; punto?: boolean; size?: number; delay?: number; espaciado?: number; quieto?: boolean; ancho?: number }> = ({ texto, x = 80, y, color = CS.ink, punto, size = 26, delay = 0, espaciado = 0.28, quieto, ancho = 860 }) => {
  const f = useCurrentFrame();
  const p = quieto ? 1 : entra(f, delay, 8);
  const s = Math.min(size, cabe(texto.toUpperCase(), '"Barlow Condensed"', '600', 'normal', size, ancho - (punto ? size * 1.1 : 0), espaciado));
  return (
    <div style={{ position: 'absolute', left: x, top: y, fontFamily: HEAD, fontWeight: 600, fontSize: s, letterSpacing: `${espaciado}em`, textTransform: 'uppercase', color, opacity: p, transform: `translateY(${(1 - p) * 16}px)`, whiteSpace: 'nowrap', lineHeight: 1.3 }}>
      {punto && <span style={{ display: 'inline-block', width: s * 0.5, height: s * 0.5, borderRadius: '50%', background: CS.mark, marginRight: s * 0.55, position: 'relative', top: -s * 0.08 }} />}
      {texto}
    </div>
  );
};

/** Sello lima con el número del diseño: cae y se asienta. */
export const Sello: React.FC<{ n: number; x: number; y: number; size?: number; impacto?: number }> = ({ n, x, y, size = 88, impacto = 0 }) => {
  const f = useCurrentFrame();
  const p = lin(f, impacto - 6, impacto, 0, 1, Easing.in(Easing.quad));
  return (
    <div style={{ position: 'absolute', left: x, top: y - (1 - p) * 220, width: size, height: size, borderRadius: '50%', background: CS.mark, color: CS.ink, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontWeight: 700, fontSize: size * 0.46, visibility: f < impacto - 6 ? 'hidden' : 'visible', boxShadow: '4px 10px 18px rgba(40,34,30,.3)' }}>{nn(n)}</div>
  );
};

// ---------------------------------------------------------------- marca
/** Logo oficial pequeño y fijo abajo a la derecha, dentro de la zona segura (termina en x = 960 y en y < 1580). */
export const LogoFijo: React.FC<{ tramos: [number, number, boolean][] }> = ({ tramos }) => {
  const f = useCurrentFrame();
  const tramo = tramos.find(([a, b]) => f >= a && f < b);
  if (!tramo) return null;
  const claro = tramo[2];
  const H = 34, W = H * (3666 / 720);
  return (
    <div style={{ position: 'absolute', left: 960 - W, top: 1512, width: W }}>
      <Img src={cs(claro ? 'toclex-logo-light.png' : 'toclex-logo.png')} style={{ width: W, height: H, display: 'block' }} />
      <div style={{ fontFamily: HEAD, fontWeight: 700, fontSize: 14, letterSpacing: '0.32em', marginRight: '-0.32em', color: claro ? CS.crema : CS.ink, textAlign: 'right', marginTop: 8 }}>{SLOGAN_MAYUS}</div>
    </div>
  );
};

/** Cierre: logo oficial grande, la línea fija de la campaña, la web y el chat. Alineado a la izquierda (CS). */
export const Cierre: React.FC<{ x?: number; y: number; claro?: boolean; delay?: number; ancho?: number; web?: boolean; llamado?: string; lineaAncho?: number }> = ({ x = 80, y, claro, delay = 0, ancho = 460, web = true, llamado, lineaAncho = 860 }) => {
  const f = useCurrentFrame();
  const p = lin(f, delay, delay + 8, 0, 1, Easing.in(Easing.quad));
  const p2 = entra(f, delay + 6, 10);
  const col = claro ? CS.crema : CS.ink;
  const ls = cabe(CIERRE_CS, '"Barlow Condensed"', '600', 'normal', 26, lineaAncho, 0.24);
  return (
    <div style={{ position: 'absolute', left: x, top: y }}>
      <div style={{ transform: `translateY(${-(1 - p) * 260}px)`, visibility: p > 0 ? 'visible' : 'hidden' }}>
        <Img src={cs(claro ? 'toclex-logo-light.png' : 'toclex-logo.png')} style={{ width: ancho, display: 'block' }} />
      </div>
      <div style={{ opacity: p2, transform: `translateY(${(1 - p2) * 14}px)` }}>
        <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: ls, letterSpacing: '0.24em', color: col, marginTop: 26, whiteSpace: 'nowrap' }}>{CIERRE_CS}</div>
        {web && <div style={{ fontFamily: HEAD, fontWeight: 700, fontSize: 76, color: col, marginTop: 6, lineHeight: 1 }}>toclex.com</div>}
        {llamado && <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600, fontSize: 46, color: claro ? CS.crema : CS.accent, marginTop: 10, whiteSpace: 'nowrap' }}>{llamado}</div>}
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- sonido (sin créditos: archivos ya guardados)
export const Ambiente: React.FC<{ dur: number; volumen?: number }> = ({ dur, volumen = 0.45 }) => (
  <Audio src={cs('sfx/ambiente-estudio.wav')} loop volume={(f) => interpolate(f, [0, 12, dur - 20, dur], [0, volumen, volumen, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })} />
);
/** Golpe seco en cada impacto (los fuertes con golpe.wav, los chicos con golpe-suave.wav). */
export const Golpes: React.FC<{ fuertes?: number[]; suaves?: number[]; volumen?: number }> = ({ fuertes = [], suaves = [], volumen = 0.55 }) => (
  <>
    {fuertes.map((t) => <Sequence key={'g' + t} from={Math.max(0, t - 1)} durationInFrames={45} layout="none"><Audio src={cs('sfx/golpe.wav')} volume={volumen} /></Sequence>)}
    {suaves.map((t) => <Sequence key={'s' + t} from={Math.max(0, t - 1)} durationInFrames={30} layout="none"><Audio src={cs('sfx/golpe-suave.wav')} volume={volumen * 0.7} /></Sequence>)}
  </>
);

/** Corte seco entre escenas (CS corta en el golpe: no hay fundidos ni escenas que suben). */
export const Toma: React.FC<{ from: number; dur: number; children: React.ReactNode }> = ({ from, dur, children }) => (
  <Sequence from={from} durationInFrames={dur}>{children}</Sequence>
);
