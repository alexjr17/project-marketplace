/**
 * Reel 2 · Lanzamiento de NO GRAVITY, versión con modelos en movimiento (Paso 8).
 * El mismo lenguaje de NG (escenas que suben enteras, órbita violeta, arte exacto que se escapa, prenda grande)
 * con 3 clips de 3 s de Kling 3 Pro hechos desde las fotos reales de Samuel y Sara:
 *  A · la portada: Sara flota en el aire sobre Samuel (la espalda LET IT FLOAT lleva pegado el estampado real
 *      en cada cuadro, nunca el de la IA);
 *  B · FROM HERE: Sara salta del pedestal y no vuelve a caer;
 *  C · SPACE SIESTA: la luna se despega del piso bajo la mano de Samuel.
 * Las espaldas y los pechos de cerca siguen saliendo de las fotos reales. La IA no escribe texto ni el logo.
 * Clips crudos y cuadros en public/ng/ia (nunca en web/public).
 */
import React from 'react';
import { AbsoluteFill, Easing, Img, Sequence, interpolate, useCurrentFrame } from 'remotion';
import {
  Ambiente, Cierre, DISENOS_NG, EspaldaCerca, Escapan, Escena, Ingravido, LogoFijo, NG, Noche, NumeroOrbita, Orbita, Set, Soplos,
  TarjetaPrenda, entra, flota, src, useFuentesNG, HEAD, Micro,
} from './base';
import { Abanico, CAMBIO, DESTINOS_FUERA, Objeto, PLANETA_FUERA, Pecho } from './Reels';
import { SLOGAN_MAYUS } from '../marca';

// ---------------------------------------------------------------- clips de IA (cuadros sueltos, 1288x1608 a 24 fps)
const IW = 1288, IH = 1608;
/** Cuadro del clip que toca en el cuadro `f` del reel (30 fps); `vel` 1 = tiempo real. Sin mezclar cuadros. */
const cuadroClip = (f: number, de: number, a: number, vel = 1) => Math.min(a, Math.max(de, Math.round(de + (f * 24 * vel) / 30)));
const k3 = (i: number) => String(i).padStart(3, '0');

/**
 * El clip a todo el ancho, bajado `bajar` px para dejar arriba aire de papel donde va el texto;
 * se funde con el papel por arriba (solo fondo del set) y la cámara se acerca despacio.
 */
const ClipFlotante: React.FC<{ dir: string; de: number; a: number; vel?: number; bajar: number; fundido?: number; zoom?: [number, number]; origin?: string; dur: number; sube?: number; children?: React.ReactNode }> = ({ dir, de, a, vel = 1, bajar, fundido = 200, zoom = [1, 1.06], origin = '50% 40%', dur, sube = 0.25, children }) => {
  const f = useCurrentFrame();
  const i = cuadroClip(f, de, a, vel);
  const s = interpolate(f, [0, dur], zoom, { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin) });
  const H = (1080 * IH) / IW;
  const mask = `linear-gradient(to bottom, transparent 0px, black ${fundido}px)`;
  return (
    <AbsoluteFill style={{ background: `linear-gradient(to bottom, ${NG.paper} 0px, #b59c80 ${bajar + 140}px, #cdbaa2 1700px)`, overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: 0, top: bajar - f * sube, width: 1080, height: H, WebkitMaskImage: mask, maskImage: mask }}>
        <div style={{ position: 'absolute', inset: 0, transform: `scale(${s})`, transformOrigin: origin }}>
          <Img src={src(`ia/${dir}/${k3(i)}.jpg`)} style={{ width: '100%', height: '100%', display: 'block' }} />
          {children}
        </div>
      </div>
    </AbsoluteFill>
  );
};
/** Px del clip -> px del cuadro dentro de ClipFlotante (antes del zoom). */
const KX = 1080 / IW;

/** Sigue un punto del clip (keyframes en cuadros del clip) y lo devuelve en px de pantalla dentro del clip. */
const sigue = (i: number, ks: number[], vs: number[]) => interpolate(i, ks, vs, { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) * KX;

/** B · la órbita le da la vuelta a la cintura de Sara mientras sube (solo el arco de adelante: nunca la cruza por encima). */
const OrbitaSara: React.FC<{ de: number; a: number; vel?: number }> = ({ de, a, vel = 1 }) => {
  const f = useCurrentFrame();
  const i = cuadroClip(f, de, a, vel);
  const cy = sigue(i, [1, 13, 19, 25, 31, 37, 73], [705, 698, 680, 644, 609, 598, 591]);
  return <Orbita cx={519 * KX} cy={cy} rx={300} ry={52} tilt={-7} delay={4} vel={0.05} fase={0.6} mitad="adelante" />;
};
/** C · la órbita rodea la luna mientras se despega del piso. */
const OrbitaLuna: React.FC<{ de: number; a: number; vel?: number }> = ({ de, a, vel = 1 }) => {
  const f = useCurrentFrame();
  const i = cuadroClip(f, de, a, vel);
  const cy = sigue(i, [1, 17, 37, 57, 73], [1113, 1105, 984, 883, 907]);
  return (
    <>
      <Orbita cx={335 * KX} cy={cy} rx={195} ry={36} tilt={-10} delay={8} vel={0.045} fase={2.2} mitad="adelante" />
    </>
  );
};

// ---------------------------------------------------------------- las 12 espaldas (como en la versión 01, a 0,8 s cada una)
const PASO = 24, CW = 780, CH = 975;
const Constelacion: React.FC = () => {
  const f = useCurrentFrame();
  const actual = Math.max(0, Math.min(11, Math.floor((f + 8) / PASO)));
  return (
    <AbsoluteFill>
      {/* Lo que se escapa nace detrás de la prenda y sale por sus bordes: nunca pasa por encima del estampado */}
      {DISENOS_NG.map((d, k) => (k < actual - 1 || k > actual ? null : (
        <Sequence key={'e' + d.n} from={k * PASO + 5} layout="none">
          <Escapan n={d.n} ox={240} oy={620} ow={600} oh={700} paso={3} max={4} escala={0.85} destinos={DESTINOS_FUERA} />
        </Sequence>
      )))}
      {DISENOS_NG.map((d, k) => {
        if (k < actual - 1 || k > actual) return null;
        const r = entra(f, k * PASO - 10, 16);
        const tapada = entra(f, (k + 1) * PASO - 10, 16);
        const y = 1000 + (1 - r) * 1500 - tapada * 40;
        const rot = (k % 2 ? 2.5 : -2.5) * (1 - 0.4 * r) + Math.sin(f / 40 + k) * 0.6;
        const cx = 540 + (k % 2 ? 24 : -24);
        return (
          <div key={d.n} style={{ position: 'absolute', left: cx - CW / 2, top: y - CH / 2 + flota(f, 7, 90, k), width: CW, height: CH, transform: `scale(${1 - tapada * 0.05}) rotate(${rot}deg)`, filter: 'drop-shadow(0 30px 40px rgba(35,28,24,.3))' }}>
            <TarjetaPrenda n={d.n} w={CW} planeta={false} />
          </div>
        );
      })}
      {DISENOS_NG.map((d, k) => {
        // la palabra cambia en el cuadro en que la prenda nueva ya tapa más de la mitad de la anterior
        const a = Math.max(0, k * PASO - CAMBIO + 1);
        const sig = (k + 1) * PASO - CAMBIO + 1;
        if (f < a || (k < 11 && f >= sig)) return null;
        const sale = k === 11 ? 0 : interpolate(f, [sig - 4, sig], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.quad) });
        return (
          <AbsoluteFill key={d.n} style={{ opacity: sale < 0.6 ? 1 : (1 - sale) / 0.4, transform: `translateY(${-sale * 160}px)` }}>
            <Sequence from={a} layout="none"><Ingravido linea={d.palabra} y={372} size={92} delay={0} /></Sequence>
            <Sequence from={a} layout="none"><NumeroOrbita n={d.n} x={540} y={1540} delay={2} size={44} /></Sequence>
          </AbsoluteFill>
        );
      })}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- el reel
export const T2M = { hero: 0, objetos: 76, planeta: 128, despegue: 172, espaldas: 232, luna: 520, frentes: 574, colores: 624, cierre: 678, fin: 750 };
const T = T2M;

export const NgLanzamientoModelos: React.FC = () => {
  useFuentesNG();
  return (
    <AbsoluteFill style={{ background: NG.paper }}>
      {/* 0–2,5 s · A: la portada en movimiento. Sara flota sobre Samuel y los objetos de LET IT FLOAT se escapan de su espalda */}
      <Escena from={T.hero} dur={T.objetos - T.hero} primera fondo={
        <ClipFlotante dir="nga-parche" de={1} a={73} vel={0.95} bajar={560} zoom={[1, 1.2]} origin="42% 44%" dur={T.objetos + 16} />
      }>
        <Orbita cx={540} cy={464} rx={480} ry={66} tilt={-5} delay={10} vel={0.03} mitad="atras" />
        <Ingravido linea="NO GRAVITY" acento="ya disponible." y={380} size={108} accSize={100} delay={0} sale={T.objetos - T.hero} />
        <Orbita cx={540} cy={464} rx={480} ry={66} tilt={-5} delay={10} vel={0.03} mitad="adelante" />
        {/* nacen en el borde de la espalda (no encima del estampado) y se van hacia afuera */}
        <Escapan n={1} ox={585} oy={1010} ow={40} oh={120} desde={26} paso={5} max={3} escala={0.8} destinos={[[880, 1000], [950, 1380], [800, 1560]]} />
      </Escena>
      {/* Lo de todos los días, suelto en el aire */}
      <Escena from={T.objetos} dur={T.planeta - T.objetos} fondo={<Noche />}>
        <Ingravido linea={'LO DE TODOS\nLOS DÍAS…'} y={370} size={112} color={NG.crema} delay={2} sale={T.planeta - T.objetos - 2} />
        <Objeto n={10} caja={[10, 48, 88, 82]} x={40} y={650} w={600} h={420} delay={4} rot={-5} fase={0} />
        <Objeto n={2} caja={[25, 0, 70, 52]} x={560} y={630} w={460} h={420} delay={8} rot={6} fase={1.5} pendulo mece={3} />
        <Objeto n={3} caja={[36, 0, 66, 50]} x={120} y={1010} w={330} h={560} delay={11} rot={8} fase={2.4} />
        <Objeto n={7} caja={[70, 0, 100, 32]} x={540} y={1060} w={470} h={480} delay={14} rot={-8} fase={3.1} />
      </Escena>
      {/* …de otro planeta: la espalda real de FROM HERE (el cohete) */}
      <Escena from={T.planeta} dur={T.despegue - T.planeta} fondo={<EspaldaCerca n={3} dur={56} delay={0} zoom={[1.6, 2.2]} bajar={400} />}>
        <Escapan n={3} ox={330} oy={860} ow={380} oh={40} desde={8} paso={4} max={4} destinos={PLANETA_FUERA} />
        <Ingravido acento="…de otro planeta." y={320} accSize={136} delay={4} sale={T.despegue - T.planeta - 2} />
      </Escena>
      {/* B · FROM HERE de frente: Sara salta y no vuelve a caer */}
      <Escena from={T.despegue} dur={T.espaldas - T.despegue} fondo={
        <ClipFlotante dir="ngb-cuadros" de={1} a={73} vel={0.95} bajar={500} fundido={70} zoom={[1.02, 1.1]} origin="45% 30%" dur={T.espaldas - T.despegue + 16} sube={0.2}>
          <OrbitaSara de={1} a={73} vel={0.95} />
        </ClipFlotante>
      }>
        <Ingravido linea="DE AQUÍ" acento="para el mundo." y={300} size={112} accSize={104} delay={4} sale={T.espaldas - T.despegue - 2} />
      </Escena>
      <Escena from={T.espaldas} dur={T.luna - T.espaldas} deriva={0} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.08, 1.08]} dur={T.luna - T.espaldas + 16} sube={60} />}>
        <Constelacion />
      </Escena>
      {/* C · SPACE SIESTA de frente: la luna se despega del piso bajo la mano de Samuel */}
      <Escena from={T.luna} dur={T.frentes - T.luna} fondo={
        <ClipFlotante dir="ngc-cuadros" de={1} a={58} vel={1} bajar={440} fundido={120} zoom={[1.04, 1.12]} origin="40% 45%" dur={T.frentes - T.luna + 16} sube={0.2}>
          <OrbitaLuna de={1} a={58} />
        </ClipFlotante>
      }>
        <Ingravido linea="ESCUDO" acento="en el pecho." y={360} size={112} accSize={104} delay={2} sale={T.frentes - T.luna - 2} />
      </Escena>
      {/* El pecho de cerca (foto real) y el escudo en su planeta: primero la luna de SPACE SIESTA */}
      <Escena from={T.frentes} dur={T.colores - T.frentes} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.08, 1.1]} dur={66} />}>
        {[2, 12].map((n, i) => (
          <Sequence key={n} from={i * 24} durationInFrames={i === 1 ? undefined : 44} layout="none">
            <Pecho n={n} x={130} y={400} w={760} rot={[1.5, -1][i]} />
          </Sequence>
        ))}
      </Escena>
      <Escena from={T.colores} dur={T.cierre - T.colores} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.1, 1.12]} dur={70} />}>
        <Ingravido linea="EN NEGRO" acento="y tres colores más." y={360} size={96} accSize={90} delay={2} sale={T.cierre - T.colores - 2} />
        <Abanico items={[[10, 'beige'], [7, 'vinotinto'], [2, 'verde-militar'], [6, 'gris-oxford']]} y={620} w={600} paso={150} />
      </Escena>
      <Escena from={T.cierre} dur={T.fin - T.cierre} ultima fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.02, 1.04]} dur={72} />}>
        <Ingravido linea="¿CUÁL ES" acento="la tuya?" y={390} size={140} accSize={150} delay={2} suelto={0.5} />
        <Cierre y={800} delay={8} llamado="o pídela por WhatsApp." />
      </Escena>
      <LogoFijo abajo tramos={[[0, T.objetos, false], [T.objetos, T.despegue, true], [T.despegue, T.cierre, false]]} />
      <Ambiente dur={T.fin} />
      <Soplos en={[T.objetos, T.planeta, T.despegue, T.espaldas, T.luna, T.frentes, T.colores, T.cierre]} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- portada 4:5: Sara despega (clip B) con su órbita
export const NgPortadaModelos: React.FC = () => {
  useFuentesNG();
  // El cuadro final de B (Sara suspendida, los dos escudos de FROM HERE a la vista) en la tarjeta suspendida de NG;
  // la órbita pasa por las rodillas de Sara y debajo del ruedo de Samuel: no cruza ningún escudo.
  const X = 90, Y = 280, W = 900, Hc = 860, k = W / IW, corte = 40;
  return (
    <AbsoluteFill style={{ background: NG.paper }}>
      <Img src={src('set-vacio-4x5.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
      <Sequence from={-400} layout="none">
        <div style={{ position: 'absolute', left: X, top: Y, width: W, height: Hc, transform: 'rotate(-1.5deg)', boxShadow: '0 30px 60px rgba(35,28,24,.25)', overflow: 'hidden' }}>
          <Img src={src('ia/ngb-cuadros/073.jpg')} style={{ position: 'absolute', left: 0, top: -corte, width: W, height: IH * k, maxWidth: 'none', display: 'block' }} />
        </div>
        <Orbita cx={540} cy={945} rx={505} ry={74} tilt={-6} fase={0.55} mitad="adelante" />
        <Ingravido quieto linea="LO DE TODOS LOS DÍAS," acento="de otro planeta." y={46} size={110} accSize={104} ancho={900} />
        <Micro quieto texto="No Gravity · Ya disponible" y={1172} orbita size={22} ancho={620} />
      </Sequence>
      <div style={{ position: 'absolute', right: 76, bottom: 56, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 10 }}>
        <Img src={src('toclex-logo.png')} style={{ height: 44, display: 'block' }} />
        <span style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 14, letterSpacing: '0.3em', marginRight: '-0.3em', color: NG.ink }}>{SLOGAN_MAYUS}</span>
      </div>
    </AbsoluteFill>
  );
};
