/** El video completo: cada escena con su fondo animado, su transición de entrada y el logo. */
import React from 'react';
import { AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import * as E from './escenas';
import { esOscuro, FondoAnimado, Logo, useFuente } from './ui';
import type { Escena, Fondo, Guion, Transicion } from './tipos';

export const FPS = 30;
/** Cuadros que se montan dos escenas seguidas durante la transición. */
export const CRUCE = 10;
const FONDOS: Fondo[] = ['oscuro', 'focos', 'claro', 'rejilla', 'diagonal'];
const TRANS: Transicion[] = ['deslizar', 'zoom', 'subir', 'cortina', 'fundido'];

/** La voz entra a los VOZ_INICIO cuadros; si la narración es más larga, la escena se alarga. */
const VOZ_INICIO = 8;
export const cuadrosDe = (e: Escena) => Math.max(15, Math.round(e.segundos * FPS), e.vozAudio && e.vozSegundos ? Math.ceil(e.vozSegundos * FPS) + VOZ_INICIO + CRUCE + 6 : 0);
export const duracion = (g: Guion) => g.escenas.reduce((a, e) => a + cuadrosDe(e), 0) - CRUCE * Math.max(0, g.escenas.length - 1);

const Entrada: React.FC<{ tipo: Transicion; primera: boolean; children: React.ReactNode }> = ({ tipo, primera, children }) => {
  const f = useCurrentFrame();
  const { width } = useVideoConfig();
  if (primera) return <AbsoluteFill>{children}</AbsoluteFill>;
  const p = interpolate(f, [0, CRUCE], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: (t) => 1 - Math.pow(1 - t, 3) });
  const style: React.CSSProperties =
    tipo === 'deslizar' ? { transform: `translateX(${(1 - p) * width}px)` }
    : tipo === 'subir' ? { transform: `translateY(${(1 - p) * 100}%)` }
    : tipo === 'zoom' ? { transform: `scale(${1.25 - 0.25 * p})`, opacity: p }
    : tipo === 'cortina' ? { clipPath: `inset(0 0 0 ${(1 - p) * 100}%)` }
    : { opacity: p };
  return <AbsoluteFill style={style}>{children}</AbsoluteFill>;
};

/** Acercamiento lento de cámara durante toda la escena (da sensación de rodaje). */
const Camara: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return <AbsoluteFill style={{ transform: `scale(${interpolate(f, [0, durationInFrames], [1, 1.035])})` }}>{children}</AbsoluteFill>;
};

const Cuerpo: React.FC<{ e: Escena; fondo: Fondo; precio: boolean }> = ({ e, fondo, precio }) => {
  const p = { fondo, precio } as const;
  switch (e.tipo) {
    case 'gancho': return <E.Gancho e={e} {...p} />;
    case 'producto': return <E.ProductoEsc e={e} {...p} />;
    case 'detalle': return <E.Detalle e={e} {...p} />;
    case 'coleccion': return <E.Coleccion e={e} {...p} />;
    case 'giro3d': return <E.Giro3D e={e} {...p} />;
    case 'web': return <E.Web e={e} {...p} />;
    case 'lista': return <E.Lista e={e} {...p} />;
    case 'oferta': return <E.Oferta e={e} {...p} />;
    case 'comparar': return <E.Comparar e={e} {...p} />;
    case 'vitrina': return <E.Vitrina e={e} {...p} />;
    case 'confianza': return <E.Confianza e={e} {...p} />;
    case 'cierre': return <E.Cierre e={e} {...p} />;
  }
};

export const Video: React.FC<Guion> = (g) => {
  useFuente();
  const { durationInFrames } = useVideoConfig();
  // Con narración, la música queda de fondo.
  const vol = g.escenas.some((e) => e.vozAudio) ? 0.18 : 0.8;
  let from = 0;
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      {g.escenas.map((e, i) => {
        const dur = cuadrosDe(e);
        const start = from;
        from += dur - CRUCE;
        // Sin fondo elegido, alterna los escenarios para que no se vean todos iguales.
        const fondo = e.fondo ?? (i === 0 && g.fondo ? g.fondo : FONDOS[(i + (g.fondo ? FONDOS.indexOf(g.fondo) : 0)) % FONDOS.length]);
        const trans = e.transicion ?? TRANS[i % TRANS.length];
        return (
          <Sequence key={i} from={start} durationInFrames={dur} name={`${i + 1}. ${e.tipo}`}>
            <Entrada tipo={trans} primera={i === 0}>
              {e.tipo !== 'cierre' && e.tipo !== 'detalle' && <FondoAnimado tipo={fondo} />}
              <Camara><Cuerpo e={e} fondo={fondo} precio={g.mostrarPrecio !== false} /></Camara>
              {e.tipo !== 'cierre' && <Logo oscuro={e.tipo === 'detalle' || esOscuro(fondo)} />}
            </Entrada>
            {e.vozAudio && <Sequence from={VOZ_INICIO} layout="none"><Audio src={staticFile(e.vozAudio)} /></Sequence>}
          </Sequence>
        );
      })}
      {g.musica && (
        <Audio src={staticFile(g.musica)} volume={(f) => interpolate(f, [0, 15, durationInFrames - 30, durationInFrames], [0, vol, vol, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })} />
      )}
    </AbsoluteFill>
  );
};
