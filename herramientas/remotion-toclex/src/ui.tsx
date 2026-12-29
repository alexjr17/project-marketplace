/** Piezas comunes de los videos: fuente, fondos animados, textos, precio, logo e íconos de redes. */
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, MARCA, pesos } from './datos';
import type { Fondo, Producto } from './tipos';

export const FONT = 'Inter, "Segoe UI", Arial, sans-serif';

/** Inter (la fuente de la tienda) cargada antes de pintar el primer cuadro. */
export const useFuente = () => {
  const [handle] = useState(() => delayRender('Cargando Inter'));
  useEffect(() => {
    const id = 'inter-css';
    if (!document.getElementById(id)) {
      const l = document.createElement('link');
      l.id = id; l.rel = 'stylesheet';
      l.href = 'https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..900&display=block';
      document.head.appendChild(l);
    }
    Promise.all([400, 600, 800, 900].map((w) => document.fonts.load(`${w} 40px Inter`)))
      .catch(() => null)
      .finally(() => continueRender(handle));
  }, [handle]);
};

const rgba = (hex: string, a: number) => {
  const h = hex.replace('#', '');
  return `rgba(${parseInt(h.slice(0, 2), 16)},${parseInt(h.slice(2, 4), 16)},${parseInt(h.slice(4, 6), 16)},${a})`;
};
export const esOscuro = (f: Fondo) => f !== 'claro' && f !== 'acento';
export const tinta = (f: Fondo) => (esOscuro(f) ? '#FFFFFF' : C.primario);

/** Fondos con movimiento propio (nunca una base o un aro detrás de la prenda). */
export const FondoAnimado: React.FC<{ tipo: Fondo }> = ({ tipo }) => {
  const f = useCurrentFrame();
  const { width: W, height: H } = useVideoConfig();
  if (tipo === 'claro') {
    return (
      <AbsoluteFill style={{ background: C.papel }}>
        <AbsoluteFill style={{ background: `radial-gradient(circle at ${50 + Math.sin(f / 50) * 18}% ${38 + Math.cos(f / 70) * 8}%, #FFFFFF 0%, ${rgba(C.papel, 0)} 55%)` }} />
        <div style={{ position: 'absolute', left: -200, right: -200, bottom: 260, height: 2, background: rgba(C.primario, 0.08) }} />
      </AbsoluteFill>
    );
  }
  if (tipo === 'acento') {
    return (
      <AbsoluteFill style={{ background: C.acento }}>
        {[0, 1, 2].map((i) => (
          <div key={i} style={{ position: 'absolute', width: 1400, height: 1400, borderRadius: '50%', border: `3px solid ${rgba(C.primario, 0.1)}`, left: W / 2 - 700, top: H / 2 - 700, transform: `scale(${0.3 + (((f / 90) + i / 3) % 1) * 1.4})`, opacity: 1 - (((f / 90) + i / 3) % 1) }} />
        ))}
      </AbsoluteFill>
    );
  }
  if (tipo === 'rejilla') {
    const off = (f * 2) % 120;
    return (
      <AbsoluteFill style={{ background: C.primario, overflow: 'hidden' }}>
        <div style={{ position: 'absolute', inset: -240, backgroundImage: `linear-gradient(${rgba(C.acento, 0.12)} 2px, transparent 2px), linear-gradient(90deg, ${rgba(C.acento, 0.12)} 2px, transparent 2px)`, backgroundSize: '120px 120px', transform: `translateY(${off}px) perspective(900px) rotateX(55deg)`, transformOrigin: '50% 100%', top: H * 0.45 }} />
        <AbsoluteFill style={{ background: `linear-gradient(${C.primario} 30%, transparent 60%, ${C.primario})` }} />
      </AbsoluteFill>
    );
  }
  if (tipo === 'diagonal') {
    return (
      <AbsoluteFill style={{ background: C.primario, overflow: 'hidden' }}>
        {[0, 1, 2, 3].map((i) => (
          <div key={i} style={{ position: 'absolute', width: 260, height: H * 2, left: -400 + i * 420 + ((f * 3) % 420), top: -H / 2, background: rgba(C.acento, 0.05 + i * 0.015), transform: 'rotate(24deg)' }} />
        ))}
      </AbsoluteFill>
    );
  }
  // oscuro y focos: carbón con una luz del acento que se mueve.
  const x = 50 + Math.sin(f / (tipo === 'focos' ? 25 : 60)) * (tipo === 'focos' ? 30 : 12);
  return (
    <AbsoluteFill style={{ background: C.primario }}>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 45% at ${x}% 36%, ${rgba(C.acento, tipo === 'focos' ? 0.32 : 0.16)} 0%, transparent 70%)` }} />
      {tipo === 'focos' && <AbsoluteFill style={{ background: `conic-gradient(from ${200 + Math.sin(f / 30) * 20}deg at 50% -10%, transparent 0deg, ${rgba('#FFFFFF', 0.08)} 12deg, transparent 24deg)` }} />}
    </AbsoluteFill>
  );
};

/** Título que entra palabra por palabra (sube con resorte). */
export const Titulo: React.FC<{ texto: string; color: string; size?: number; delay?: number; align?: 'center' | 'left'; maxWidth?: number }> = ({ texto, color, size = 110, delay = 0, align = 'center', maxWidth = 900 }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const words = texto.split(/\s+/);
  return (
    <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 1.0, letterSpacing: -size * 0.03, color, textAlign: align, maxWidth, textTransform: 'uppercase', display: 'flex', flexWrap: 'wrap', justifyContent: align === 'center' ? 'center' : 'flex-start', gap: `0 ${size * 0.25}px` }}>
      {words.map((w, i) => {
        const s = spring({ frame: f - delay - i * 3, fps, config: { damping: 14, stiffness: 160 } });
        return (
          <span key={i} style={{ display: 'inline-block', overflow: 'hidden', paddingBottom: size * 0.06 }}>
            <span style={{ display: 'inline-block', transform: `translateY(${(1 - s) * 110}%)` }}>{w}</span>
          </span>
        );
      })}
    </div>
  );
};

export const Sub: React.FC<{ texto: string; color: string; delay?: number; size?: number }> = ({ texto, color, delay = 10, size = 44 }) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [delay, delay + 12], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: size, color, opacity: a * 0.85, transform: `translateY(${(1 - a) * 20}px)`, textAlign: 'center', maxWidth: 860 }}>{texto}</div>;
};

/** Precio (y el de antes, tachado) en una pastilla del acento. */
export const Precio: React.FC<{ p: Pick<Producto, 'precio' | 'precioAntes'>; delay?: number; oscuro?: boolean; desde?: boolean }> = ({ p, delay = 12, oscuro = true, desde }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f - delay, fps, config: { damping: 12, stiffness: 180 } });
  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: 22, transform: `scale(${s})`, fontFamily: FONT }}>
      {p.precioAntes && p.precioAntes > p.precio && <span style={{ fontSize: 40, fontWeight: 600, color: oscuro ? 'rgba(255,255,255,.55)' : 'rgba(0,0,0,.45)', textDecoration: 'line-through' }}>{pesos(p.precioAntes)}</span>}
      <span style={{ background: C.acento, color: C.primario, fontWeight: 900, fontSize: 56, padding: '10px 34px', borderRadius: 999 }}>{desde ? 'desde ' : ''}{pesos(p.precio)}</span>
    </div>
  );
};

/** Logo arriba, dentro de la zona segura. */
export const Logo: React.FC<{ oscuro: boolean }> = ({ oscuro }) => {
  const src = oscuro ? MARCA.logos.completoOscuro : MARCA.logos.completo;
  if (!src) return null;
  return <Img src={staticFile(src)} style={{ position: 'absolute', top: 150, left: '50%', transform: 'translateX(-50%)', height: 56 }} />;
};

/** Ícono de red en un solo color (estilo TOCLEX): insignia del color y el dibujo calado. */
export const IconoRed: React.FC<{ red: string; size: number; color: string; fondo: string }> = ({ red, size, color, fondo }) => {
  const g = (() => {
    switch (red) {
      case 'instagram': return <><rect x="27" y="27" width="46" height="46" rx="14" fill="none" stroke={fondo} strokeWidth="7" /><circle cx="50" cy="50" r="11" fill="none" stroke={fondo} strokeWidth="7" /><circle cx="64" cy="36" r="4" fill={fondo} /></>;
      case 'tiktok': return <path d="M56 24v34a10 10 0 1 1-10-10M56 24c2 9 8 14 16 14" fill="none" stroke={fondo} strokeWidth="8" strokeLinecap="round" strokeLinejoin="round" />;
      case 'facebook': return <path d="M54 80V54h9l2-11H54v-7c0-3 1-6 6-6h6V20c-2 0-6-1-10-1-9 0-15 6-15 16v8h-9v11h9v26z" fill={fondo} />;
      case 'youtube': return <path d="M42 36l24 14-24 14z" fill={fondo} />;
      case 'whatsapp': return <><path d="M30 72l4-13a22 22 0 1 1 8 8z" fill="none" stroke={fondo} strokeWidth="6" strokeLinejoin="round" /><path d="M42 42c0 9 7 16 16 16" fill="none" stroke={fondo} strokeWidth="6" strokeLinecap="round" /></>;
      case 'web': return <><circle cx="50" cy="50" r="24" fill="none" stroke={fondo} strokeWidth="6" /><ellipse cx="50" cy="50" rx="10" ry="24" fill="none" stroke={fondo} strokeWidth="5" /><path d="M26 50h48" stroke={fondo} strokeWidth="5" /></>;
      default: return <text x="50" y="62" textAnchor="middle" fontSize="36" fontWeight="900" fill={fondo} fontFamily={FONT}>{red[0].toUpperCase()}</text>;
    }
  })();
  return (
    <svg width={size} height={size} viewBox="0 0 100 100" style={{ flexShrink: 0 }}>
      {red === 'instagram' || red === 'tiktok' ? <rect width="100" height="100" rx="26" fill={color} /> : <circle cx="50" cy="50" r="50" fill={color} />}
      {g}
    </svg>
  );
};
