/** Escenas de los videos de TOCLEX. Todo dentro de la zona segura de 9:16 (220 px arriba, 320 abajo). */
import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, MARCA, plantilla, producto } from './datos';
import { esOscuro, FONT, IconoRed, Precio, Sub, tinta, Titulo } from './ui';
import type { Escena, Fondo, Producto } from './tipos';

type P<T extends Escena['tipo']> = { e: Extract<Escena, { tipo: T }>; fondo: Fondo; precio: boolean };
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const foto = (p: Producto, vista?: 'frente' | 'espalda') => staticFile((vista === 'espalda' && p.espalda) || p.imagen || p.espalda || '');
const Zona: React.FC<{ children: React.ReactNode; justify?: 'center' | 'flex-start' | 'space-between'; gap?: number }> = ({ children, justify = 'center', gap = 40 }) => (
  <AbsoluteFill style={{ top: 240, bottom: 330, left: 80, right: 80, width: 'auto', height: 'auto', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: justify, gap }}>{children}</AbsoluteFill>
);

/** Tarjeta de la foto del producto: entra con resorte y se acerca despacio (Ken Burns). */
const Tarjeta: React.FC<{ src: string; w: number; h: number; delay?: number; giro?: number }> = ({ src, w, h, delay = 0, giro = 0 }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f - delay, fps, config: { damping: 15, stiffness: 120 } });
  return (
    <div style={{ width: w, height: h, borderRadius: 36, overflow: 'hidden', background: '#FFFFFF', boxShadow: '0 40px 80px rgba(0,0,0,.35)', transform: `translateY(${(1 - s) * 220}px) scale(${0.85 + 0.15 * s}) rotate(${(1 - s) * giro}deg)`, opacity: s }}>
      <Img src={src} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.04 + f * 0.0012})` }} />
    </div>
  );
};

export const Gancho: React.FC<P<'gancho'>> = ({ e, fondo }) => (
  <Zona gap={36}>
    <Titulo texto={e.texto} color={tinta(fondo)} size={e.texto.length > 28 ? 96 : 124} />
    {e.sub && <Sub texto={e.sub} color={tinta(fondo)} delay={14} />}
  </Zona>
);

export const ProductoEsc: React.FC<P<'producto'>> = ({ e, fondo, precio }) => {
  const p = producto(e.producto);
  const f = useCurrentFrame();
  return (
    <Zona gap={44}>
      {e.etiqueta && <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 34, color: C.primario, background: C.acento, padding: '8px 26px', borderRadius: 999, opacity: interpolate(f, [4, 12], [0, 1], clamp) }}>{e.etiqueta}</div>}
      <Tarjeta src={foto(p, e.vista)} w={760} h={900} giro={-4} />
      <Titulo texto={e.texto ?? p.nombre} color={tinta(fondo)} size={64} delay={8} />
      {precio && <Precio p={p} oscuro={esOscuro(fondo)} delay={16} />}
    </Zona>
  );
};

export const Detalle: React.FC<P<'detalle'>> = ({ e }) => {
  const p = producto(e.producto);
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(f, [0, durationInFrames], [e.zoom ?? 1.8, (e.zoom ?? 1.8) * 1.15]);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ overflow: 'hidden', background: '#FFFFFF' }}>
        <Img src={foto(p, e.vista)} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`, transformOrigin: `${(e.x ?? 0.5) * 100}% ${(e.y ?? 0.45) * 100}%` }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: 'linear-gradient(transparent 55%, rgba(0,0,0,.65))' }} />
      {e.texto && <div style={{ position: 'absolute', left: 80, right: 80, bottom: 360 }}><Titulo texto={e.texto} color="#FFFFFF" size={72} align="left" /></div>}
    </AbsoluteFill>
  );
};

export const Coleccion: React.FC<P<'coleccion'>> = ({ e, fondo, precio }) => {
  const ps = e.productos.slice(0, 4).map(producto);
  return (
    <Zona gap={40}>
      {e.texto && <Titulo texto={e.texto} color={tinta(fondo)} size={84} />}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 26 }}>
        {ps.map((p, i) => (
          <div key={p.id} style={{ display: 'flex', flexDirection: 'column', gap: 10, alignItems: 'center' }}>
            <Tarjeta src={foto(p)} w={420} h={ps.length > 2 ? 470 : 620} delay={6 + i * 5} giro={i % 2 ? 5 : -5} />
            {precio && <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 34, color: tinta(fondo) }}>{p.nombre.length > 22 ? p.nombre.slice(0, 21) + '…' : p.nombre}</div>}
          </div>
        ))}
      </div>
    </Zona>
  );
};

/** Cuadro en que termina la subida del diseño y aparece estampado en el giro 3D. */
const ESTAMPA = 82;

export const Giro3D: React.FC<P<'giro3d'>> = ({ e, fondo, precio }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const n = e.cuadros ?? 90;
  const t = e.plantilla ? plantilla(e.plantilla) : null;
  const s = spring({ frame: f, fps, config: { damping: 16, stiffness: 90 } });
  return (
    <Zona gap={30}>
      {e.texto && <Titulo texto={e.texto} color={tinta(fondo)} size={84} />}
      <div style={{ position: 'relative', width: 920, height: e.subida ? 880 : 1060, transform: `scale(${0.8 + 0.2 * s})`, opacity: s }}>
        {/* Luz detrás del modelo: separa una prenda oscura de un fondo oscuro (sin base ni aro). */}
        <div style={{ position: 'absolute', inset: 60, borderRadius: '50%', background: `radial-gradient(circle, ${esOscuro(fondo) ? 'rgba(255,255,255,.28)' : 'rgba(255,255,255,.9)'} 0%, transparent 62%)` }} />
        <Img src={staticFile(`${e.giro}/${String(f % n).padStart(4, '0')}.png`)} style={{ position: 'relative', width: '100%', height: '100%', objectFit: 'contain', transform: `scale(${e.escala ?? 1.25})`, filter: 'drop-shadow(0 30px 40px rgba(0,0,0,.35))' }} />
        {/* Cuando termina la subida, el diseño aparece estampado (mismo cuadro del giro, encima). */}
        {e.giroDiseno && f >= ESTAMPA && (
          <>
            <Img src={staticFile(`${e.giroDiseno}/${String(f % n).padStart(4, '0')}.png`)} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'contain', transform: `scale(${(e.escala ?? 1.25) * (1 + 0.04 * Math.sin(Math.min(1, (f - ESTAMPA) / 10) * Math.PI))})`, opacity: interpolate(f, [ESTAMPA, ESTAMPA + 6], [0, 1], clamp) }} />
            <div style={{ position: 'absolute', inset: 120, borderRadius: '50%', background: `radial-gradient(circle, ${C.acento}66 0%, transparent 60%)`, opacity: interpolate(f, [ESTAMPA, ESTAMPA + 4, ESTAMPA + 22], [0, 1, 0], clamp) }} />
          </>
        )}
      </div>
      {e.sub && <Sub texto={e.sub} color={tinta(fondo)} delay={10} />}
      {e.subida && (() => {
        const p = interpolate(f, [22, ESTAMPA], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 2) });
        return (
          <div style={{ display: 'flex', alignItems: 'center', gap: 22, width: 640, padding: '20px 28px', borderRadius: 24, background: esOscuro(fondo) ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.06)', border: `2px solid ${esOscuro(fondo) ? 'rgba(255,255,255,.14)' : 'rgba(0,0,0,.1)'}`, fontFamily: FONT, opacity: interpolate(f, [14, 22], [0, 1], clamp) }}>
            <div style={{ width: 58, height: 58, borderRadius: 14, background: C.acento, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>
              <svg width={32} height={32} viewBox="0 0 24 24" fill="none" stroke={C.primario} strokeWidth={2.6} strokeLinecap="round" strokeLinejoin="round">{p < 1 ? <><path d="M12 16V4" /><path d="M6 10l6-6 6 6" /><path d="M4 20h16" /></> : <path d="M5 12.5l4.5 4.5L19 7" />}</svg>
            </div>
            <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 10 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 32, fontWeight: 700, color: tinta(fondo) }}><span>{e.subida}</span><span style={{ color: C.acento }}>{p < 1 ? `${Math.round(p * 100)} %` : 'Listo'}</span></div>
              <div style={{ height: 10, borderRadius: 5, background: esOscuro(fondo) ? 'rgba(255,255,255,.15)' : 'rgba(0,0,0,.12)' }}><div style={{ width: `${p * 100}%`, height: '100%', borderRadius: 5, background: C.acento }} /></div>
            </div>
          </div>
        );
      })()}
      {precio && t && <Precio p={{ precio: t.precioDesde, precioAntes: null }} desde oscuro={esOscuro(fondo)} delay={18} />}
    </Zona>
  );
};

/** La página de la tienda en una ventana del navegador: se escribe la dirección y aparece el producto. */
export const Web: React.FC<P<'web'>> = ({ e, fondo, precio }) => {
  const p = producto(e.producto);
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const url = `${MARCA.web}/producto/${p.slug}`;
  const typed = url.slice(0, Math.floor(interpolate(f, [4, 4 + url.length * 0.45], [0, url.length], clamp)));
  const fin = 6 + url.length * 0.45;
  const page = spring({ frame: f - fin, fps, config: { damping: 16 } });
  const toque = fin + 34;
  const tap = interpolate(f, [toque, toque + 5, toque + 10], [1, 0.9, 1], clamp);
  const va = interpolate(f, [fin + 12, toque], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  const onda = interpolate(f, [toque, toque + 14], [0, 1], clamp);
  return (
    <Zona gap={50}>
      {e.texto && <Titulo texto={e.texto} color={tinta(fondo)} size={80} />}
      <div style={{ width: 880, borderRadius: 28, overflow: 'hidden', background: '#FFFFFF', boxShadow: '0 40px 90px rgba(0,0,0,.4)', fontFamily: FONT }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14, padding: '20px 24px', background: '#EDEDEA' }}>
          {['#FF5F57', '#FEBC2E', '#28C840'].map((c) => <span key={c} style={{ width: 18, height: 18, borderRadius: 9, background: c }} />)}
          <div style={{ flex: 1, marginLeft: 12, background: '#FFFFFF', borderRadius: 999, padding: '10px 24px', fontSize: 28, color: '#333', whiteSpace: 'nowrap', overflow: 'hidden' }}>{typed}<span style={{ opacity: f % 20 < 10 ? 1 : 0 }}>|</span></div>
        </div>
        <div style={{ opacity: page, transform: `translateY(${(1 - page) * 40}px)` }}>
          <div style={{ height: 640, overflow: 'hidden' }}><Img src={foto(p)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} /></div>
          <div style={{ padding: '26px 34px 34px', display: 'flex', flexDirection: 'column', gap: 14 }}>
            <div style={{ fontWeight: 800, fontSize: 40, color: C.primario }}>{p.nombre}</div>
            {precio && <div style={{ fontWeight: 900, fontSize: 44, color: C.primario }}>{`$${p.precio.toLocaleString('es-CO')}`}</div>}
            <div style={{ position: 'relative', alignSelf: 'flex-start', background: f >= toque ? C.acento : C.primario, color: f >= toque ? C.primario : '#FFFFFF', fontWeight: 800, fontSize: 32, padding: '16px 44px', borderRadius: 999, transform: `scale(${tap})` }}>
              {f >= toque ? 'Agregado ✓' : 'Comprar'}
              {/* Cursor que llega al botón y lo pulsa. */}
              <div style={{ position: 'absolute', left: 120 + (1 - va) * 520, top: 34 + (1 - va) * -380, opacity: interpolate(f, [fin + 8, fin + 14], [0, 1], clamp), pointerEvents: 'none' }}>
                <div style={{ position: 'absolute', left: -30, top: -30, width: 60, height: 60, borderRadius: 30, border: `4px solid ${C.acento}`, opacity: f >= toque ? 1 - onda : 0, transform: `scale(${0.4 + onda * 1.4})` }} />
                <svg width={54} height={62} viewBox="0 0 27 31"><path d="M2 2 L2 25 L8 19 L12.5 29 L16.5 27 L12 17.5 L20 17.5 Z" fill="#111" stroke="#fff" strokeWidth={2} strokeLinejoin="round" /></svg>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Zona>
  );
};

export const Lista: React.FC<P<'lista'>> = ({ e, fondo }) => {
  const f = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const puntos = e.puntos.slice(0, 5);
  const oscuro = esOscuro(fondo);
  // Cada paso se resalta por turno, al ritmo de la escena (y de la voz).
  const paso = Math.floor(interpolate(f, [18, durationInFrames - 14], [0, puntos.length], clamp));
  return (
    <Zona gap={64}>
      <Titulo texto={e.titulo} color={tinta(fondo)} size={110} />
      <div style={{ display: 'flex', flexDirection: 'column', gap: 26, width: 900 }}>
        {puntos.map((t, i) => {
          const s = spring({ frame: f - 10 - i * 7, fps, config: { damping: 14 } });
          const activo = i === Math.min(paso, puntos.length - 1);
          const hecho = i < paso;
          return (
            <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 30, padding: '26px 34px', borderRadius: 30, fontFamily: FONT,
              background: activo ? C.acento : oscuro ? 'rgba(255,255,255,.07)' : 'rgba(0,0,0,.05)',
              border: `2px solid ${activo ? C.acento : oscuro ? 'rgba(255,255,255,.12)' : 'rgba(0,0,0,.08)'}`,
              opacity: s, transform: `translateX(${(1 - s) * -80}px) scale(${activo ? 1.03 : 1})` }}>
              <span style={{ width: 76, height: 76, borderRadius: 38, background: activo ? C.primario : C.acento, color: activo ? C.acento : C.primario, fontWeight: 900, fontSize: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>{hecho ? '✓' : i + 1}</span>
              <span style={{ fontWeight: 800, fontSize: 54, color: activo ? C.primario : tinta(fondo), lineHeight: 1.1 }}>{t}</span>
            </div>
          );
        })}
      </div>
    </Zona>
  );
};

export const Oferta: React.FC<P<'oferta'>> = ({ e, fondo }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const n = Math.round(interpolate(f, [4, 24], [0, e.valor], clamp));
  const s = spring({ frame: f - 2, fps, config: { damping: 10, stiffness: 140 } });
  return (
    <Zona gap={30}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 360, lineHeight: 0.9, letterSpacing: -16, color: fondo === 'acento' ? C.primario : C.acento, transform: `scale(${s})` }}>-{n}%</div>
      {e.texto && <Titulo texto={e.texto} color={tinta(fondo)} size={80} delay={10} />}
      {e.codigo && <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 44, color: tinta(fondo), border: `4px dashed ${tinta(fondo)}`, padding: '14px 40px', borderRadius: 20, opacity: interpolate(f, [22, 32], [0, 1], clamp) }}>Código {e.codigo}</div>}
    </Zona>
  );
};

/** Dos productos lado a lado, mismo tamaño y mismo encuadre (igualdad de condiciones). */
export const Comparar: React.FC<P<'comparar'>> = ({ e, fondo }) => {
  const a = producto(e.a), b = producto(e.b);
  const f = useCurrentFrame();
  return (
    <Zona gap={50}>
      <Titulo texto={e.texto ?? '¿Cuál eliges?'} color={tinta(fondo)} size={92} />
      <div style={{ display: 'flex', gap: 30, alignItems: 'center' }}>
        {[a, b].map((p, i) => (
          <div key={p.id} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18 }}>
            <Tarjeta src={foto(p)} w={420} h={560} delay={6 + i * 6} giro={i ? 4 : -4} />
            <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 90, color: C.acento, opacity: interpolate(f, [20 + i * 6, 28 + i * 6], [0, 1], clamp) }}>{i ? 'B' : 'A'}</div>
          </div>
        ))}
      </div>
    </Zona>
  );
};

/** Cierre: logo, mensaje, botón y la web y las redes con íconos de un color (sin repetir el @). */
export const Cierre: React.FC<P<'cierre'>> = ({ e }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = (d: number) => spring({ frame: f - d, fps, config: { damping: 16 } });
  const redes = MARCA.redes;
  const mismo = redes.length > 1 && new Set(redes.map((r) => r.usuario)).size === 1;
  const icon = MARCA.logos.iconoOscuro;
  const linea = (d: number): React.CSSProperties => ({ opacity: a(d), transform: `translateY(${(1 - a(d)) * 30}px)` });
  return (
    <AbsoluteFill style={{ background: C.primario }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 30%, ${C.acento}38, transparent 45%)` }} />
      <Zona gap={0}>
        {icon && <Img src={staticFile(icon)} style={{ height: 190, ...linea(0) }} />}
        <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 104, color: '#FFFFFF', marginTop: 24, letterSpacing: -2, ...linea(3) }}>{MARCA.nombre}</div>
        {(e.texto ?? MARCA.lema) && <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 44, color: 'rgba(255,255,255,.85)', marginTop: 36, textAlign: 'center', ...linea(10) }}>{e.texto ?? MARCA.lema}</div>}
        <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 46, color: C.primario, background: C.acento, padding: '18px 56px', borderRadius: 999, marginTop: 44, ...linea(14) }}>{e.cta ?? 'Compra ya'}</div>
        <div style={{ width: 80, height: 5, background: C.acento, marginTop: 60, ...linea(20) }} />
        <div style={{ display: 'flex', alignItems: 'center', gap: 18, marginTop: 40, ...linea(22) }}>
          <IconoRed red="web" size={62} color={C.acento} fondo={C.primario} />
          <span style={{ fontFamily: FONT, fontWeight: 800, fontSize: 52, color: '#FFFFFF' }}>{MARCA.web}</span>
        </div>
        {mismo ? (
          <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18, marginTop: 34, ...linea(26) }}>
            <div style={{ display: 'flex', gap: 22 }}>{redes.map((r) => <IconoRed key={r.red} red={r.red} size={80} color={C.acento} fondo={C.primario} />)}</div>
            <span style={{ fontFamily: FONT, fontWeight: 700, fontSize: 42, color: 'rgba(255,255,255,.9)' }}>@{redes[0].usuario}</span>
          </div>
        ) : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16, marginTop: 34, ...linea(26) }}>
            {redes.map((r) => (
              <div key={r.red} style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
                <IconoRed red={r.red} size={54} color={C.acento} fondo={C.primario} />
                <span style={{ fontFamily: FONT, fontWeight: 700, fontSize: 40, color: 'rgba(255,255,255,.9)' }}>@{r.usuario}</span>
              </div>
            ))}
          </div>
        )}
      </Zona>
    </AbsoluteFill>
  );
};

/** Confianza: candado que se cierra, el mensaje, los medios de pago y a dónde se envía. */
export const Confianza: React.FC<P<'confianza'>> = ({ e, fondo }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = tinta(fondo);
  const entra = spring({ frame: f, fps, config: { damping: 13 } });
  const cierra = spring({ frame: f - 14, fps, config: { damping: 9, stiffness: 160 } });
  const brillo = interpolate(f, [18, 30, 60], [0, 1, 0.35], clamp);
  return (
    <Zona gap={52}>
      <div style={{ position: 'relative', width: 260, height: 300, transform: `scale(${0.6 + 0.4 * entra})`, opacity: entra }}>
        <div style={{ position: 'absolute', inset: '-20px -90px -160px -90px', borderRadius: '50%', background: `radial-gradient(circle, ${C.acento}55 0%, transparent 65%)`, opacity: brillo }} />
        <svg viewBox="0 0 260 300" width={260} height={300} style={{ position: 'absolute', inset: 0 }}>
          <path d="M70 140 V95 a60 60 0 0 1 120 0 V140" fill="none" stroke={t} strokeWidth={26} strokeLinecap="round"
            transform={`translate(0 ${(1 - cierra) * -46})`} />
          <rect x={30} y={130} width={200} height={160} rx={34} fill={C.acento} />
          <circle cx={130} cy={196} r={20} fill={C.primario} />
          <rect x={121} y={204} width={18} height={44} rx={9} fill={C.primario} />
        </svg>
      </div>
      <Titulo texto={e.texto} color={t} size={e.texto.length > 22 ? 84 : 100} />
      {e.sub && <Sub texto={e.sub} color={t} delay={16} />}
      {e.pagos && (
        <div style={{ display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 20, maxWidth: 900 }}>
          {e.pagos.map((x, i) => {
            const s = spring({ frame: f - 24 - i * 6, fps, config: { damping: 14 } });
            return <div key={x} style={{ fontFamily: FONT, fontWeight: 800, fontSize: 40, color: t, border: `3px solid ${C.acento}`, padding: '14px 34px', borderRadius: 999, opacity: s, transform: `translateY(${(1 - s) * 40}px)` }}>{x}</div>;
          })}
        </div>
      )}
      {e.envios && (
        <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 34, color: t, opacity: interpolate(f, [44, 58], [0, 0.85], clamp) * (esOscuro(fondo) ? 1 : 0.9), textAlign: 'center', maxWidth: 880, lineHeight: 1.35 }}>{e.envios}</div>
      )}
    </Zona>
  );
};

/** Vitrina: un modelo 3D de cada tipo girando con el mismo diseño, en cuadrícula pareja. */
export const Vitrina: React.FC<P<'vitrina'>> = ({ e, fondo }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ms = e.modelos.slice(0, 6);
  const oscuro = esOscuro(fondo);
  return (
    <Zona gap={44}>
      {e.texto && <Titulo texto={e.texto} color={tinta(fondo)} size={84} />}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 22 }}>
        {ms.map((m, i) => {
          const s = spring({ frame: f - 4 - i * 4, fps, config: { damping: 15 } });
          const n = m.cuadros ?? 90;
          // Cada uno arranca en otro punto del giro para que no se vean sincronizados.
          const k = (f + i * 15) % n;
          return (
            <div key={m.giro} style={{ width: 440, height: 352, borderRadius: 30, background: oscuro ? 'rgba(255,255,255,.06)' : 'rgba(0,0,0,.05)', border: `2px solid ${oscuro ? 'rgba(255,255,255,.1)' : 'rgba(0,0,0,.08)'}`, display: 'flex', flexDirection: 'column', alignItems: 'center', overflow: 'hidden', opacity: s, transform: `translateY(${(1 - s) * 60}px) scale(${0.9 + 0.1 * s})` }}>
              <div style={{ position: 'relative', width: 440, height: 296, overflow: 'hidden' }}>
                <div style={{ position: 'absolute', inset: 20, borderRadius: '50%', background: `radial-gradient(circle, ${oscuro ? 'rgba(255,255,255,.16)' : 'rgba(255,255,255,.9)'} 0%, transparent 65%)` }} />
                <Img src={staticFile(`${m.giro}/${String(k).padStart(4, '0')}.png`)} style={{ position: 'relative', width: '100%', height: '100%', objectFit: 'contain', transform: `scale(${m.escala ?? 1.45})`, filter: 'drop-shadow(0 16px 20px rgba(0,0,0,.35))' }} />
              </div>
              <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 30, color: tinta(fondo), marginTop: 6 }}>{m.nombre}</div>
            </div>
          );
        })}
      </div>
    </Zona>
  );
};
