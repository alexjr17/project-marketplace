/**
 * Lenguaje propio de NO GRAVITY (COLLECTION 02): la ingravidez de lo cotidiano caribeño.
 * Nada corta en seco: las escenas suben desde abajo y se van flotando hacia arriba; la cámara deriva;
 * los objetos del arte entran desde abajo y se quedan suspendidos; las letras de los titulares se despegan del renglón;
 * el anillo violeta es una órbita fina con su satélite. Sin golpes de zoom ni destellos.
 * Estilo del plan: Unbounded 700 mayúsculas + Instrument Serif itálica, papel #D8C3A5, tinta #231C18,
 * acento #A63A12, órbita #6B4EF0, panel noche #17132B, todo centrado. Material real solamente; cero IA.
 */
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Audio, Easing, Img, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from 'remotion';
import { SLOGAN_MAYUS } from '../marca';

export const NG = { paper: '#D8C3A5', ink: '#231C18', accent: '#A63A12', mark: '#6B4EF0', panel: '#17132B', crema: '#F4EEDF' };
export const HEAD = 'Unbounded';
export const SERIF = '"Instrument Serif"';
export const src = (f: string) => staticFile('ng/' + f);
export const nn = (n: number) => String(n).padStart(2, '0');
export const CIERRE_NG = `NO GRAVITY · TOCLEX · ${SLOGAN_MAYUS}`;

export type Caja = [number, number, number, number];
export const COMPLETA: Caja = [0, 0, 100, 100];

export type DisenoNG = {
  n: number; slug: string; nombre: string; palabra: string; gancho: string; acento: string; ingles: string;
  colores: string[]; caja: Caja; aspecto: number;
};

const COLOR_NOMBRE: Record<string, string> = {
  blanco: 'Blanco', 'azul-marino': 'Azul marino', vinotinto: 'Vinotinto', 'verde-militar': 'Verde militar',
  beige: 'Beige', 'gris-oxford': 'Gris Oxford', 'verde-botella': 'Verde botella',
};
export const nombreColor = (c: string) => COLOR_NOMBRE[c] ?? c;

// Frases, palabras y colores: tabla de la sección 1 del plan (no-gravity-campana.json / PLAN-CAMPANA.md).
// Frase en inglés: la que trae el arte aprobado de la espalda. Cajas de detalle: MANIFIESTO-PIEZAS.md.
export const DISENOS_NG: DisenoNG[] = [
  { n: 1, slug: 'let-it-float', nombre: 'LET IT FLOAT', palabra: 'LO QUE PESA', gancho: 'SUELTA LO QUE', acento: 'te pesa.', ingles: 'WHAT WEIGHS DOWN THERE FLOATS UP HERE', colores: ['blanco', 'azul-marino', 'vinotinto'], caja: [14, 45, 85, 82], aspecto: 3424 / 4724 },
  { n: 2, slug: 'space-siesta', nombre: 'SPACE SIESTA', palabra: 'LA SIESTA', gancho: 'HOY NO', acento: 'me molesten.', ingles: 'DO NOT DISTURB', colores: ['blanco', 'azul-marino', 'verde-militar'], caja: [15, 0, 85, 62], aspecto: 3543 / 2571 },
  { n: 3, slug: 'from-here', nombre: 'FROM HERE', palabra: 'EL PATIO', gancho: 'DE AQUÍ', acento: 'para el mundo.', ingles: 'TO EVERYWHERE', colores: ['blanco', 'beige', 'azul-marino'], caja: [5, 62, 95, 97], aspecto: 3468 / 4724 },
  { n: 4, slug: 'floating-town', nombre: 'FLOATING TOWN', palabra: 'EL PUEBLO', gancho: 'ARMA TU', acento: 'propio mundo.', ingles: 'BUILD YOUR OWN WORLD', colores: ['blanco', 'azul-marino', 'vinotinto'], caja: [15, 8, 85, 58], aspecto: 3543 / 3895 },
  { n: 5, slug: 'the-visitor', nombre: 'THE VISITOR', palabra: 'EL BUS', gancho: 'SER DISTINTO', acento: 'está bien.', ingles: 'NOT FROM AROUND HERE', colores: ['azul-marino', 'vinotinto', 'verde-botella'], caja: [0, 30, 82, 85], aspecto: 3543 / 3824 },
  { n: 6, slug: 'long-distance', nombre: 'LONG DISTANCE', palabra: 'LA FAMILIA', gancho: 'LEJOS, PERO', acento: 'conectados.', ingles: 'STILL CONNECTED', colores: ['blanco', 'gris-oxford', 'azul-marino'], caja: [5, 25, 60, 72], aspecto: 3543 / 4455 },
  { n: 7, slug: 'golazo', nombre: 'GOLAZO', palabra: 'EL FÚTBOL', gancho: 'UN GOLAZO', acento: 'de otro planeta.', ingles: 'FROM ANOTHER PLANET', colores: ['blanco', 'azul-marino', 'vinotinto'], caja: [0, 27, 86.2, 86], aspecto: 3543 / 3572 },
  { n: 8, slug: 'star-fisher', nombre: 'STAR FISHER', palabra: 'LA PESCA', gancho: 'PESCA TU', acento: 'propia estrella.', ingles: 'CATCH YOUR OWN STAR', colores: ['blanco', 'azul-marino', 'vinotinto'], caja: [35, 0, 97, 52], aspecto: 3543 / 4073 },
  { n: 9, slug: 'ride-the-ring', nombre: 'RIDE THE RING', palabra: 'LAS CAÍDAS', gancho: 'TE CAES,', acento: 'te paras, sigues.', ingles: 'FALL. GET UP. RIDE.', colores: ['blanco', 'azul-marino', 'vinotinto'], caja: [15, 22, 62, 68], aspecto: 3543 / 3400 },
  { n: 10, slug: 'tinto', nombre: 'TINTO', palabra: 'EL TINTO', gancho: 'PRIMERO EL TINTO,', acento: 'después todo.', ingles: 'FUEL FOR DREAMS', colores: ['blanco', 'beige', 'azul-marino'], caja: [5, 0, 95, 52], aspecto: 2709 / 4724 },
  { n: 11, slug: 'made-it-work', nombre: 'MADE IT WORK', palabra: 'EL REBUSQUE', gancho: 'CON CINTA Y GANAS,', acento: 'funciona.', ingles: 'DUCT TAPE ENGINEERING', colores: ['blanco', 'azul-marino', 'verde-militar'], caja: [70, 40, 100, 82], aspecto: 3543 / 3267 },
  { n: 12, slug: 'windows-down', nombre: 'WINDOWS DOWN', palabra: 'EL PASEO', gancho: 'VENTANA ABAJO', acento: 'y a disfrutar.', ingles: 'ENJOY THE RIDE', colores: ['blanco', 'azul-marino', 'vinotinto'], caja: [22, 0, 62, 60], aspecto: 3543 / 2295 },
];

/** Unbounded e Instrument Serif (Google Fonts, OFL; en public/ng/fonts) antes del primer cuadro. */
export const useFuentesNG = () => {
  const [h] = useState(() => delayRender('Fuentes NO GRAVITY'));
  const [, setListas] = useState(false); // vuelve a pintar con la fuente cargada (las medidas de texto dependen de ella)
  useEffect(() => {
    const defs: [string, string, FontFaceDescriptors][] = [
      ['Unbounded', 'Unbounded.ttf', { weight: '200 900' }],
      ['Instrument Serif', 'InstrumentSerif-Italic.ttf', { style: 'italic', weight: '400' }],
    ];
    Promise.all(defs.map(([fam, file, d]) => new FontFace(fam, `url(${src('fonts/' + file)})`, d).load().then((f) => { document.fonts.add(f); })))
      .catch((e) => console.error(e))
      .finally(() => { setListas(true); setTimeout(() => continueRender(h), 0); });
  }, [h]);
};

// ---------------------------------------------------------------- medidas y movimiento
let ctx: CanvasRenderingContext2D | null = null;
export const mide = (txt: string, font: string, espaciadoPx = 0) => {
  if (!ctx) ctx = document.createElement('canvas').getContext('2d');
  if (!ctx) return txt.length * 50;
  ctx.font = font;
  return ctx.measureText(txt).width + espaciadoPx * txt.length;
};
/** Tamaño máximo (hasta `max`) para que el texto quepa en `ancho` (medido con la fuente real). */
export const ajusta = (txt: string, familia: string, peso: string, estilo: string, max: number, ancho: number, espEm = 0) => {
  const w = mide(txt, `${estilo} ${peso} 100px ${familia}`, espEm * 100) / 100;
  return Math.min(max, Math.floor(ancho / Math.max(0.01, w)));
};

const suave = Easing.out(Easing.cubic);
export const entra = (f: number, d = 0, dur = 16) => interpolate(f, [d, d + dur], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: suave });
/** Flotar: sube y baja `amp` px en ciclos de `per` cuadros (3 s por defecto). */
export const flota = (f: number, amp = 8, per = 90, fase = 0) => Math.sin((f / per) * Math.PI * 2 + fase) * amp;

// ---------------------------------------------------------------- escenas que suben (sin cortes)
/** Cuadros en que una escena y la siguiente conviven: la nueva sube desde abajo mientras la anterior se eleva y se apaga. */
export const SUBE = 16;

/**
 * Escena de NO GRAVITY. Sin fundidos: la escena nueva sube entera desde abajo (fondo y todo, opaca) con una órbita
 * violeta en su borde, mientras la anterior se eleva despacio detrás; luego el contenido termina de acomodarse flotando.
 * Nunca hay dos fotos semitransparentes encima.
 */
export const Escena: React.FC<{ from: number; dur: number; fondo?: React.ReactNode; primera?: boolean; ultima?: boolean; deriva?: number; children?: React.ReactNode }> = ({ from, dur, fondo, primera, ultima, deriva = 30, children }) => (
  <Sequence from={from} durationInFrames={dur + (ultima ? 0 : SUBE)}>
    <EscenaDentro dur={dur} fondo={fondo} primera={primera} deriva={deriva}>{children}</EscenaDentro>
  </Sequence>
);
const EscenaDentro: React.FC<{ dur: number; fondo?: React.ReactNode; primera?: boolean; deriva: number; children?: React.ReactNode }> = ({ dur, fondo, primera, deriva, children }) => {
  const f = useCurrentFrame();
  const pIn = primera ? 1 : interpolate(f, [0, SUBE], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) });
  const pOut = interpolate(f, [dur, dur + SUBE], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) });
  const yEscena = (1 - pIn) * 1920 - pOut * 640;
  const dy = interpolate(f, [0, dur + SUBE], [deriva / 2, -deriva / 2]) + (1 - entra(f, primera ? 0 : SUBE - 6, 18)) * (primera ? 0 : 120);
  const borde = primera ? 0 : interpolate(f, [0, SUBE, SUBE + 10], [1, 1, 0], { extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ transform: `translateY(${yEscena}px)`, overflow: 'hidden' }}>
      {fondo}
      <AbsoluteFill style={{ transform: `translateY(${dy}px)` }}>{children}</AbsoluteFill>
      {borde > 0 && (
        <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }} width={1080} height={10}>
          <ellipse cx={540} cy={10} rx={760} ry={70} fill="none" stroke={NG.mark} strokeWidth={4} opacity={borde} />
          <circle cx={540 + 760 * Math.cos(f * 0.12 + 3.6)} cy={10 + 70 * Math.sin(f * 0.12 + 3.6)} r={11} fill={NG.mark} opacity={borde} />
        </svg>
      )}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- fondos
/** Fondo del set con la cámara a la deriva (sube despacio y se acerca apenas). */
export const Set: React.FC<{ img: string; dur?: number; zoom?: [number, number]; origin?: string; sube?: number; children?: React.ReactNode }> = ({ img, dur = 90, zoom = [1.04, 1.08], origin = '50% 60%', sube = 24, children }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], zoom, { extrapolateRight: 'clamp' });
  const y = interpolate(f, [0, dur], [sube / 2, -sube / 2]);
  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: NG.paper }}>
      <AbsoluteFill style={{ transform: `translateY(${y}px) scale(${s})`, transformOrigin: origin }}>
        <Img src={src(img)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** Panel noche con polvo de estrellas que sube muy lento (puntos crema muy tenues). */
export const Noche: React.FC = () => {
  const f = useCurrentFrame();
  const pts = Array.from({ length: 46 }, (_, i) => {
    const r = (k: number) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
    const y = ((r(2) * 2100 - f * (0.6 + r(3) * 0.9)) % 2100 + 2100) % 2100 - 90;
    return { x: r(1) * 1080, y, s: 2 + r(4) * 3, o: 0.12 + r(5) * 0.28 };
  });
  return (
    <AbsoluteFill style={{ background: NG.panel }}>
      {pts.map((p, i) => <div key={i} style={{ position: 'absolute', left: p.x, top: p.y, width: p.s, height: p.s, borderRadius: '50%', background: NG.crema, opacity: p.o }} />)}
    </AbsoluteFill>
  );
};

/**
 * Foto 9:16 de la sesión a todo el ancho, bajada `bajar` px para dejar arriba aire de papel donde va el texto;
 * la foto se funde con el papel por arriba y deriva hacia arriba muy despacio.
 */
export const FotoFlotante: React.FC<{ img: string; bajar?: number; zoom?: [number, number]; dur?: number; origin?: string; sube?: number }> = ({ img, bajar = 300, zoom = [1.06, 1], dur = 60, origin = '50% 30%', sube = 40 }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], zoom, { extrapolateRight: 'clamp' });
  const y = interpolate(f, [0, dur], [sube / 2, -sube / 2]);
  const mask = 'linear-gradient(to bottom, transparent 0px, black 240px)';
  return (
    <AbsoluteFill style={{ background: `linear-gradient(to bottom, ${NG.paper} 0px, #c8b192 ${bajar + 200}px)`, overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: 0, top: bajar + y, width: 1080, height: 1920, WebkitMaskImage: mask, maskImage: mask }}>
        <Img src={src(img)} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${s})`, transformOrigin: origin, display: 'block' }} />
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- cosas suspendidas
/**
 * Algo que entra desde abajo, frena sin rebote y se queda suspendido: flota y se mece apenas.
 * `pendulo` lo mece desde arriba (como una hamaca) en vez de girarlo en su centro.
 */
export const Suspendido: React.FC<{ x: number; y: number; w: number; h: number; delay?: number; desde?: number; rot?: number; fase?: number; amp?: number; mece?: number; pendulo?: boolean; sombra?: boolean; children: React.ReactNode; style?: React.CSSProperties }> = ({ x, y, w, h, delay = 0, desde = 520, rot = 0, fase = 0, amp = 9, mece = 0.8, pendulo, sombra, children, style }) => {
  const f = useCurrentFrame();
  const p = entra(f, delay, 30);
  const viaje = desde > 0 ? Math.max(desde, 1960 - y) : 0; // sale de abajo del cuadro: nunca aparece transparente
  const dy = (1 - p) * viaje + flota(f, amp, 96, fase);
  const r = rot + Math.sin((f / 130) * Math.PI * 2 + fase) * mece + (1 - p) * (rot >= 0 ? 4 : -4);
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, transform: `translateY(${dy}px) rotate(${r}deg)`, transformOrigin: pendulo ? '50% -20%' : '50% 50%', filter: sombra ? 'drop-shadow(0 30px 40px rgba(35,28,24,.25))' : undefined, ...style }}>
      {children}
    </div>
  );
};

/** Foto, lámina o camiseta suspendida (la imagen se ve entera, sin deformar). */
export const Foto: React.FC<{ img: string; pos?: string }> = ({ img, pos = 'center' }) => (
  <Img src={src(img)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, display: 'block' }} />
);

/**
 * Arte aprobado de la espalda (PNG exacto, sin deformar), encuadrado por cajas en % del PNG.
 * Con varias cajas la cámara pasa de una a otra (paneo o alejamiento lento). `exacto`: la ventana toma la forma
 * de la primera caja, así solo se ve ese objeto del arte, con los bordes fundidos en la noche.
 */
export const Arte: React.FC<{ d: DisenoNG; cajas: Caja[]; tiempos?: number[]; w: number; h: number; aire?: number; borde?: number; exacto?: boolean }> = ({ d, cajas, tiempos = [0], w: w0, h: h0, aire: aire0, borde = 50, exacto }) => {
  const f = useCurrentFrame();
  const A = 1 / d.aspecto;
  let x = 0, y = 0, w = w0, h = h0;
  const aire = aire0 ?? (exacto ? 0 : 0.05);
  if (exacto) {
    const c = cajas[0];
    const asp = (c[2] - c[0]) / ((c[3] - c[1]) * A);
    if (asp > w0 / h0) { h = Math.round(w0 / asp); y = (h0 - h) / 2; } else { w = Math.round(h0 * asp); x = (w0 - w) / 2; }
  }
  const cuadro = (c: Caja) => {
    const bw = (c[2] - c[0]) / 100, bh = ((c[3] - c[1]) / 100) * A;
    const s = Math.min((w * (1 - 2 * aire)) / bw, (h * (1 - 2 * aire)) / bh);
    return { cx: (c[0] + c[2]) / 200, cy: ((c[1] + c[3]) / 200) * A, s };
  };
  const ks = cajas.map(cuadro);
  let k = ks[0];
  if (ks.length > 1) {
    let i = 0;
    while (i < tiempos.length - 2 && f > tiempos[i + 1]) i++;
    const p = interpolate(f, [tiempos[i], tiempos[i + 1]], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin) });
    const a = ks[i], b = ks[i + 1];
    k = { s: Math.exp(Math.log(a.s) + (Math.log(b.s) - Math.log(a.s)) * p), cx: a.cx + (b.cx - a.cx) * p, cy: a.cy + (b.cy - a.cy) * p };
  }
  const m = borde > 0 ? `linear-gradient(to bottom, transparent 0, black ${borde}px, black calc(100% - ${borde}px), transparent 100%), linear-gradient(to right, transparent 0, black ${borde}px, black calc(100% - ${borde}px), transparent 100%)` : undefined;
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, overflow: 'hidden', WebkitMaskImage: m, maskImage: m, WebkitMaskComposite: 'source-in', maskComposite: 'intersect' }}>
      <Img src={src(`arte/${nn(d.n)}-espalda.png`)} style={{ position: 'absolute', left: w / 2 - k.cx * k.s, top: h / 2 - k.cy * k.s, width: k.s, height: k.s * A, maxWidth: 'none', display: 'block' }} />
    </div>
  );
};
/** Una caja un poco más cerrada (para acercamientos lentos). */
export const cierra = (c: Caja, k: number): Caja => {
  const cx = (c[0] + c[2]) / 2, cy = (c[1] + c[3]) / 2, hw = ((c[2] - c[0]) / 2) * k, hh = ((c[3] - c[1]) / 2) * k;
  return [cx - hw, cy - hh, cx + hw, cy + hh];
};

// ---------------------------------------------------------------- la órbita violeta (firma de la colección)
/**
 * Órbita fina: una elipse violeta que se dibuja sola y un satélite que la recorre.
 * `mitad`: 'atras' dibuja solo la mitad de arriba (queda detrás de lo que rodea) y 'adelante' la de abajo.
 */
export const Orbita: React.FC<{ cx: number; cy: number; rx: number; ry: number; tilt?: number; delay?: number; vel?: number; fase?: number; grosor?: number; color?: string; satelite?: boolean; mitad?: 'todo' | 'atras' | 'adelante'; opacidad?: number }> = ({ cx, cy, rx, ry, tilt = -8, delay = 0, vel = 0.025, fase = 0, grosor = 3, color = NG.mark, satelite = true, mitad = 'todo', opacidad = 0.9 }) => {
  const f = useCurrentFrame();
  const dib = entra(f, delay, 30);
  const L = Math.PI * (3 * (rx + ry) - Math.sqrt((3 * rx + ry) * (rx + 3 * ry)));
  const a = fase + (f - delay) * vel;
  const sx = rx * Math.cos(a), sy = ry * Math.sin(a);
  const delante = Math.sin(a) > 0;
  const verSat = satelite && dib > 0.6 && (mitad === 'todo' || (mitad === 'adelante') === delante);
  const path = mitad === 'atras' ? `M ${-rx} 0 A ${rx} ${ry} 0 0 1 ${rx} 0` : mitad === 'adelante' ? `M ${rx} 0 A ${rx} ${ry} 0 0 1 ${-rx} 0` : undefined;
  const largo = mitad === 'todo' ? L : L / 2;
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', pointerEvents: 'none' }} width={1} height={1}>
      <g transform={`translate(${cx} ${cy}) rotate(${tilt})`} opacity={opacidad}>
        {path ? (
          <path d={path} fill="none" stroke={color} strokeWidth={grosor} strokeDasharray={largo} strokeDashoffset={largo * (1 - dib)} strokeLinecap="round" />
        ) : (
          <ellipse cx={0} cy={0} rx={rx} ry={ry} fill="none" stroke={color} strokeWidth={grosor} strokeDasharray={L} strokeDashoffset={L * (1 - dib)} transform="rotate(180)" />
        )}
        {verSat && <circle cx={sx} cy={sy} r={grosor * 3.2} fill={color} />}
      </g>
    </svg>
  );
};

/** Número del diseño dentro de su pequeña órbita (no es un sello: flota con su satélite). */
export const NumeroOrbita: React.FC<{ n: number; x: number; y: number; color?: string; delay?: number; size?: number }> = ({ n, x, y, color = NG.ink, delay = 0, size = 54 }) => {
  const f = useCurrentFrame();
  const p = entra(f, delay, 16);
  return (
    <div style={{ position: 'absolute', left: x, top: y + flota(f, 6, 90, 1) + (1 - p) * 40, opacity: p }}>
      <Orbita cx={0} cy={0} rx={size * 1.55} ry={size * 0.5} tilt={-12} delay={delay} vel={0.05} grosor={3} />
      <div style={{ position: 'absolute', left: -size * 1.2, width: size * 2.4, top: -size * 0.62, textAlign: 'center', fontFamily: HEAD, fontWeight: 700, fontSize: size, lineHeight: 1.2, color }}>{nn(n)}</div>
    </div>
  );
};

// ---------------------------------------------------------------- textos que se despegan del renglón
/**
 * Titular ingrávido: cada letra sube por su cuenta, se acomoda y queda flotando un poco fuera del renglón.
 * La línea va en Unbounded 700 mayúsculas; el acento en Instrument Serif itálica sube entero y deriva más lento.
 * El tamaño se mide con la fuente real para que nada se corte.
 */
export const Ingravido: React.FC<{ linea?: string; acento?: string; y: number; size?: number; accSize?: number; color?: string; accColor?: string; delay?: number; ancho?: number; suelto?: number; quieto?: boolean; sale?: number }> = ({ linea, acento, y, size = 130, accSize, color = NG.ink, accColor = NG.accent, delay = 0, ancho = 820, suelto = 1, quieto, sale }) => {
  const f0 = useCurrentFrame();
  const f = quieto ? 400 : f0;
  const fuera = sale === undefined || quieto ? 0 : interpolate(f, [sale, sale + 8], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.cubic) });
  if (fuera >= 1) return null;
  const lineas = linea ? linea.split('\n') : [];
  const s = lineas.length ? Math.min(...lineas.map((l) => ajusta(l, HEAD, '700', 'normal', size, ancho))) : 0;
  const a = acento ? ajusta(acento, SERIF, '400', 'italic', accSize ?? Math.round(size * 1.05), ancho) : 0;
  let idx = 0;
  const pA = entra(f, delay + 6 + (linea ? linea.length * 1.2 : 0) * 0.5, 22);
  return (
    <div style={{ position: 'absolute', left: (1080 - ancho) / 2, width: ancho, top: y, textAlign: 'center', opacity: 1 - fuera, transform: `translateY(${-fuera * 90}px)` }}>
      {lineas.map((l, li) => (
        <div key={li} style={{ fontFamily: HEAD, fontWeight: 700, fontSize: s, lineHeight: 1.12, color, whiteSpace: 'pre' }}>
          {Array.from(l).map((ch) => {
            const i = idx++;
            const p = entra(f, delay + i * 1.2, 20);
            const fy = quieto ? Math.sin(i * 1.7) * 3 * suelto : flota(f, 4 * suelto, 84 + (i % 3) * 9, i * 0.9);
            const rr = quieto ? Math.sin(i * 2.3) * 1.5 * suelto : Math.sin((f / 120) * Math.PI * 2 + i * 1.3) * 1.6 * suelto;
            return <span key={i} style={{ display: 'inline-block', opacity: Math.min(1, p * 3), transform: `translateY(${(1 - p) * 70 + fy}px) rotate(${rr + (1 - p) * 8}deg)` }}>{ch}</span>;
          })}
        </div>
      ))}
      {acento && (
        <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: a, lineHeight: 1.08, color: accColor, whiteSpace: 'nowrap', marginTop: lineas.length ? s * 0.02 : 0, opacity: Math.min(1, pA * 2.5), transform: `translateY(${(1 - pA) * 50 + (quieto ? 0 : flota(f, 7, 110, 2))}px)` }}>{acento}</div>
      )}
    </div>
  );
};

/** Microtexto espaciado que sube y flota (con la órbita pequeña delante si se pide). */
export const Micro: React.FC<{ texto: string; y: number; color?: string; orbita?: boolean; size?: number; delay?: number; espaciado?: number; ancho?: number; peso?: number; quieto?: boolean }> = ({ texto, y, color = NG.ink, orbita, size = 26, delay = 0, espaciado = 0.22, ancho = 820, peso = 600, quieto }) => {
  const f0 = useCurrentFrame();
  const f = quieto ? 400 : f0;
  const p = entra(f, delay, 18);
  const extra = orbita ? size * 2.2 : 0;
  const s = ajusta(texto.toUpperCase(), HEAD, String(peso), 'normal', size, ancho - extra, espaciado);
  return (
    <div style={{ position: 'absolute', left: (1080 - ancho) / 2, width: ancho, top: y, display: 'flex', justifyContent: 'center', alignItems: 'center', fontFamily: HEAD, fontWeight: peso, fontSize: s, letterSpacing: `${espaciado}em`, textTransform: 'uppercase', color, opacity: p, transform: `translateY(${(1 - p) * 30 + (quieto ? 0 : flota(f, 5, 100, 0.5))}px)`, whiteSpace: 'nowrap', lineHeight: 1.3 }}>
      {orbita && (
        <span style={{ position: 'relative', display: 'inline-block', width: s * 1.6, height: s, marginRight: s * 0.6 }}>
          <svg width={s * 1.6} height={s} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>
            <ellipse cx={s * 0.8} cy={s * 0.55} rx={s * 0.75} ry={s * 0.28} fill="none" stroke={NG.mark} strokeWidth={Math.max(2, s * 0.09)} transform={`rotate(-14 ${s * 0.8} ${s * 0.55})`} />
            <circle cx={s * 0.8} cy={s * 0.55} r={s * 0.18} fill={NG.mark} />
          </svg>
        </span>
      )}
      <span style={{ marginRight: `-${espaciado}em` }}>{texto}</span>
    </div>
  );
};

/** Logo oficial pequeño y fijo arriba a la izquierda (debajo de la barra de la app, lejos de los botones). */
export const LogoFijo: React.FC<{ tramos: [number, number, boolean][]; abajo?: boolean }> = ({ tramos, abajo }) => {
  const f = useCurrentFrame();
  // abajo: en su propia línea, abajo a la izquierda dentro de la zona segura (lejos de los títulos y de los botones)
  const pos: React.CSSProperties = abajo ? { left: 80, top: 1520, height: 38 } : { left: 80, top: 256, height: 40 };
  return (
    <>
      {tramos.map(([a, b, claro], i) => {
        if (f < a - 8 || f >= b + 8) return null;
        const o = Math.min(a === 0 ? 1 : interpolate(f, [a - 8, a + 8], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }), interpolate(f, [b - 8, b + 8], [1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }));
        return <Img key={i} src={src(claro ? 'toclex-logo-light.png' : 'toclex-logo.png')} style={{ position: 'absolute', ...pos, display: 'block', opacity: o }} />;
      })}
    </>
  );
};

/** Cierre: el logo oficial suspendido dentro de su órbita, la línea NO GRAVITY · TOCLEX · eslogan y el llamado. */
export const Cierre: React.FC<{ y: number; claro?: boolean; delay?: number; ancho?: number; llamado?: string; web?: boolean; quieto?: boolean }> = ({ y, claro, delay = 0, ancho = 500, llamado, web = true, quieto }) => {
  const f0 = useCurrentFrame();
  const f = quieto ? 400 : f0;
  const p = entra(f, delay, 26);
  const p2 = entra(f, delay + 8, 22);
  const col = claro ? NG.crema : NG.ink;
  const lineaSize = ajusta(CIERRE_NG, HEAD, '600', 'normal', 24, 820, 0.2);
  const altoLogo = ancho * (720 / 3666);
  return (
    <div style={{ position: 'absolute', left: 0, width: 1080, top: y }}>
      <div style={{ position: 'absolute', left: 0, top: 0, width: 1080, height: altoLogo + 40 }}>
        <Orbita cx={540} cy={(altoLogo + 40) / 2} rx={ancho * 0.66} ry={altoLogo * 0.95} tilt={-7} delay={delay + 4} vel={0.035} fase={1} mitad="atras" grosor={3} />
        <div style={{ position: 'absolute', left: (1080 - ancho) / 2, top: 20 + (1 - p) * 120 + (quieto ? 0 : flota(f, 6, 100)), opacity: p }}>
          <Img src={src(claro ? 'toclex-logo-light.png' : 'toclex-logo.png')} style={{ width: ancho, display: 'block' }} />
        </div>
        <Orbita cx={540} cy={(altoLogo + 40) / 2} rx={ancho * 0.66} ry={altoLogo * 0.95} tilt={-7} delay={delay + 4} vel={0.035} fase={1} mitad="adelante" grosor={3} />
      </div>
      <div style={{ position: 'absolute', left: 0, width: 1080, top: altoLogo + 90, textAlign: 'center', opacity: p2, transform: `translateY(${(1 - p2) * 40}px)` }}>
        <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: lineaSize, letterSpacing: '0.2em', marginRight: '-0.2em', color: col, whiteSpace: 'nowrap' }}>{CIERRE_NG}</div>
        {web && <div style={{ fontFamily: HEAD, fontWeight: 700, fontSize: 64, color: col, marginTop: 30, letterSpacing: '-0.01em' }}>toclex.com</div>}
        {llamado && <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 54, color: claro ? NG.crema : NG.accent, marginTop: web ? 4 : 30, whiteSpace: 'nowrap' }}>{llamado}</div>}
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- sonido (sin créditos: ambiente ya guardado y un soplo suave al subir cada escena)
export const Ambiente: React.FC<{ dur: number; volumen?: number }> = ({ dur, volumen = 0.5 }) => (
  <Audio src={src('sfx/ambiente-estudio.wav')} loop volume={(f) => interpolate(f, [0, 12, dur - 20, dur], [0, volumen, volumen, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })} />
);
export const Soplos: React.FC<{ en: number[]; volumen?: number }> = ({ en, volumen = 0.16 }) => (
  <>
    {en.map((t) => (
      <Sequence key={t} from={Math.max(0, t - 4)} durationInFrames={40} layout="none">
        <Audio src={src('sfx/whoosh.wav')} volume={volumen} />
      </Sequence>
    ))}
  </>
);

// ---------------------------------------------------------------- la cámara se acerca a la prenda
/**
 * Puntos de la prenda en los acercamientos de la sesión (fracción del ancho y alto de la foto)
 * y cuánto acercarse: [fx, fy, escala]. Medidos sobre NN-modelo-{espalda,frente}.jpg (1790x2238). Pose A: los dos de pie (las dos prendas);
 * pose B: él de pie y ella sentada (se va a él); pose C: ella saltando (espalda: él; frente: ella).
 */
const E_A: [number, number, number] = [0.51, 0.36, 1.9], E_B: [number, number, number] = [0.4, 0.36, 3.0], E_C: [number, number, number] = [0.29, 0.4, 2.8];
export const ENFOQUE_E: Record<number, [number, number, number]> = { 1: E_A, 6: E_A, 8: E_A, 12: E_A, 2: E_B, 4: E_B, 9: E_B, 10: E_B, 3: E_C, 5: E_C, 7: E_C, 11: E_C };
const F_A: [number, number, number] = [0.54, 0.35, 2.0], F_B: [number, number, number] = [0.4, 0.33, 3.0], F_C: [number, number, number] = [0.42, 0.33, 2.8];
export const ENFOQUE_F: Record<number, [number, number, number]> = { 1: F_A, 4: F_A, 7: F_A, 10: F_A, 2: F_B, 5: F_B, 8: F_B, 11: F_B, 3: F_C, 6: F_C, 9: F_C, 12: F_C };
/** Camisetas de color (1000x1250): la prenda al centro de su tarjeta. */
export const ENFOQUE_COLOR: [number, number, number] = [0.46, 0.46, 1.45];
/** Fotos originales de la sesión en alta (1790x2238). */
export const HD = { iw: 1790, ih: 2238 };

/**
 * Foto que llena su caja (W x H) y en la que la cámara se acerca a un punto de la prenda y lo lleva al centro,
 * sin dejar ver nunca el borde de la foto. `zoom` va de [inicio, fin] en `dur` cuadros desde `delay`.
 */
export const Enfoque: React.FC<{ img: string; iw?: number; ih?: number; W: number; H: number; fx: number; fy: number; zoom: [number, number]; dur?: number; delay?: number; cy?: number }> = ({ img, iw = 1080, ih = 1350, W, H, fx, fy, zoom, dur = 60, delay = 0, cy = 0.5 }) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [delay, delay + dur], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin) });
  const s = zoom[0] + (zoom[1] - zoom[0]) * p;
  const pc = zoom[1] > 1 ? (s - 1) / (zoom[1] - 1) : 0; // cuánto se centra el punto (va con el acercamiento)
  const k = Math.max(W / iw, H / ih);
  const w = iw * k * s, h = ih * k * s;
  const C = { x: W / 2, y: H * cy };
  // posición sin centrar: escala alrededor del centro de la caja
  let left = C.x + ((W - iw * k) / 2 - C.x) * s, top = C.y + ((H - ih * k) / 2 - C.y) * s;
  const Fx = left + fx * w, Fy = top + fy * h;
  left += (C.x - Fx) * pc; top += (C.y - Fy) * pc;
  left = Math.min(0, Math.max(W - w, left)); top = Math.min(0, Math.max(H - h, top));
  return (
    <div style={{ position: 'absolute', inset: 0, overflow: 'hidden' }}>
      <Img src={src(img)} style={{ position: 'absolute', left, top, width: w, height: h, maxWidth: 'none', display: 'block' }} />
    </div>
  );
};

/** Acercamiento de espalda a todo el ancho, con aire de papel arriba para el texto (se funde por arriba). */
export const EspaldaCerca: React.FC<{ n: number; bajar?: number; zoom?: [number, number]; dur?: number; delay?: number }> = ({ n, bajar = 300, zoom, dur = 70, delay = 4 }) => {
  const [fx, fy, s] = ENFOQUE_E[n];
  const mask = 'linear-gradient(to bottom, transparent 0px, black 300px)';
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: `linear-gradient(to bottom, ${NG.paper} 0px, #c8b192 ${bajar + 200}px)`, overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: 0, top: bajar - f * 0.3, width: 1080, height: 1920 - bajar + 160, WebkitMaskImage: mask, maskImage: mask }}>
        <Enfoque img={`foto/${String(n).padStart(2, '0')}-hd-espalda.jpg`} {...HD} W={1080} H={1920 - bajar + 160} fx={fx} fy={fy} zoom={zoom ?? [1.15, Math.min(s, 2.2)]} dur={dur} delay={delay} cy={0.5} />
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- gestos propios de cada diseño
/** Cómo se despega el objeto del arte: sube, despega (sale por arriba), orbita, cruza o se mece. */
export type Gesto = { caja: Caja; tipo: 'sube' | 'despega' | 'orbita' | 'cruza' | 'mece'; dx?: number; dy?: number; rot?: number };
export const GESTOS: Record<number, Gesto> = {
  1: { caja: [30, 46, 72, 62], tipo: 'sube', dy: -260, rot: -9 },        // el yunque se suelta de la mano
  2: { caja: [25, 0, 70, 52], tipo: 'sube', dy: -170, rot: 7 },          // la luna se levanta de la hamaca
  3: { caja: [36, 0, 66, 50], tipo: 'despega', dy: -1200 },              // el cohete despega del patio
  4: { caja: [18, 6, 82, 55], tipo: 'sube', dy: -150, rot: -3 },         // el pueblo se eleva
  5: { caja: [0, 30, 40, 58], tipo: 'cruza', dx: -170, dy: -320, rot: -12 }, // el platillo se va
  6: { caja: [74, 62, 100, 92], tipo: 'orbita' },                         // la Tierra da la vuelta
  7: { caja: [70, 0, 100, 32], tipo: 'orbita' },                          // el planeta-balón sale en órbita
  8: { caja: [42, 0, 95, 42], tipo: 'sube', dy: -210, rot: 6 },          // la atarraya sube con sus estrellas
  9: { caja: [22, 25, 58, 62], tipo: 'sube', dy: -230, rot: 14 },        // el robot salta del anillo
  10: { caja: [10, 48, 88, 82], tipo: 'sube', dy: -240, rot: -6 },       // el pocillo flota
  11: { caja: [80, 52, 100, 80], tipo: 'mece' },                          // la chancleta se mece
  12: { caja: [48, 10, 100, 52], tipo: 'cruza', dx: 230, dy: -280, rot: -6 }, // el carro sale volando
};

/**
 * Copia exacta del objeto del arte que se despega del diseño completo (el diseño sigue entero debajo) y flota
 * con el gesto de cada pieza. Va dentro de la misma caja (w x h) en la que el arte completo se ve con `aire`.
 */
export const Despegue: React.FC<{ d: DisenoNG; w: number; h: number; aire?: number; desde: number; dur?: number }> = ({ d, w, h, aire = 0.05, desde, dur = 36 }) => {
  const f = useCurrentFrame();
  if (f < desde) return null;
  const g = GESTOS[d.n];
  const A = 1 / d.aspecto;
  const s = Math.min(w * (1 - 2 * aire), (h * (1 - 2 * aire)) / A);
  const L = w / 2 - 0.5 * s, T = h / 2 - (A / 2) * s;
  const c = g.caja;
  const bx = L + (c[0] / 100) * s, by = T + (c[1] / 100) * A * s, bw = ((c[2] - c[0]) / 100) * s, bh = ((c[3] - c[1]) / 100) * A * s;
  const cx = bx + bw / 2, cy = by + bh / 2;
  const p = interpolate(f, [desde, desde + dur], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin) });
  const t = f - desde;
  let tx = 0, ty = 0, r = 0, sc = 1 + 0.14 * p;
  let origen = `${cx}px ${cy}px`;
  if (g.tipo === 'sube' || g.tipo === 'cruza') { tx = (g.dx ?? 0) * p; ty = (g.dy ?? -180) * p + flota(t, 8 * p, 80); r = (g.rot ?? 0) * p + Math.sin(t / 22) * 2 * p; }
  if (g.tipo === 'despega') { const q = interpolate(f, [desde, desde + dur * 1.4], [0, 1], { extrapolateRight: 'clamp', easing: Easing.in(Easing.cubic) }); ty = (g.dy ?? -1000) * q; tx = Math.sin(t / 5) * 3 * q; sc = 1; }
  if (g.tipo === 'orbita') { const a = t * 0.075; const R = 250 * p; tx = Math.cos(a + Math.PI) * R + R; ty = Math.sin(a + Math.PI) * R * 0.45 - 40 * p; r = t * 1.6; }
  if (g.tipo === 'mece') { r = Math.sin(t / 9) * 26 * p; ty = -70 * p; origen = `${cx}px ${by - bh * 0.3}px`; }
  const mask = `radial-gradient(ellipse ${bw * 0.62}px ${bh * 0.62}px at ${cx}px ${cy}px, black 72%, transparent 100%)`;
  return (
    <div style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, transform: `translate(${tx}px, ${ty}px)`, filter: `drop-shadow(0 ${24 * p}px ${30 * p}px rgba(0,0,0,.6))` }}>
      <div style={{ position: 'absolute', inset: 0, transform: `rotate(${r}deg) scale(${sc})`, transformOrigin: origen, WebkitMaskImage: mask, maskImage: mask }}>
        <Img src={src(`arte/${nn(d.n)}-espalda.png`)} style={{ position: 'absolute', left: L, top: T, width: s, height: s * A, maxWidth: 'none', display: 'block' }} />
      </div>
    </div>
  );
};

/** El escudo del pecho (PNG exacto) dentro de su planeta noche, con la órbita violeta alrededor. */
export const EscudoPlaneta: React.FC<{ n: number; x: number; y: number; d?: number; delay?: number; quieto?: boolean }> = ({ n, x, y, d: D = 300, delay = 0, quieto }) => {
  const f0 = useCurrentFrame();
  const f = quieto ? 400 : f0;
  const p = entra(f, delay, 22);
  const fy = quieto ? 0 : flota(f, 7, 90, 2);
  return (
    <div style={{ position: 'absolute', left: x - D / 2, top: y - D / 2 + fy + (1 - p) * 160, width: D, height: D, transform: `scale(${0.2 + 0.8 * p})`, visibility: p > 0 ? 'visible' : 'hidden' }}>
      <Orbita cx={D / 2} cy={D / 2} rx={D * 0.78} ry={D * 0.2} tilt={-16} delay={delay + 6} vel={0.05} fase={1.2} mitad="atras" grosor={3} />
      <div style={{ position: 'absolute', inset: 0, borderRadius: '50%', background: `radial-gradient(circle at 35% 30%, #2a2350 0%, ${NG.panel} 62%, #0e0b1c 100%)`, boxShadow: '0 24px 50px rgba(0,0,0,.35)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <Img src={src(`arte/${nn(n)}-frente.png`)} style={{ maxWidth: '64%', maxHeight: '58%', display: 'block' }} />
      </div>
      <Orbita cx={D / 2} cy={D / 2} rx={D * 0.78} ry={D * 0.2} tilt={-16} delay={delay + 6} vel={0.05} fase={1.2} mitad="adelante" grosor={3} />
    </div>
  );
};

/**
 * La prenda de NG en una tarjeta: la espalda grande (foto real, la cámara ya cerca del estampado) y el escudo
 * en su planeta unido a ella por la órbita. Sin rótulos.
 */
export const TarjetaPrenda: React.FC<{ n: number; w: number; quieto?: boolean; planeta?: boolean }> = ({ n, w, quieto, planeta = true }) => {
  const h = w * 1.25;
  const [fx, fy, z] = ENFOQUE_E[n];
  return (
    <div style={{ position: 'absolute', left: 0, top: 0, width: w, height: h }}>
      <div style={{ position: 'absolute', inset: 0, overflow: 'hidden', boxShadow: '0 24px 60px rgba(35,28,24,.28)' }}>
        <Enfoque img={`foto/${nn(n)}-hd-espalda.jpg`} {...HD} W={w} H={h} fx={fx} fy={fy} zoom={[z * 0.95, z * 0.95]} />
      </div>
      {planeta && <EscudoPlaneta n={n} x={w * 0.86} y={h * 0.84} d={w * 0.36} quieto={quieto} delay={quieto ? 0 : 8} />}
    </div>
  );
};

// ---------------------------------------------------------------- lo que se escapa del estampado
/**
 * Elementos del arte de cada diseño (copias exactas recortadas del PNG aprobado: planetas, estrellas, la luna,
 * el vapor, la batería...). El diseño sigue completo; estas copias se despegan de él y se van flotando por el cuadro.
 * [archivo en ng/el, tamaño en pantalla (lado mayor, px)]. El tamaño se limita a 1,6 veces el recorte para no verse borroso.
 */
export const ELEMENTOS: Record<number, [string, number, number][]> = {
  1: [['01-el-3', 250, 420], ['01-esc-7', 220, 279], ['01-esc-1', 160, 181], ['01-el-5', 200, 267], ['01-esc-10', 150, 185]],
  2: [['02-esc-1', 230, 212], ['02-esc-0', 180, 140], ['02-esc-2', 150, 128], ['02-esc-1', 140, 212], ['02-esc-0', 120, 140]],
  3: [['03-esc-0', 240, 162], ['03-esc-9', 300, 266], ['03-esc-1', 190, 162], ['03-esc-6', 210, 255], ['03-esc-14', 150, 162], ['03-esc-5', 130, 142]],
  4: [['04-el-2', 420, 420], ['04-esc-4', 280, 360], ['04-el-3', 380, 420], ['04-esc-7', 220, 266], ['04-esc-5', 170, 207]],
  5: [['05-esc-11', 300, 276], ['05-esc-5', 190, 121], ['05-esc-14', 220, 184], ['05-esc-7', 160, 106], ['05-esc-6', 170, 117], ['05-esc-0', 130, 90]],
  6: [['06-esc-1', 320, 281], ['06-esc-14', 280, 264], ['06-esc-9', 240, 167], ['06-esc-5', 190, 181], ['06-esc-10', 160, 180]],
  7: [['07-esc-13', 300, 316], ['07-esc-15', 200, 189], ['07-esc-13', 160, 316], ['07-esc-15', 130, 189]],
  8: [['08-esc-2', 290, 232], ['08-esc-6', 260, 231], ['08-esc-14', 240, 207], ['08-esc-7', 210, 221], ['08-esc-11', 170, 144], ['08-esc-1', 150, 119]],
  9: [['09-esc-10', 300, 202], ['09-esc-12', 240, 160], ['09-esc-1', 170, 117], ['09-esc-2', 160, 108], ['09-esc-10', 160, 202]],
  10: [['10-el-5', 380, 420], ['10-esc-0', 300, 199], ['10-esc-7', 290, 202], ['10-esc-3', 220, 147], ['10-esc-8', 260, 355], ['10-esc-1', 160, 103]],
  11: [['11-el-0', 420, 420], ['11-esc-15', 260, 256], ['11-esc-7', 300, 289], ['11-esc-15', 160, 256]],
  12: [['12-el-3', 420, 420], ['12-el-1', 360, 420], ['12-esc-0', 320, 234], ['12-esc-2', 120, 81], ['12-esc-0', 180, 234]],
};
/** Sitios a los que se va cada elemento (centro, en px del cuadro): alrededor de la prenda, fuera de la zona del texto. */
const DESTINOS: [number, number][] = [[200, 700], [880, 760], [150, 1240], [930, 1300], [330, 1560], [760, 1580], [560, 640]];

/**
 * Los elementos salen del estampado (caja ox,oy,ow,oh en px del cuadro: donde está el arte en pantalla), crecen
 * como si se acercaran a la cámara y se quedan flotando, girando despacio y subiendo. Sin fundidos: nacen pequeños
 * encima de su propio dibujo. `destinos` cambia los sitios; `max` limita cuántos salen.
 */
export const Escapan: React.FC<{ n: number; ox: number; oy: number; ow: number; oh: number; desde?: number; paso?: number; max?: number; destinos?: [number, number][]; escala?: number; sombra?: boolean }> = ({ n, ox, oy, ow, oh, desde = 0, paso = 5, max = 6, destinos = DESTINOS, escala = 1, sombra = true }) => {
  const f = useCurrentFrame();
  const els = ELEMENTOS[n].slice(0, max);
  return (
    <>
      {els.map(([file, size, nat], i) => {
        const t0 = desde + i * paso;
        if (f < t0) return null;
        const t = f - t0;
        const r = (k: number) => { const x = Math.sin((n * 13 + i) * 91.7 + k * 47.3) * 43758.5453; return x - Math.floor(x); };
        const p = interpolate(t, [0, 34], [0, 1], { extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
        const sx = ox + ow * (0.25 + r(1) * 0.5), sy = oy + oh * (0.25 + r(2) * 0.5);
        const [dx, dy] = destinos[i % destinos.length];
        const lado = Math.min(size * escala, nat * 1.6);
        const x = sx + (dx - sx) * p + Math.sin(t / (28 + r(3) * 14) + i) * 10;
        const y = sy + (dy - sy) * p - t * (0.5 + r(4) * 0.7) + Math.cos(t / (32 + r(5) * 12) + i) * 8;
        const s = 0.28 + 0.72 * p;
        const rot = (r(6) - 0.5) * 30 + t * (r(7) - 0.5) * 1.6;
        return (
          <Img key={file + i} src={src(`el/${file}.png`)} style={{ position: 'absolute', left: x - lado / 2, top: y - lado / 2, width: lado, height: lado, objectFit: 'contain', transform: `scale(${s}) rotate(${rot}deg)`, filter: sombra ? `drop-shadow(0 ${18 * p}px ${22 * p}px rgba(0,0,0,.45))` : undefined }} />
        );
      })}
    </>
  );
};
