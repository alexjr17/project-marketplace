/** Reels del plan de campaña de CONSTRUCTED SPIRITS (sin voz; la pista se pone en cada red). */
import React from 'react';
import { AbsoluteFill, Img, Sequence, interpolate, useCurrentFrame } from 'remotion';
import { ArteCapas, CS, Cierre, Cuadros, DISENOS, Fondo, Micro, Panel, Sello, Titular, Ventana, entra, golpe, nn, src, useFuentesCS } from './base';
import { SLOGAN_MAYUS } from './marca';

export const Destello: React.FC<{ en: number[]; color?: string; fuerza?: number }> = ({ en, color = CS.crema, fuerza = 0.45 }) => {
  const f = useCurrentFrame();
  const o = en.reduce((s, t) => s + (f >= t && f < t + 6 ? interpolate(f, [t, t + 1, t + 6], [0, fuerza, 0]) : 0), 0);
  return <AbsoluteFill style={{ background: color, opacity: o, pointerEvents: 'none' }} />;
};

export const Punch: React.FC<{ en: number[]; fuerza?: number; children: React.ReactNode }> = ({ en, fuerza, children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ transform: `scale(${1 + golpe(f, en, fuerza)})` }}>{children}</AbsoluteFill>;
};

const Degradado: React.FC<{ desde?: number }> = ({ desde = 0.5 }) => (
  <AbsoluteFill style={{ background: `linear-gradient(to bottom, rgba(20,20,20,0) ${desde * 100}%, rgba(20,20,20,.95) 72%)` }} />
);

// ============================================================ Reel 1 · Teaser (12 s)
export const ReelTeaser: React.FC = () => {
  useFuentesCS();
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Sequence durationInFrames={60}>
        <Fondo img="set-9x16.jpg" zoom={[1, 1.16]} dur={60} origin="68% 62%" />
      </Sequence>
      <Sequence from={60} durationInFrames={90}>
        <Fondo img="paper-9x16.jpg" />
        <Punch en={[0]} fuerza={0.08}>
          <Ventana img="grieta.jpg" x={40} y={300} w={1000} h={848} zoom={[1.1, 1]} dur={90} origin="40% 50%" />
        </Punch>
        <Titular linea="¿QUÉ TE CONSTRUYE?" y={1215} x={80} size={250} width={860} delay={6} />
        <Destello en={[0]} />
      </Sequence>
      <Sequence from={150} durationInFrames={90}>
        <Panel />
        <ArteCapas n={3} x={90} y={290} w={900} h={1060} inicio={0} />
        <Titular acento="12 virtudes." y={1360} x={90} accSize={190} width={900} delay={50} />
      </Sequence>
      <Sequence from={240} durationInFrames={60}>
        {/* La pareja entra al set desde la sombra (clip de IA ya pagado, cs-04), en silueta oscura */}
        <Panel />
        <Cuadros dir="cs04-cuadros" de={1} a={60} mover={60} x={0} y={180} w={1080} h={1352} sombra={false} filter="brightness(.34) contrast(1.15) saturate(.55)" zoom={[1.04, 1]} dur={60} origin="50% 40%" />
        <AbsoluteFill style={{ background: `linear-gradient(to bottom, ${CS.panel} 0%, rgba(20,20,20,0) 14%, rgba(20,20,20,0) 50%, ${CS.panel} 70%)` }} />
        <Titular linea={'CONSTRUCTED\nSPIRITS'} y={1290} size={150} color={CS.crema} delay={8} dur={14} />
      </Sequence>
      <Sequence from={300} durationInFrames={60}>
        <Punch en={[0, 30]} fuerza={0.05}>
          <Fondo img="set-9x16.jpg" zoom={[1.04, 1]} dur={60} />
        </Punch>
        <Micro texto="Constructed Spirits" y={290} punto />
        <Titular linea="FALTAN 2 DÍAS" y={335} size={160} />
        <Cierre y={500} delay={6} />
        <Destello en={[0, 30]} fuerza={0.35} />
      </Sequence>
    </AbsoluteFill>
  );
};

// ============================================================ Reel 2 · Lanzamiento (25 s)
const ESPALDAS = DISENOS.map((d) => d.n);
const FRENTES = [3, 6, 9, 12];

const HojaContacto: React.FC = () => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 90], [1.3, 0.6], { extrapolateRight: 'clamp', easing: (t) => 1 - Math.pow(1 - t, 2) });
  const W = 300, H = 375, G = 12;
  return (
    <div style={{ position: 'absolute', left: 540 - (3 * W + 2 * G) / 2, top: 1110 - (4 * H + 3 * G) / 2, width: 3 * W + 2 * G, height: 4 * H + 3 * G, transform: `scale(${s})`, transformOrigin: '50% 50%' }}>
      {ESPALDAS.map((n, i) => (
        <Ventana key={n} img={`${nn(n)}-espalda.jpg`} x={(i % 3) * (W + G)} y={Math.floor(i / 3) * (H + G)} w={W} h={H} style={{ boxShadow: 'none' }} />
      ))}
    </div>
  );
};

export const ReelLanzamiento: React.FC = () => {
  useFuentesCS();
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Sequence durationInFrames={60}>
        <Punch en={[0]}>
          <Fondo img="set-9x16.jpg" zoom={[1.06, 1]} dur={60} />
        </Punch>
        <Titular linea="12 VIRTUDES" acento="para llevar puestas." y={290} size={200} accSize={170} />
        <Destello en={[0]} />
      </Sequence>
      <Sequence from={60} durationInFrames={60}>
        <Fondo img="set-9x16.jpg" zoom={[1, 1.04]} dur={60} />
        <Aparece dur={10}><Ventana img="02-frente.jpg" x={40} y={330} w={1000} h={1250} zoom={[1.05, 1]} dur={60} /></Aparece>
        <Micro texto="Constructed Spirits · ya salió" y={272} punto delay={14} color={CS.ink} />
      </Sequence>
      {ESPALDAS.map((n, i) => (
        <Sequence key={n} from={120 + i * 30} durationInFrames={30}>
          <Fondo img="paper-9x16.jpg" />
          <Punch en={[0]} fuerza={0.05}>
            <Ventana img={`${nn(n)}-espalda.jpg`} x={80} y={450} w={920} h={1150} zoom={[1.07, 1]} dur={30} origin="50% 35%" />
          </Punch>
          <Sello n={n} x={112} y={482} size={88} delay={2} />
          <Titular linea={DISENOS[n - 1].palabra} y={272} size={150} delay={0} dur={5} />
        </Sequence>
      ))}
      <Sequence from={480} durationInFrames={120}>
        <Fondo img="paper-9x16.jpg" />
        <Titular linea="DISEÑO EN LA ESPALDA." acento="Escudo en el pecho." y={272} size={100} accSize={84} />
        {FRENTES.map((n, i) => {
          const W = 410, H = 512;
          return (
            <AparecePos key={n} delay={8 + i * 6}>
              <Ventana img={`${nn(n)}-frente.jpg`} x={120 + (i % 2) * (W + 20)} y={530 + Math.floor(i / 2) * (H + 20)} w={W} h={H} zoom={[1.06, 1]} dur={120} />
            </AparecePos>
          );
        })}
      </Sequence>
      <Sequence from={600} durationInFrames={90}>
        <Fondo img="paper-9x16.jpg" />
        <HojaContacto />
        <Titular linea={'CONSTRUCTED\nSPIRITS'} acento="la primera colección de TOCLEX." y={262} size={130} accSize={66} delay={52} />
      </Sequence>
      <Sequence from={690} durationInFrames={60}>
        <Punch en={[0]}>
          <Fondo img="set-9x16.jpg" zoom={[1.04, 1]} dur={60} />
        </Punch>
        <Titular linea="¿CUÁL TE" acento="construye a ti?" y={285} size={170} accSize={140} />
        <Cierre y={640} delay={8} />
        <Destello en={[0]} fuerza={0.3} />
      </Sequence>
    </AbsoluteFill>
  );
};

const Aparece: React.FC<{ dur: number; children: React.ReactNode }> = ({ dur, children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ opacity: entra(f, 0, dur) }}>{children}</AbsoluteFill>;
};
const AparecePos: React.FC<{ delay: number; children: React.ReactNode }> = ({ delay, children }) => {
  const f = useCurrentFrame();
  const p = entra(f, delay, 10);
  return <AbsoluteFill style={{ opacity: p, transform: `translateY(${(1 - p) * 40}px)` }}>{children}</AbsoluteFill>;
};

// ============================================================ Reel 3 · ¿Cuál te toca? (20 s)
/** Cambios de la ruleta: empiezan cada 2 cuadros y se van frenando hasta caer en `final`. */
const ruleta = (total: number, final: number) => {
  const cambios: number[] = [];
  let t = 0, g = 2;
  while (t + g < total) { t += g; cambios.push(Math.round(t)); g *= 1.085; }
  const k = cambios.length;
  const inicio = (((final - 1 - k) % 12) + 12) % 12;
  return { cambios, inicio };
};

export const ReelCualTeToca: React.FC<{ final?: number }> = ({ final = 9 }) => {
  useFuentesCS();
  const f = useCurrentFrame();
  const { cambios, inicio } = ruleta(355, final);
  const local = f - 60;
  const pasados = cambios.filter((c) => c <= local).length;
  const idx = ((inicio + pasados) % 12) + 1;
  const ultimo = cambios.filter((c) => c <= local).pop() ?? 0;
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Sequence durationInFrames={60}>
        <Punch en={[0]}>
          <Fondo img="set-9x16.jpg" zoom={[1.06, 1]} dur={60} />
        </Punch>
        <Titular linea={'¿CUÁL\nTE TOCA?'} y={290} size={240} />
        <Destello en={[0]} />
      </Sequence>
      <Sequence from={60} durationInFrames={450}>
        <Fondo img="paper-9x16.jpg" />
        <AbsoluteFill style={{ transform: `scale(${1 + golpe(local, [ultimo], local < 300 ? 0.015 : 0.03)})` }}>
          <Ventana img={`${nn(idx)}-lamina.jpg`} x={120} y={510} w={840} h={1050} style={local >= 360 ? { outline: `8px solid ${CS.mark}`, outlineOffset: 6 } : undefined} />
          <Sello n={idx} x={148} y={538} size={86} />
        </AbsoluteFill>
        <Sequence durationInFrames={360}>
          <Titular linea="PAUSA" acento="la pantalla." y={268} size={130} accSize={100} />
        </Sequence>
        <Sequence from={360} durationInFrames={90}>
          <Titular linea="LA QUE TE TOCÓ" acento="dice algo de ti." y={262} size={108} accSize={84} />
        </Sequence>
      </Sequence>
      <Sequence from={510} durationInFrames={90}>
        <Punch en={[0]}>
          <Fondo img="set-9x16.jpg" zoom={[1.04, 1]} dur={90} />
        </Punch>
        <Titular linea="COMENTA" acento="el número." y={285} size={170} accSize={140} />
        <Cierre y={640} delay={8} />
      </Sequence>
    </AbsoluteFill>
  );
};

// ============================================================ Reel 4 · Una virtud (12 s, x12)
export const ReelVirtud: React.FC<{ n?: number }> = ({ n = 8 }) => {
  useFuentesCS();
  const d = DISENOS[n - 1];
  return (
    <AbsoluteFill style={{ background: CS.panel }}>
      <Sequence durationInFrames={60}>
        <Panel />
        <div style={{ position: 'absolute', left: 0, top: 210, width: 1080, height: 1070, overflow: 'hidden' }}>
          {n === 1 ? (
            // THE SIGNATURE abre con la pareja de espaldas girando (clip de IA ya pagado, cs-01; solo el tramo sin deformar)
            <Cuadros dir="cs01-cuadros" de={1} a={32} mover={60} x={0} y={0} w={1080} h={1070} recorte={{ x: 0, y: 200, w: 1284 }} sombra={false} zoom={[1, 1.04]} dur={60} origin="50% 40%" />
          ) : (
            <Fondo img={`${nn(n)}-detalle.jpg`} zoom={[1.04, 1.07]} dur={60} origin="50% 40%" pos="center 22%" />
          )}
          <AbsoluteFill style={{ background: `linear-gradient(to bottom, ${CS.panel} 0%, rgba(20,20,20,0) 9%, rgba(20,20,20,0) 72%, ${CS.panel} 100%)` }} />
        </div>
        <Titular linea={d.gancho} acento={d.acento} y={1300} size={120} accSize={100} color={CS.crema} delay={4} />
      </Sequence>
      <Sequence from={60} durationInFrames={120}>
        <Panel />
        <Micro texto="Constructed Spirits" y={280} color={CS.crema} punto />
        <ArteCapas n={n} x={90} y={350} w={900} h={1000} inicio={2} />
        <Titular linea={d.nombre} y={1400} size={140} color={CS.crema} delay={62} />
      </Sequence>
      <Sequence from={180} durationInFrames={90}>
        <Fondo img="paper-9x16.jpg" />
        <Micro texto={d.frase[0]} y={290} size={36} spacing={0.1} />
        <Micro texto={d.frase[1]} y={340} size={36} spacing={0.1} delay={3} />
        <Ventana img={`${nn(n)}-espalda.jpg`} x={100} y={480} w={880} h={1100} zoom={[1.14, 1]} dur={90} origin="50% 35%" />
      </Sequence>
      <Sequence from={270} durationInFrames={30}>
        <Fondo img="paper-9x16.jpg" />
        <Ventana img={`${nn(n)}-frente.jpg`} x={100} y={480} w={880} h={1100} zoom={[1, 1.04]} dur={30} />
        <Titular linea="ESCUDO" acento="en el pecho." y={268} size={110} accSize={86} dur={6} />
      </Sequence>
      <Sequence from={300} durationInFrames={60}>
        <Fondo img="paper-9x16.jpg" />
        <Ventana img={`${nn(n)}-lamina.jpg`} x={170} y={270} w={740} h={925} zoom={[1.03, 1]} dur={60} />
        <Cierre y={1250} ancho={400} x={170} delay={6} />
      </Sequence>
    </AbsoluteFill>
  );
};

// ============================================================ Portadas 4:5 (1080x1350)
export const PortadaCS: React.FC<{ reel?: number; n?: number }> = ({ reel = 1, n = 8 }) => {
  useFuentesCS();
  if (reel === 1) {
    return (
      <AbsoluteFill style={{ background: CS.panel }}>
        <ArteCapas n={3} x={160} y={60} w={760} h={860} quieto />
        <Titular delay={-30} linea="12 VIRTUDES" acento="para llevar puestas." y={930} size={150} accSize={120} color={CS.crema} />
        <Micro delay={-30} texto="Faltan 2 días" y={1262} color={CS.crema} punto size={20} />
        <LogoEsquina claro />
      </AbsoluteFill>
    );
  }
  if (reel === 2) {
    return (
      <AbsoluteFill style={{ background: CS.paper }}>
        <Fondo img="paper-4x5.jpg" />
        <Micro delay={-30} texto="Constructed Spirits · ya salió" y={70} size={18} punto />
        <Titular delay={-30} linea="LO QUE TE CONSTRUYE," acento="llévalo puesto." y={110} size={140} accSize={104} />
        <Ventana img="02-frente.jpg" x={80} y={440} w={920} h={760} pos="center 38%" />
        <Micro delay={-30} texto="La primera colección de TOCLEX" y={1262} size={18} />
        <LogoEsquina />
      </AbsoluteFill>
    );
  }
  if (reel === 3) {
    const W = 212, H = 265, G = 16;
    return (
      <AbsoluteFill style={{ background: CS.paper }}>
        <Fondo img="paper-4x5.jpg" />
        <Titular delay={-30} linea="¿CUÁL TE TOCA?" y={70} size={160} />
        {DISENOS.map((d, i) => (
          <Ventana key={d.n} img={`${nn(d.n)}-lamina.jpg`} x={80 + (i % 4) * (W + G) + 4} y={250 + Math.floor(i / 4) * (H + G)} w={W} h={H} />
        ))}
        <Micro delay={-30} texto="Pausa y comenta el número" y={1262} size={20} punto />
        <LogoEsquina />
      </AbsoluteFill>
    );
  }
  const d = DISENOS[n - 1];
  return (
    <AbsoluteFill style={{ background: CS.panel }}>
      <ArteCapas n={n} x={140} y={60} w={800} h={880} quieto />
      <Titular delay={-30} linea={d.gancho} acento={d.acento} y={960} size={120} accSize={100} color={CS.crema} />
      <Micro delay={-30} texto={d.nombre} y={1262} color={CS.crema} punto size={20} />
      <LogoEsquina claro />
    </AbsoluteFill>
  );
};

const LogoEsquina: React.FC<{ claro?: boolean }> = ({ claro }) => (
  <div style={{ position: 'absolute', right: 80, bottom: 70, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 10 }}>
    <Img src={src(claro ? 'toclex-logo-light.png' : 'toclex-logo.png')} style={{ height: 36, display: 'block' }} />
    <span style={{ fontFamily: '"Barlow Condensed"', fontWeight: 600, fontSize: 15, letterSpacing: '0.34em', marginRight: '-0.34em', color: claro ? CS.crema : CS.ink }}>{SLOGAN_MAYUS}</span>
  </div>
);
