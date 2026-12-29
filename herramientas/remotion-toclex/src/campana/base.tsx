/** Piezas comunes de los reels de campaña de CONSTRUCTED SPIRITS (estilo del plan). */
import React, { useEffect, useState } from 'react';
import { SLOGAN_MAYUS } from './marca';
import { AbsoluteFill, Easing, Img, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from 'remotion';

export const CS = { paper: '#B8B1A7', ink: '#1E1E1E', accent: '#3A62F0', mark: '#ACCF4D', panel: '#141414', crema: '#F4F3EE' };
export const HEAD = '"Barlow Condensed", sans-serif';
export const SERIF = '"Source Serif 4", serif';
export const src = (f: string) => staticFile('cs/' + f);
export const nn = (n: number) => String(n).padStart(2, '0');
export const CIERRE = `CONSTRUCTED SPIRITS · TOCLEX · ${SLOGAN_MAYUS}`;

export type Diseno = { n: number; nombre: string; palabra: string; gancho: string; acento: string; frase: [string, string] };
export const DISENOS: Diseno[] = [
  { n: 1, nombre: 'THE SIGNATURE', palabra: 'FIRMAR', gancho: 'NADIE FIRMA', acento: 'por ti.', frase: ['NO ONE CAN SIGN YOUR NAME FOR YOU.', 'EVERY LINE IS PROOF YOU WERE HERE.'] },
  { n: 2, nombre: 'ASCEND', palabra: 'SUBIR', gancho: 'SUBIR ES', acento: 'disciplina.', frase: ['DISCIPLINE IS A QUIET WAY OF LOVING', 'WHO YOU ARE BECOMING.'] },
  { n: 3, nombre: 'THE WATCHER', palabra: 'MIRAR', gancho: 'VES LO QUE', acento: 'otros no ven.', frase: ['THE SURFACE IS ONLY WHERE', 'THE STORY BEGINS.'] },
  { n: 4, nombre: 'THE GUARDIAN', palabra: 'PROTEGER', gancho: 'LA FUERZA QUE', acento: 'no grita.', frase: ["STRENGTH DOESN'T NEED TO", 'RAISE ITS VOICE. IT STAYS.'] },
  { n: 5, nombre: 'ROOTED', palabra: 'DE AQUÍ', gancho: 'SOY DE', acento: 'aquí.', frase: ['WHERE I COME FROM', 'IS WHAT HOLDS ME UP.'] },
  { n: 6, nombre: 'UNFINISHED', palabra: 'EN PROCESO', gancho: 'EN PROCESO,', acento: 'y está bien.', frase: ['I AM NOT DONE. EVERY MARK', 'IS PART OF THE SHAPE.'] },
  { n: 7, nombre: 'BOUNDARY', palabra: 'MIS LÍMITES', gancho: 'MIS LÍMITES', acento: 'los pongo yo.', frase: ['KNOWING WHERE YOU END', 'IS HOW YOU KNOW WHO YOU ARE.'] },
  { n: 8, nombre: 'MENDED', palabra: 'REPARARSE', gancho: 'MÁS FUERTE POR', acento: 'la cicatriz.', frase: ['WHAT BROKE ME IS WHERE', 'THE LIGHT GOT IN.'] },
  { n: 9, nombre: 'KINDRED', palabra: 'JUNTOS', gancho: 'NADIE SE CONSTRUYE', acento: 'solo.', frase: ['WE WERE NEVER MEANT', 'TO CARRY IT ALONE.'] },
  { n: 10, nombre: 'SIGNAL', palabra: 'DECIDIR', gancho: 'CUANDO DECIDO,', acento: 'se nota.', frase: ['IN A WORLD OF NOISE,', 'BE THE ONE CLEAR SIGN.'] },
  { n: 11, nombre: 'LEAP', palabra: 'SALTAR', gancho: 'SALTA SIN', acento: 'esperar permiso.', frase: ['READY IS A FEELING THAT ARRIVES', 'AFTER YOU JUMP.'] },
  { n: 12, nombre: 'HORIZON', palabra: 'IR POR MÁS', gancho: 'VOY', acento: 'por más.', frase: ['THE LONG VIEW IS A PROMISE', 'YOU MAKE TO YOURSELF.'] },
];

/** Barlow Condensed y Source Serif 4 (Google Fonts, guardadas en public/cs/fonts) antes del primer cuadro. */
export const useFuentesCS = () => {
  const [h] = useState(() => delayRender('Fuentes CONSTRUCTED SPIRITS'));
  useEffect(() => {
    const defs: [string, string, FontFaceDescriptors][] = [
      ['Barlow Condensed', 'BarlowCondensed-Bold.ttf', { weight: '700' }],
      ['Barlow Condensed', 'BarlowCondensed-SemiBold.ttf', { weight: '600' }],
      ['Barlow Condensed', 'BarlowCondensed-Medium.ttf', { weight: '500' }],
      ['Source Serif 4', 'SourceSerif4-Italic.ttf', { style: 'italic', weight: '200 900' }],
    ];
    Promise.all(defs.map(([fam, file, d]) => new FontFace(fam, `url(${src('fonts/' + file)})`, d).load().then((f) => { document.fonts.add(f); })))
      .catch((e) => console.error(e))
      .finally(() => continueRender(h));
  }, [h]);
};

const ease = Easing.out(Easing.cubic);
export const entra = (f: number, d = 0, dur = 10) => interpolate(f, [d, d + dur], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease });
/** Golpe: un empujón de escala que se apaga en 8 cuadros (en cada corte marcado). */
export const golpe = (f: number, ts: number[], fuerza = 0.06) =>
  ts.reduce((s, t) => s + (f >= t && f < t + 9 ? interpolate(f, [t, t + 9], [fuerza, 0], { easing: ease }) : 0), 0);

/** Tamaño para que una línea quepa en el ancho (aprox. de la condensada / la serif). */
const ajusta = (txt: string, size: number, width: number, k: number) => Math.min(size, Math.floor(width / Math.max(1, txt.length * k)));

export const Fondo: React.FC<{ img: string; zoom?: [number, number]; dur?: number; origin?: string; filter?: string; pos?: string }> = ({ img, zoom = [1, 1], dur = 60, origin = '50% 50%', filter, pos = 'center' }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], zoom, { extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Img src={src(img)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `scale(${s})`, transformOrigin: origin, filter }} />
    </AbsoluteFill>
  );
};

export const Panel: React.FC = () => <AbsoluteFill style={{ background: CS.panel }} />;

export const Ventana: React.FC<{ img: string; x: number; y: number; w: number; h: number; zoom?: [number, number]; dur?: number; pos?: string; origin?: string; escala?: number; style?: React.CSSProperties }> = ({ img, x, y, w, h, zoom = [1, 1], dur = 60, pos = 'center', origin = '50% 50%', escala = 1, style }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], zoom, { extrapolateRight: 'clamp' });
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, overflow: 'hidden', background: '#111', transform: `scale(${escala})`, boxShadow: '0 18px 50px rgba(0,0,0,.18)', ...style }}>
      <Img src={src(img)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `scale(${s})`, transformOrigin: origin, display: 'block' }} />
    </div>
  );
};

export const Titular: React.FC<{ linea?: string; acento?: string; x?: number; y: number; size?: number; accSize?: number; color?: string; accColor?: string; align?: 'left' | 'center'; delay?: number; dur?: number; width?: number }> = ({ linea, acento, x = 80, y, size = 150, accSize, color = CS.ink, accColor = CS.accent, align = 'left', delay = 0, dur = 9, width = 920 }) => {
  const f = useCurrentFrame();
  const p = entra(f, delay, dur);
  const p2 = entra(f, delay + 4, dur);
  const lineas = (linea ?? '').split('\n');
  const s = Math.min(...lineas.map((l) => ajusta(l, size, width, 0.42)));
  const a = acento ? ajusta(acento, accSize ?? Math.round(size * 0.8), width, 0.43) : 0;
  return (
    <div style={{ position: 'absolute', left: align === 'center' ? (1080 - width) / 2 : x, width, top: y, textAlign: align }}>
      {linea && lineas.map((l, i) => (
        <div key={i} style={{ fontFamily: HEAD, fontWeight: 700, fontSize: s, lineHeight: 0.9, textTransform: 'uppercase', color, opacity: p, transform: `translateY(${(1 - p) * 36}px)`, whiteSpace: 'nowrap', letterSpacing: '-0.003em' }}>{l}</div>
      ))}
      {acento && <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600, fontSize: a, lineHeight: 1.08, color: accColor, opacity: p2, transform: `translateY(${(1 - p2) * 28}px)`, letterSpacing: '-0.01em', whiteSpace: 'nowrap', marginTop: linea ? a * 0.02 : 0 }}>{acento}</div>}
    </div>
  );
};

export const Micro: React.FC<{ texto: string; x?: number; y: number; color?: string; punto?: boolean; size?: number; align?: 'left' | 'center'; delay?: number; spacing?: number }> = ({ texto, x = 80, y, color = CS.ink, punto, size = 26, align = 'left', delay = 0, spacing = 0.3 }) => {
  const f = useCurrentFrame();
  const p = entra(f, delay, 10);
  return (
    <div style={{ position: 'absolute', left: align === 'center' ? 0 : x, width: align === 'center' ? 1080 : undefined, top: y, textAlign: align, fontFamily: HEAD, fontWeight: 600, fontSize: size, letterSpacing: `${spacing}em`, textTransform: 'uppercase', color, opacity: p, transform: `translateX(${(1 - p) * -24}px)`, whiteSpace: 'nowrap', lineHeight: 1.3 }}>
      {punto && <span style={{ display: 'inline-block', width: size * 0.5, height: size * 0.5, borderRadius: '50%', background: CS.mark, marginRight: size * 0.55, position: 'relative', top: -size * 0.08 }} />}
      {texto}
    </div>
  );
};

export const Sello: React.FC<{ n: number; x: number; y: number; size?: number; delay?: number }> = ({ n, x, y, size = 84, delay = 0 }) => {
  const f = useCurrentFrame();
  const p = entra(f, delay, 8);
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: size, height: size, borderRadius: '50%', background: CS.mark, color: CS.ink, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontWeight: 700, fontSize: size * 0.46, transform: `scale(${0.4 + 0.6 * p})`, opacity: p }}>{nn(n)}</div>
  );
};

/** El arte aprobado de la espalda por capas: halo cobalto, figura y título en crema, chispa lima. */
export const ArteCapas: React.FC<{ n: number; x: number; y: number; w: number; h: number; inicio?: number; quieto?: boolean }> = ({ n, x, y, w, h, inicio = 0, quieto }) => {
  const f = useCurrentFrame();
  const c1 = quieto ? 1 : entra(f, inicio, 16);
  const c2 = quieto ? 1 : entra(f, inicio + 14, 30);
  const c3 = quieto ? 1 : entra(f, inicio + 46, 10);
  const capa: React.CSSProperties = { position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'contain' };
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h }}>
      <Img src={src(`${nn(n)}-capa-cobalto.png`)} style={{ ...capa, opacity: c1, transform: `scale(${0.9 + 0.1 * c1})` }} />
      <Img src={src(`${nn(n)}-capa-crema.png`)} style={{ ...capa, clipPath: `inset(${(1 - c2) * 100}% 0 0 0)` }} />
      <Img src={src(`${nn(n)}-capa-lima.png`)} style={{ ...capa, opacity: c3, transform: `scale(${1.15 - 0.15 * c3})` }} />
    </div>
  );
};

/** Cierre: logo oficial, la línea de la campaña y la web. */
export const Cierre: React.FC<{ y: number; claro?: boolean; delay?: number; ancho?: number; x?: number; web?: boolean }> = ({ y, claro, delay = 0, ancho = 400, x = 80, web = true }) => {
  const f = useCurrentFrame();
  const p = entra(f, delay, 10);
  const col = claro ? CS.crema : CS.ink;
  return (
    <div style={{ position: 'absolute', left: x, top: y, opacity: p, transform: `translateY(${(1 - p) * 24}px)` }}>
      <Img src={src(claro ? 'toclex-logo-light.png' : 'toclex-logo.png')} style={{ width: ancho, display: 'block' }} />
      <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 25, letterSpacing: '0.28em', color: col, marginTop: 28, whiteSpace: 'nowrap' }}>{CIERRE}</div>
      {web && <div style={{ fontFamily: HEAD, fontWeight: 700, fontSize: 60, color: col, marginTop: 8, letterSpacing: '0.01em' }}>toclex.com</div>}
    </div>
  );
};

/** Ancho y alto de los clips de IA (salen en 4:5 como la foto de origen). */
export const SW = 1284;
export const SH = 1608;

export type Recorte = { x: number; y: number; w: number };

/**
 * Cuadros de un clip de IA dentro de una ventana: va del cuadro `de` al `a` en `mover` cuadros del reel
 * (cámara lenta si hay menos cuadros que tiempo) y luego se queda quieto en `a`. `recorte` es el pedazo del clip (en px del clip) que llena la ventana.
 */
export const Cuadros: React.FC<{ dir: string; de: number; a: number; mover: number; x: number; y: number; w: number; h: number; recorte?: Recorte; zoom?: [number, number]; dur?: number; origin?: string; filter?: string; sombra?: boolean }> = ({ dir, de, a, mover, x, y, w, h, recorte = { x: 0, y: 0, w: SW }, zoom = [1, 1], dur = 60, origin = '50% 50%', filter, sombra = true }) => {
  const f = useCurrentFrame();
  const pos = interpolate(f, [0, mover], [de, a], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  // Cuadro más cercano, sin mezclar: mezclar dos cuadros deja una sombra doble cuando hay movimiento.
  const i0 = Math.round(pos);
  const s = w / recorte.w;
  const z = interpolate(f, [0, dur], zoom, { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const img: React.CSSProperties = { position: 'absolute', left: -recorte.x * s, top: -recorte.y * s, width: SW * s, height: SH * s, display: 'block' };
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, overflow: 'hidden', background: '#111', boxShadow: sombra ? '0 18px 50px rgba(0,0,0,.18)' : undefined }}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${z})`, transformOrigin: origin }}>
        <Img src={src(`ia/${dir}/${String(i0).padStart(3, '0')}.jpg`)} style={{ ...img, filter }} />
      </div>
    </div>
  );
};

