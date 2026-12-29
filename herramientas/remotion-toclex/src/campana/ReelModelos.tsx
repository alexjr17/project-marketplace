/**
 * Reel 2 · Lanzamiento con modelos en movimiento (CONSTRUCTED SPIRITS), 24 s, 9:16.
 * Cinco tomas de IA (Kling 3 Pro) desde las fotos reales de frente: 04 paso, 03 mirada, 01 giro (solo el tramo sano), 08 MENDED sentado con la mano en el hombro y 09 KINDRED se miran. Las espaldas con el diseño salen de las fotos reales.
 * Sin canción: ambiente de estudio y golpes en los cortes (el audio en tendencia se pone en cada red).
 * Con la prop `musica`: la canción propia de base (Facebook, WhatsApp, web, Marketplace), cortes en el tiempo y mezcla más baja de ambiente y golpes.
 */
import React from 'react';
import { AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame } from 'remotion';
import { CS, Cuadros, HEAD, SERIF, Fondo, Micro, Sello, Titular, entra, nn, src, useFuentesCS } from './base';
import { SLOGAN_MAYUS } from './marca';
import { Destello, Punch } from './CampanaCS';

/** Logo oficial pequeño y fijo arriba a la izquierda (fuera de los botones de la app). */
const LogoFijo: React.FC = () => (
  <Img src={src('toclex-logo.png')} style={{ position: 'absolute', left: 80, top: 254, height: 44, display: 'block' }} />
);

const Sonido: React.FC<{ en: number; archivo: string; volumen?: number }> = ({ en, archivo, volumen = 0.5 }) => (
  <Sequence from={en} durationInFrames={20} layout="none">
    <Audio src={src('sfx/' + archivo)} volume={volumen} />
  </Sequence>
);

const ESPALDAS = [1, 2, 5, 8, 11, 12];
const NOMBRES: Record<number, [string, string]> = {
  1: ['THE SIGNATURE', 'FIRMAR'],
  2: ['ASCEND', 'SUBIR'],
  5: ['ROOTED', 'DE AQUÍ'],
  8: ['MENDED', 'REPARARSE'],
  11: ['LEAP', 'SALTAR'],
  12: ['HORIZON', 'IR POR MÁS'],
};
const PASO = 32; // 1,07 s por espalda

// Tiempos (30 fps)
const T = { set: 0, paso: 54, ella: 144, espaldas: 210, giro: 402, apoyo: 450, miran: 555, cierre: 660, fin: 720 };
export const DURACION_REEL_MODELOS = T.fin;

/** Inicio de cada espalda (la última termina en T.giro). */
const ESPALDAS_BASE = ESPALDAS.map((_, i) => T.espaldas + i * PASO);

/**
 * Versión con la canción propia (cs-tema-coleccion, 85 BPM, un tiempo = 21,18 cuadros): mismos planos y textos,
 * con cada corte en un tiempo. La entrada de las palmas (11,23 s) cae en la cuarta espalda, las palmas fuertes (14,76 s)
 * en el plano de él sentado con la mano de ella en el hombro y el golpe final (21,82 s) en el cierre.
 */
const T_BASE = T;
const T_MUSICA = { ...T, paso: 62, ella: 146, espaldas: 210, giro: 400, apoyo: 443, miran: 549, cierre: 655 };
const ESPALDAS_MUSICA = [210, 242, 274, 305, 337, 369];

/** Niveles de la mezcla (volumen lineal de Remotion). Con canción, el ambiente solo da textura y los golpes acompañan sin pelear. */
const MEZCLA = {
  sinMusica: { ambiente: 0.9, paso: 0.8, mirada: 0.7, golpe: 0.55, golpeSuave: 0.45, whoosh: 0.35, musica: 0 },
  conMusica: { ambiente: 0.22, paso: 0.25, mirada: 0.22, golpe: 0.2, golpeSuave: 0.15, whoosh: 0.16, musica: 0.82 },
};

export type ReelModelosProps = {
  /** Canción debajo del reel (ruta dentro de public/, ej. 'musica/cs-tema-coleccion.mp3'). Sin ella queda la versión para audio en tendencia. */
  musica?: string;
};

const CierreModelos: React.FC = () => {
  const f = useCurrentFrame();
  const p = (d: number) => entra(f, d, 10);
  const sube = (d: number): React.CSSProperties => ({ opacity: p(d), transform: `translateY(${(1 - p(d)) * 26}px)` });
  return (
    <>
      <div style={{ position: 'absolute', left: 80, top: 330, ...sube(0) }}>
        <Img src={src('toclex-logo.png')} style={{ width: 560, display: 'block' }} />
        <div style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 34, letterSpacing: '0.42em', color: CS.ink, marginTop: 26 }}>{SLOGAN_MAYUS}</div>
      </div>
      <div style={{ position: 'absolute', left: 80, top: 640, width: 920 }}>
        <div style={{ fontFamily: HEAD, fontWeight: 700, fontSize: 106, lineHeight: 0.9, color: CS.ink, whiteSpace: 'nowrap', ...sube(6) }}>LO QUE TE CONSTRUYE,</div>
        <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600, fontSize: 104, lineHeight: 1.1, color: CS.accent, whiteSpace: 'nowrap', ...sube(10) }}>llévalo puesto.</div>
      </div>
      <div style={{ position: 'absolute', left: 80, top: 1010, ...sube(16) }}>
        <div style={{ fontFamily: HEAD, fontWeight: 700, fontSize: 92, color: CS.ink, lineHeight: 1 }}>toclex.com</div>
        <div style={{ display: 'flex', alignItems: 'center', marginTop: 26, fontFamily: HEAD, fontWeight: 600, fontSize: 52, color: CS.ink, letterSpacing: '0.02em' }}>
          <span style={{ display: 'inline-block', width: 26, height: 26, borderRadius: '50%', background: CS.mark, marginRight: 22 }} />
          Pídela por WhatsApp
        </div>
      </div>
      <div style={{ position: 'absolute', left: 80, top: 1270, fontFamily: HEAD, fontWeight: 600, fontSize: 24, letterSpacing: '0.22em', color: CS.ink, whiteSpace: 'nowrap', ...sube(22) }}>CONSTRUCTED SPIRITS · LA PRIMERA COLECCIÓN DE TOCLEX</div>
    </>
  );
};

export const ReelModelos: React.FC<ReelModelosProps> = ({ musica }) => {
  useFuentesCS();
  const T = musica ? T_MUSICA : T_BASE;
  const inicios = musica ? ESPALDAS_MUSICA : ESPALDAS_BASE;
  const fin = (i: number) => (i + 1 < inicios.length ? inicios[i + 1] : T.giro);
  const M = musica ? MEZCLA.conMusica : MEZCLA.sinMusica;
  const cortes = [T.paso, T.ella, ...inicios, T.giro, T.apoyo, T.miran, T.cierre];
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      {/* 1 · Set vacío y acercamiento */}
      <Sequence from={T.set} durationInFrames={T.paso - T.set}>
        <Fondo img="set-9x16.jpg" zoom={[1, 1.18]} dur={75} origin="62% 60%" />
        <Titular linea="¿QUÉ TE" acento="construye a ti?" y={330} size={200} accSize={150} delay={0} dur={8} width={860} />
      </Sequence>

      {/* 2 · La pareja da un paso hacia la cámara (IA desde la foto 04) */}
      <Sequence from={T.paso} durationInFrames={T.ella - T.paso}>
        <Fondo img="paper-9x16.jpg" />
        <Punch en={[0]} fuerza={0.05}>
          <Cuadros dir="cs04-cuadros" de={1} a={73} mover={90} x={96} y={470} w={888} h={1110} />
        </Punch>
        <Titular linea="LO QUE TE CONSTRUYE," y={330} size={130} delay={2} width={860} />
        <Destello en={[0]} fuerza={0.3} />
      </Sequence>

      {/* 3 · Primer plano: ella se acomoda la camiseta y mira (IA desde la foto 03) */}
      <Sequence from={T.ella} durationInFrames={T.espaldas - T.ella}>
        <Fondo img="paper-9x16.jpg" />
        <Punch en={[0]} fuerza={0.05}>
          <Cuadros dir="cs03-cuadros" de={22} a={73} mover={70} x={160} y={470} w={760} h={1110} recorte={{ x: 610, y: 230, w: 674 }} />
        </Punch>
        <Titular acento="llévalo puesto." y={318} accSize={140} delay={2} width={860} />
      </Sequence>

      {/* 4 · Seis espaldas reales, con golpe en cada corte */}
      {ESPALDAS.map((n, i) => (
        <Sequence key={n} from={inicios[i]} durationInFrames={fin(i) - inicios[i]}>
          <Fondo img="paper-9x16.jpg" />
          <Punch en={[0]} fuerza={0.05}>
            <div style={{ position: 'absolute', left: 108, top: 500, width: 864, height: 1080, overflow: 'hidden', boxShadow: '0 18px 50px rgba(0,0,0,.18)' }}>
              <Fondo img={`modelo/${nn(n)}-espalda.jpg`} zoom={[1.08, 1]} dur={fin(i) - inicios[i]} origin="50% 30%" />
            </div>
          </Punch>
          <Sello n={n} x={136} y={528} size={88} delay={1} />
          <Micro texto={NOMBRES[n][0]} y={318} punto size={28} delay={0} />
          <Titular linea={NOMBRES[n][1]} y={362} size={130} delay={0} dur={5} width={860} />
        </Sequence>
      ))}

      {/* 5 · El tramo bueno del clip de la espalda (THE SIGNATURE), en cámara lenta */}
      <Sequence from={T.giro} durationInFrames={T.apoyo - T.giro}>
        <Fondo img="paper-9x16.jpg" />
        <Punch en={[0]} fuerza={0.04}>
          <Cuadros dir="cs01-cuadros" de={1} a={32} mover={T.apoyo - T.giro} x={148} y={600} w={784} h={980} />
        </Punch>
        <Titular linea="12 VIRTUDES" acento="para llevar puestas." y={330} size={140} accSize={104} delay={1} dur={7} width={860} />
      </Sequence>

      {/* 6 · Él sentado en el bloque, ella le pone la mano en el hombro (IA desde la foto 08 MENDED) */}
      <Sequence from={T.apoyo} durationInFrames={T.miran - T.apoyo}>
        <Fondo img="paper-9x16.jpg" />
        <Punch en={[0]} fuerza={0.05}>
          <Cuadros dir="cs08-cuadros" de={14} a={73} mover={80} x={124} y={540} w={832} h={1040} zoom={[1, 1.05]} dur={T.miran - T.apoyo} origin="50% 30%" />
        </Punch>
        <Titular linea="DISEÑO EN LA ESPALDA." acento="Escudo en el pecho." y={310} size={100} accSize={84} delay={2} width={860} />
      </Sequence>

      {/* 7 · Se miran, sonríen y vuelven a la cámara (IA desde la foto 09 KINDRED) */}
      <Sequence from={T.miran} durationInFrames={T.cierre - T.miran}>
        <Fondo img="paper-9x16.jpg" />
        <Punch en={[0]} fuerza={0.05}>
          <Cuadros dir="cs09-cuadros" de={1} a={73} mover={90} x={124} y={540} w={832} h={1040} zoom={[1, 1.04]} dur={T.cierre - T.miran} origin="50% 25%" />
        </Punch>
        <Titular linea="¿CUÁL TE" acento="construye a ti?" y={300} size={124} accSize={100} delay={2} width={860} />
      </Sequence>

      {/* 8 · Cierre: logo, HAZLO TUYO y el llamado a comprar */}
      <Sequence from={T.cierre} durationInFrames={T.fin - T.cierre}>
        <Punch en={[0]} fuerza={0.04}>
          <Fondo img="paper-9x16.jpg" zoom={[1.05, 1]} dur={60} />
        </Punch>
        <CierreModelos />
        <Destello en={[0]} fuerza={0.35} />
      </Sequence>

      {/* Logo fijo en todo el video menos en el cierre (allí va grande) */}
      <Sequence durationInFrames={T.cierre}>
        <LogoFijo />
      </Sequence>

      {/* Sonido: ambiente de estudio, el del clip en las tomas de IA y golpes en los cortes */}
      <Audio src={src('sfx/ambiente-estudio.wav')} volume={(f) => interpolate(f, [0, 12, T.fin - 20, T.fin], [0, M.ambiente, M.ambiente, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })} />
      <Sequence from={T.paso} durationInFrames={T.ella - T.paso} layout="none">
        <Audio src={src('sfx/audio-04-paso.wav')} volume={M.paso} />
      </Sequence>
      <Sequence from={T.ella} durationInFrames={T.espaldas - T.ella} layout="none">
        <Audio src={src('sfx/audio-03-mirada.wav')} volume={M.mirada} trimBefore={22} playbackRate={0.75} />
      </Sequence>
      <Sequence from={T.apoyo} durationInFrames={T.miran - T.apoyo} layout="none">
        <Audio src={src('sfx/audio-08-apoyo.wav')} volume={M.mirada} trimBefore={17} />
      </Sequence>
      <Sequence from={T.miran} durationInFrames={T.cierre - T.miran} layout="none">
        <Audio src={src('sfx/audio-09-miran.wav')} volume={M.mirada} />
      </Sequence>
      {cortes.map((c, i) => (
        <Sonido key={c} en={c} archivo={i >= 2 && i <= 7 ? 'golpe-suave.wav' : 'golpe.wav'} volumen={i >= 2 && i <= 7 ? M.golpeSuave : M.golpe} />
      ))}
      <Sequence from={T.cierre - 16} durationInFrames={24} layout="none">
        <Audio src={src('sfx/whoosh.wav')} volume={M.whoosh} />
      </Sequence>
      {/* Canción propia (solo en la versión con música): entrada de 0,3 s y salida limpia al final de los 24 s */}
      {musica ? (
        <Audio src={staticFile(musica)} volume={(f) => interpolate(f, [0, 9, T.fin - 15, T.fin], [0, M.musica, M.musica, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })} />
      ) : null}
    </AbsoluteFill>
  );
};

/** Portada 4:5 del reel (1080×1350): foto real de la pareja de frente. */
export const PortadaModelos: React.FC = () => {
  useFuentesCS();
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Fondo img="paper-4x5.jpg" />
      <Micro delay={-30} texto="Constructed Spirits · ya salió" y={70} size={20} punto />
      <Titular delay={-30} linea="LO QUE TE CONSTRUYE," acento="llévalo puesto." y={112} size={128} accSize={100} width={860} />
      <div style={{ position: 'absolute', left: 80, top: 390, width: 920, height: 790, overflow: 'hidden', boxShadow: '0 18px 50px rgba(0,0,0,.18)' }}>
        <Img src={src('modelo/03-frente.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'center 22%', display: 'block' }} />
      </div>
      <div style={{ position: 'absolute', right: 80, bottom: 44, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 8 }}>
        <Img src={src('toclex-logo.png')} style={{ height: 48, display: 'block' }} />
        <span style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 17, letterSpacing: '0.34em', marginRight: '-0.34em', color: CS.ink }}>{SLOGAN_MAYUS}</span>
      </div>
      <div style={{ position: 'absolute', left: 80, bottom: 50, fontFamily: HEAD, fontWeight: 700, fontSize: 30, color: CS.ink }}>toclex.com</div>
    </AbsoluteFill>
  );
};
