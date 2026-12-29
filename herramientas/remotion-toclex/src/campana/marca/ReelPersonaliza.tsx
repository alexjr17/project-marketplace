/**
 * Contenido de marca antes del lanzamiento (dic-2026): «Diseña tu suéter en 3 pasos».
 * Sin voz ni IA: son capturas reales del personalizador 3D de toclex.com (public/marca).
 * Estilo de marca (no de colección): Inter, Charcoal, Off-White y lima, punto lima al final.
 * 15 s a 30 fps.
 */
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Easing, Img, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from 'remotion';
import { SLOGAN_MAYUS } from '../marca';

const C = { ink: '#1F1D1E', paper: '#F3F3EE', graph: '#747474', lime: '#ABD04C', studio: 'radial-gradient(ellipse 75% 55% at 50% 52%, #F0F0EC 0%, #E7E7E3 100%)' };
const F = 'Inter, sans-serif';
const m = (f: string) => staticFile('marca/' + f);
const ease = Easing.out(Easing.cubic);
const entra = (f: number, d = 0, dur = 10) => interpolate(f, [d, d + dur], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease });

export const DURACION_PERSONALIZA = 450;
const GIRO = 120; // cuadros del giro capturado (g000..g119)

const useInter = () => {
  const [h] = useState(() => delayRender('Inter'));
  useEffect(() => {
    new FontFace('Inter', `url(${m('Inter-Variable.ttf')})`, { weight: '100 900' }).load()
      .then((f) => { document.fonts.add(f); }).catch((e) => console.error(e)).finally(() => continueRender(h));
  }, [h]);
};

/** Titular con punto lima: entra de abajo. */
const Titular: React.FC<{ txt: string; d?: number; size?: number; top?: number; color?: string; paso?: string }> = ({ txt, d = 0, size = 120, top = 270, color = C.ink, paso }) => {
  const f = useCurrentFrame();
  const p = entra(f, d, 9);
  const ultimo = txt.slice(-1);
  const punto = ultimo === '.' || ultimo === '?';
  return (
    <div style={{ position: 'absolute', left: 72, right: 72, top, opacity: p, transform: `translateY(${(1 - p) * 40}px)` }}>
      {paso && (
        <div style={{ display: 'flex', alignItems: 'center', gap: 22, marginBottom: 26 }}>
          <div style={{ width: 84, height: 84, borderRadius: '50%', background: C.lime, color: C.ink, fontFamily: F, fontWeight: 800, fontSize: 46, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{paso}</div>
        </div>
      )}
      <div style={{ fontFamily: F, fontWeight: 900, fontSize: size, letterSpacing: '-0.045em', wordSpacing: '0.06em', lineHeight: 0.93, color, whiteSpace: 'pre-line' }}>
        {punto ? txt.slice(0, -1) : txt}{punto && <span style={{ color: C.lime }}>{ultimo}</span>}
      </div>
    </div>
  );
};

/** La prenda del editor: llena el ancho (≈80 %), con bordes fundidos al fondo del estudio. */
const Prenda: React.FC<{ file: string; top?: number; zoom?: [number, number]; dur?: number }> = ({ file, top = 480, zoom = [1, 1.04], dur = 90 }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], zoom, { extrapolateRight: 'clamp' });
  const mask = 'linear-gradient(to right,transparent 0,#000 8%,#000 92%,transparent 100%),linear-gradient(to bottom,transparent 0,#000 6%,#000 94%,transparent 100%)';
  return (
    <Img src={m(file)} style={{ position: 'absolute', left: 40, top, width: 1000, height: 1179, objectFit: 'cover', transform: `scale(${s})`, transformOrigin: '50% 40%', WebkitMaskImage: mask, WebkitMaskComposite: 'source-in', maskComposite: 'intersect' } as React.CSSProperties} />
  );
};

const Escena1: React.FC = () => (
  <AbsoluteFill style={{ background: C.studio }}>
    <Prenda file="blanco.png" zoom={[1.06, 1]} dur={60} />
    <Titular txt={"¿Y si lo\ndiseñas tú?"} size={124} />
  </AbsoluteFill>
);

/** Paso 1: el color cambia a golpes (blanco → gris → negro). */
const Escena2: React.FC = () => {
  const f = useCurrentFrame();
  const file = f < 22 ? 'blanco.png' : f < 44 ? 'gris.png' : 'negro.png';
  return (
    <AbsoluteFill style={{ background: C.studio }}>
      <Prenda file={file} zoom={[1, 1]} />
      <Titular txt="Elige prenda y color." paso="1" size={104} top={250} />
      <div style={{ position: 'absolute', right: 72, top: 250, display: 'flex', gap: 22 }}>
        {[['#FFFFFF', 0], ['#A9B0BC', 22], ['#1F1D1E', 44]].map(([c, t]) => (
          <div key={c as string} style={{ width: 86, height: 86, borderRadius: '50%', background: c as string, border: `6px solid ${f >= (t as number) && f < (t as number) + 22 || (t === 44 && f >= 44) ? C.lime : 'rgba(0,0,0,.12)'}` }} />
        ))}
      </div>
    </AbsoluteFill>
  );
};

/** Paso 2: el diseño aparece con las guías del editor y luego limpio. */
const Escena3: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: C.studio }}>
      <Prenda file="negro.png" zoom={[1, 1]} />
      <div style={{ opacity: entra(f, 6, 6) }}><Prenda file="guias.png" zoom={[1, 1]} /></div>
      <div style={{ opacity: entra(f, 52, 8) }}><Prenda file="hazlo.png" zoom={[1, 1.03]} dur={40} /></div>
      <Titular txt="Sube tu diseño." paso="2" size={112} top={250} />
    </AbsoluteFill>
  );
};

/** Paso 3: el giro real del 3D (cuadros capturados del editor). */
const Escena4: React.FC = () => {
  const f = useCurrentFrame();
  const i = Math.min(GIRO - 1, Math.floor(f * (GIRO / 120)));
  return (
    <AbsoluteFill style={{ background: C.studio }}>
      <Prenda file={`giro/g${String(i).padStart(3, '0')}.png`} zoom={[1.02, 1.08]} dur={120} />
      <Titular txt="Míralo en 3D." paso="3" size={112} top={250} />
    </AbsoluteFill>
  );
};

const Cierre: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: C.ink, alignItems: 'center' }}>
      <div style={{ position: 'absolute', top: 470, left: 72, right: 72, opacity: entra(f, 0, 8), transform: `translateY(${(1 - entra(f, 0, 8)) * 30}px)` }}>
        <div style={{ fontFamily: F, fontWeight: 900, fontSize: 128, letterSpacing: '-0.045em', lineHeight: 0.93, color: C.paper }}>Diseña<br />el tuyo<span style={{ color: C.lime }}>.</span></div>
      </div>
      <div style={{ position: 'absolute', top: 820, left: 72, opacity: entra(f, 8, 8) }}>
        <div style={{ display: 'inline-flex', background: C.lime, color: C.ink, fontFamily: F, fontWeight: 700, fontSize: 50, padding: '30px 54px', borderRadius: 999, letterSpacing: '-0.01em' }}>toclex.com/personaliza</div>
      </div>
      <div style={{ position: 'absolute', top: 1000, left: 72, fontFamily: F, fontWeight: 500, fontSize: 38, color: '#BDBDB6', opacity: entra(f, 14, 8) }}>Precio al momento. Pagas solo lo que diseñas.</div>
      <div style={{ position: 'absolute', top: 1460, left: 72, right: 72, display: 'flex', justifyContent: 'space-between', alignItems: 'center', opacity: entra(f, 18, 10) }}>
        <Img src={m('toclex-logo-light.png')} style={{ height: 58 }} />
        <div style={{ fontFamily: F, fontWeight: 600, fontSize: 26, letterSpacing: '0.28em', color: C.paper }}>{SLOGAN_MAYUS}</div>
      </div>
    </AbsoluteFill>
  );
};

export const ReelPersonaliza: React.FC = () => {
  useInter();
  return (
    <AbsoluteFill style={{ background: C.studio }}>
      <Sequence durationInFrames={60}><Escena1 /></Sequence>
      <Sequence from={60} durationInFrames={70}><Escena2 /></Sequence>
      <Sequence from={130} durationInFrames={100}><Escena3 /></Sequence>
      <Sequence from={230} durationInFrames={120}><Escena4 /></Sequence>
      <Sequence from={350} durationInFrames={100}><Cierre /></Sequence>
    </AbsoluteFill>
  );
};
