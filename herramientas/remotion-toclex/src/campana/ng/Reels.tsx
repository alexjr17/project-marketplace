/**
 * Reels de NO GRAVITY (COLLECTION 02), con lenguaje propio: lo de todos los días sin gravedad.
 * Las escenas suben enteras (sin fundidos), los objetos del arte se despegan del estampado y flotan,
 * la órbita violeta barre el cuadro y las letras se despegan del renglón. La prenda o el arte ocupan
 * la mayor parte del ancho. Sin voz y sin IA: fotos reales de Samuel y Sara, arte aprobado exacto y camisetas de color.
 * Guiones base: recursos/colecciones/no-gravity/campana/TEXTOS-Y-GUIONES.md §6.
 * Reel 1 (antes de D0) y Reel 3 por defecto no prometen compra; Reel 2 es para el día D; Reel 4 es plantilla x12.
 */
import React from 'react';
import { AbsoluteFill, Easing, Img, Sequence, interpolate, useCurrentFrame } from 'remotion';
import {
  Ambiente, Arte, Cierre, COMPLETA, DISENOS_NG, Despegue, Enfoque, ENFOQUE_COLOR, ENFOQUE_F, EscudoPlaneta, EspaldaCerca, Escapan, Escena,
  ELEMENTOS, HD, HEAD, Ingravido, LogoFijo, Micro, NG, Noche, NumeroOrbita, Orbita, Set, Soplos, Suspendido, TarjetaPrenda,
  cierra, entra, flota, nn, nombreColor, src, useFuentesNG, Caja,
} from './base';
import { SLOGAN_MAYUS } from '../marca';

const D = (n: number) => DISENOS_NG[n - 1];

/** Objeto del arte (recorte exacto sobre la noche) que entra flotando a su sitio. */
export const Objeto: React.FC<{ n: number; caja: Caja; x: number; y: number; w: number; h: number; delay?: number; rot?: number; fase?: number; amp?: number; pendulo?: boolean; mece?: number; cajaFin?: Caja; dur?: number }> = ({ n, caja, x, y, w, h, delay = 0, rot = 0, fase = 0, amp = 9, pendulo, mece, cajaFin, dur = 70 }) => (
  <Suspendido x={x} y={y} w={w} h={h} delay={delay} rot={rot} fase={fase} amp={amp} pendulo={pendulo} mece={mece}>
    <Arte d={D(n)} cajas={cajaFin ? [caja, cajaFin] : [caja]} tiempos={[delay + 6, delay + dur]} w={w} h={h} exacto />
  </Suspendido>
);

/** Frente: el pecho de cerca (foto real) y el escudo en su planeta, unidos por la órbita. Sin rótulos. */
export const Pecho: React.FC<{ n: number; x: number; y: number; w: number; delay?: number; rot?: number }> = ({ n, x, y, w, delay = 0, rot = -1.5 }) => {
  const h = w * 1.25;
  const [fx, fy, z] = ENFOQUE_F[n];
  return (
    <>
      {/* la órbita pasa por detrás de la foto y por delante solo a la altura de la cadera: nunca cruza la cara ni el escudo */}
      <Orbita cx={x + w * 0.5} cy={y + h * 0.8} rx={w * 0.64} ry={w * 0.13} tilt={-6} delay={delay + 14} vel={0.04} fase={0.3} opacidad={0.85} mitad="atras" satelite={false} />
      <Suspendido x={x} y={y} w={w} h={h} delay={delay} desde={500} rot={rot} sombra amp={5}>
        <Enfoque img={`foto/${nn(n)}-hd-frente.jpg`} {...HD} W={w} H={h} fx={fx} fy={fy} zoom={[z * 0.75, z]} dur={34} delay={delay} />
      </Suspendido>
      <Orbita cx={x + w * 0.5} cy={y + h * 0.8} rx={w * 0.64} ry={w * 0.13} tilt={-6} delay={delay + 14} vel={0.04} fase={0.3} opacidad={0.85} mitad="adelante" />
      <EscudoPlaneta n={n} x={x + w * 0.84} y={y + h * 0.8} d={w * 0.42} delay={delay + 12} />
    </>
  );
};

/** Camisetas de color: suben una tras otra y quedan abiertas en abanico, la prenda llenando su tarjeta. */
export const Abanico: React.FC<{ items: [number, string][]; y: number; w: number; paso: number; delay?: number }> = ({ items, y, w, paso, delay = 4 }) => {
  const h = w * 1.25;
  const m = (items.length - 1) / 2;
  const orden = items.map((it, i) => ({ it, i })).sort((a, b) => Math.abs(b.i - m) - Math.abs(a.i - m));
  return (
    <>
      {orden.map(({ it: [n, c], i }) => (
        <Suspendido key={n + c} x={540 + (i - m) * paso - w / 2} y={y + Math.abs(i - m) * 50} w={w} h={h} rot={(i - m) * (items.length > 3 ? 4.5 : 6)} delay={delay + i * 4} fase={i * 1.7} sombra amp={10} desde={640}>
          <Enfoque img={`color/${nn(n)}-${c}-espalda.jpg`} iw={1000} ih={1250} W={w} H={h} fx={ENFOQUE_COLOR[0]} fy={ENFOQUE_COLOR[1]} zoom={[ENFOQUE_COLOR[2], ENFOQUE_COLOR[2]]} />
        </Suspendido>
      ))}
    </>
  );
};

// ============================================================ Reel 1 · Teaser (12 s) · D-5
export const NgTeaser: React.FC = () => {
  useFuentesNG();
  return (
    <AbsoluteFill style={{ background: NG.panel }}>
      {/* 0–2,4 s: el pocillo entra flotando y su vapor sube hasta volverse galaxia (producto desde el cuadro 0) */}
      <Escena from={0} dur={72} primera fondo={<Noche />}>
        <Objeto n={10} caja={[14, 37, 86, 80]} cajaFin={[5, 0, 95, 54]} x={60} y={560} w={960} h={880} delay={-14} dur={74} />
        <Escapan n={10} ox={60} oy={700} ow={960} oh={600} desde={22} paso={4} max={5} />
        <Sequence durationInFrames={38}>
          <Ingravido linea={'LO DE TODOS\nLOS DÍAS…'} y={380} size={112} color={NG.crema} delay={-8} sale={29} />
        </Sequence>
        <Sequence from={38}>
          <Ingravido linea="EL TINTO." y={380} size={130} color={NG.crema} delay={0} sale={72 - 38 - 2} />
        </Sequence>
      </Escena>
      <Escena from={72} dur={60} fondo={<Noche />}>
        <Objeto n={2} caja={D(2).caja} cajaFin={cierra(D(2).caja, 0.94)} x={60} y={560} w={960} h={880} pendulo mece={2.6} amp={5} />
        <Escapan n={2} ox={160} oy={700} ow={760} oh={600} desde={16} paso={5} />
        <Ingravido linea="LA SIESTA." y={380} size={130} color={NG.crema} delay={4} sale={58} />
      </Escena>
      <Escena from={132} dur={60} fondo={<Noche />}>
        <Objeto n={7} caja={[0, 27, 86.2, 86]} cajaFin={cierra([0, 27, 86.2, 86], 0.94)} x={40} y={760} w={960} h={720} rot={-2} dur={70} />
        <Objeto n={7} caja={[70, 0, 100, 32]} x={600} y={500} w={380} h={380} delay={12} rot={-10} amp={14} />
        <Escapan n={7} ox={100} oy={900} ow={800} oh={500} desde={18} paso={5} max={4} destinos={[[180, 700], [880, 1380], [170, 1500], [540, 640]]} />
        <Ingravido linea="EL FÚTBOL." y={380} size={130} color={NG.crema} delay={4} sale={58} />
      </Escena>
      <Escena from={192} dur={90} fondo={<EspaldaCerca n={3} dur={84} delay={6} bajar={400} />}>
        <Escapan n={3} ox={330} oy={860} ow={380} oh={40} desde={26} paso={4} max={4} destinos={PLANETA_FUERA} />
        <Ingravido acento="…de otro planeta." y={320} accSize={150} delay={8} sale={88} />
      </Escena>
      <Escena from={282} dur={78} ultima fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.02, 1.04]} dur={78} />}>
        <Micro texto="No Gravity" y={420} orbita size={28} delay={4} />
        <Ingravido linea="FALTAN" acento="2 días." y={480} size={150} accSize={150} delay={6} suelto={0.5} />
        <Cierre y={900} delay={12} web={false} llamado="Activa las notificaciones." />
      </Escena>
      <LogoFijo abajo tramos={[[0, 192, true], [192, 282, true]]} />
      <Ambiente dur={360} />
      <Soplos en={[72, 132, 192, 282]} />
    </AbsoluteFill>
  );
};

// ============================================================ Reel 2 · Lanzamiento (25 s) · D0
const T2 = { hero: 0, objetos: 62, espaldas: 122, planeta: 482, frentes: 532, colores: 612, cierre: 672, fin: 750 };

const Hero: React.FC = () => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 78], [1, 1.2], { easing: Easing.inOut(Easing.sin) });
  const mask = 'linear-gradient(to bottom, transparent 0px, black 200px)';
  return (
    <AbsoluteFill style={{ background: `linear-gradient(to bottom, ${NG.paper} 0px, #b59c80 700px, #cdbaa2 1700px)`, overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: 0, top: 560 - f * 0.25, width: 1080, height: 1350, WebkitMaskImage: mask, maskImage: mask }}>
        <Img src={src('hero-4x5.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${s})`, transformOrigin: '42% 44%', display: 'block' }} />
      </div>
    </AbsoluteFill>
  );
};

/**
 * Las 12 espaldas en una constelación: cada foto flota ladeada y la cámara baja (las fotos suben),
 * se queda un momento en cada una (la cámara ya cerca del estampado) mientras su palabra se despega del renglón.
 */
const PASO = 30, CW = 780, CH = 975;
/** Cuadros antes del paso en que cambia la palabra: ahí la prenda nueva ya cubre más de la mitad de la anterior. */
export const CAMBIO = 6;
/** Sitios de lo que se escapa durante las 12 espaldas: a los lados de la prenda, por fuera del estampado y de los textos. */
/** «…de otro planeta.»: los elementos salen por el borde de arriba del estampado y quedan alrededor de la cabeza, nunca sobre el cohete. */
export const PLANETA_FUERA: [number, number][] = [[120, 600], [960, 620], [110, 860], [700, 560]];
export const DESTINOS_FUERA: [number, number][] = [[105, 700], [975, 820], [100, 1320], [980, 1430]];
/** Las 12 espaldas suben una tras otra desde abajo y cada una se posa sobre la anterior (nunca se transparentan). */
const Constelacion: React.FC = () => {
  const f = useCurrentFrame();
  const actual = Math.max(0, Math.min(11, Math.floor((f + 8) / PASO)));
  return (
    <AbsoluteFill>
      {/* Lo que se escapa nace detrás de la prenda y sale por sus bordes: nunca pasa por encima del estampado */}
      {DISENOS_NG.map((d, k) => (k < actual - 1 || k > actual ? null : (
        <Sequence key={'e' + d.n} from={k * PASO + 6} layout="none">
          <Escapan n={d.n} ox={240} oy={620} ow={600} oh={700} paso={4} max={4} escala={0.85} destinos={DESTINOS_FUERA} />
        </Sequence>
      )))}
      {DISENOS_NG.map((d, k) => {
        if (k < actual - 1 || k > actual) return null;
        const r = entra(f, k * PASO - 10, 18);
        const tapada = entra(f, (k + 1) * PASO - 10, 18);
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
        const a = Math.max(0, k * PASO - CAMBIO);
        const sig = (k + 1) * PASO - CAMBIO;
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

export const NgLanzamiento: React.FC = () => {
  useFuentesNG();
  return (
    <AbsoluteFill style={{ background: NG.paper }}>
      <Escena from={T2.hero} dur={62} primera fondo={<Hero />}>
        <Orbita cx={540} cy={464} rx={480} ry={66} tilt={-5} delay={10} vel={0.03} mitad="atras" />
        <Ingravido linea="NO GRAVITY" acento="ya disponible." y={380} size={108} accSize={100} delay={0} sale={60} />
        <Orbita cx={540} cy={464} rx={480} ry={66} tilt={-5} delay={10} vel={0.03} mitad="adelante" />
      </Escena>
      {/* Lo de todos los días, suelto en el aire: el pocillo, la luna, el cohete y el planeta-balón */}
      <Escena from={T2.objetos} dur={60} fondo={<Noche />}>
        <Ingravido linea={'LO DE TODOS\nLOS DÍAS…'} y={370} size={112} color={NG.crema} delay={4} sale={58} />
        <Objeto n={10} caja={[10, 48, 88, 82]} x={40} y={650} w={600} h={420} delay={6} rot={-5} fase={0} />
        <Objeto n={2} caja={[25, 0, 70, 52]} x={560} y={630} w={460} h={420} delay={10} rot={6} fase={1.5} pendulo mece={3} />
        <Objeto n={3} caja={[36, 0, 66, 50]} x={120} y={1010} w={330} h={560} delay={14} rot={8} fase={2.4} />
        <Objeto n={7} caja={[70, 0, 100, 32]} x={540} y={1060} w={470} h={480} delay={18} rot={-8} fase={3.1} />
        <Escapan n={10} ox={140} oy={700} ow={400} oh={260} desde={22} paso={4} max={3} destinos={[[120, 560], [520, 1000], [960, 1560]]} />
      </Escena>
      <Escena from={T2.espaldas} dur={360} deriva={0} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.08, 1.08]} dur={376} sube={60} />}>
        <Constelacion />
      </Escena>
      <Escena from={T2.planeta} dur={50} fondo={<EspaldaCerca n={3} dur={56} delay={0} zoom={[1.6, 2.2]} bajar={400} />}>
        <Escapan n={3} ox={330} oy={860} ow={380} oh={40} desde={10} paso={4} max={4} destinos={PLANETA_FUERA} />
        <Ingravido acento="…de otro planeta." y={320} accSize={150} delay={6} sale={48} />
      </Escena>
      {/* El frente sin rótulos: el pecho de cerca y el escudo en su planeta; suben uno sobre otro */}
      <Escena from={T2.frentes} dur={80} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.08, 1.1]} dur={96} />}>
        {[1, 2, 6, 12].map((n, i) => (
          <Sequence key={n} from={i * 20} durationInFrames={i === 3 ? undefined : 40} layout="none">
            <Pecho n={n} x={130} y={400} w={760} rot={[-2, 1.5, -1, 1][i]} />
          </Sequence>
        ))}
      </Escena>
      <Escena from={T2.colores} dur={60} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.1, 1.12]} dur={76} />}>
        <Ingravido linea="EN NEGRO" acento="y tres colores más." y={360} size={96} accSize={90} delay={2} sale={58} />
        <Abanico items={[[10, 'beige'], [7, 'vinotinto'], [2, 'verde-militar'], [6, 'gris-oxford']]} y={620} w={600} paso={150} />
      </Escena>
      <Escena from={T2.cierre} dur={78} ultima fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.02, 1.04]} dur={78} />}>
        <Ingravido linea="¿CUÁL ES" acento="la tuya?" y={390} size={140} accSize={150} delay={2} suelto={0.5} />
        <Cierre y={800} delay={8} llamado="o pídela por WhatsApp." />
      </Escena>
      <LogoFijo abajo tramos={[[0, T2.objetos, false], [T2.objetos, T2.espaldas, true], [T2.espaldas, T2.planeta, false], [T2.planeta, T2.frentes, true], [T2.frentes, T2.cierre, false]]} />
      <Ambiente dur={T2.fin} />
      <Soplos en={[T2.objetos, T2.espaldas, T2.planeta, T2.frentes, T2.colores, T2.cierre]} />
    </AbsoluteFill>
  );
};

// ============================================================ Reel 3 · ¿Cuál te toca? (20 s) · D+2
/**
 * Las 12 prendas giran en órbita: la del frente ocupa casi todo el ancho y las demás pasan pequeñas por detrás.
 * Van frenando y una queda al frente, flotando, con su escudo en su planeta.
 */
const T3 = { carrusel: 62, cierre: 510, fin: 600 };
const GIRO = 360, VUELTAS = 3;
const Carrusel: React.FC<{ final: number }> = ({ final }) => {
  const f = useCurrentFrame();
  const c = final - 1;
  const fin = -c * (Math.PI * 2) / 12;
  const p = interpolate(f, [0, GIRO], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  const th = fin - (VUELTAS * Math.PI * 2 + (5 * Math.PI * 2) / 12) * (1 - p); // arranca en otra prenda
  const foco = entra(f, GIRO, 24);
  const CX = 540, CY = 930, RX = 330, RY = 120, BW = 740;
  const cartas = DISENOS_NG.map((d, k) => {
    const a = th + (k * Math.PI * 2) / 12;
    const z = Math.cos(a);
    const s = 0.3 + 0.7 * Math.pow(Math.max(0, z), 10);
    const elegida = k === c;
    return { d, z, x: CX + RX * Math.sin(a), y: CY + RY * z, s, o: elegida ? 1 : 1 - foco * 0.85, elegida };
  }).sort((a, b) => a.z - b.z);
  return (
    <AbsoluteFill>
      <Orbita cx={CX} cy={CY} rx={RX + 60} ry={RY + 20} tilt={0} delay={0} vel={0.06} grosor={3} opacidad={0.6} satelite={false} />
      {cartas.map(({ d, x, y, s, o, elegida }) => (
        <div key={d.n} style={{ position: 'absolute', left: x - BW / 2, top: y - (BW * 1.25) / 2 + (elegida ? flota(f, 8 * foco, 90) : 0), width: BW, height: BW * 1.25, transform: `scale(${s})`, opacity: o }}>
          <TarjetaPrenda n={d.n} w={BW} planeta={false} />
        </div>
      ))}
      {foco > 0 && <EscudoPlaneta n={final} x={CX + BW * 0.33} y={CY + RY + BW * 0.42} d={280} delay={GIRO + 4} />}
    </AbsoluteFill>
  );
};

export const NgCualTeToca: React.FC<{ final?: number; web?: boolean }> = ({ final = 2, web = false }) => {
  useFuentesNG();
  return (
    <AbsoluteFill style={{ background: NG.paper }}>
      <Escena from={0} dur={T3.cierre} primera deriva={0} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.06, 1.12]} dur={T3.cierre} sube={40} />}>
        <Carrusel final={final} />
        <Sequence durationInFrames={T3.carrusel}>
          <Ingravido linea="¿CUÁL" acento="te toca?" y={330} size={110} accSize={100} delay={0} sale={T3.carrusel - 9} />
        </Sequence>
        <Sequence from={T3.carrusel} durationInFrames={GIRO - T3.carrusel}>
          <Ingravido linea="PAUSA" acento="la pantalla." y={334} size={104} accSize={96} delay={0} sale={GIRO - T3.carrusel - 9} />
        </Sequence>
        <Sequence from={GIRO}>
          <Ingravido linea="ESA ES" acento="la tuya." y={334} size={100} accSize={92} delay={2} />
        </Sequence>
      </Escena>
      <Escena from={T3.cierre} dur={T3.fin - T3.cierre} ultima fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.02, 1.04]} dur={90} />}>
        <Ingravido linea="COMENTA" acento="el número." y={380} size={140} accSize={150} delay={2} suelto={0.5} />
        <NumeroOrbita n={final} x={540} y={790} delay={8} size={52} />
        <Cierre y={900} delay={10} web={web} llamado={web ? 'Las 12 están ahí.' : undefined} />
      </Escena>
      <LogoFijo abajo tramos={[[0, T3.cierre, false]]} />
      <Ambiente dur={T3.fin} />
      <Soplos en={[GIRO, T3.cierre]} />
    </AbsoluteFill>
  );
};

// ============================================================ Reel 4 · Una historia (12 s, plantilla x12) · desde D+5
const T4 = { detalle: 0, completo: 54, espalda: 150, frente: 222, colores: 258, cierre: 300, fin: 360 };

export const NgHistoria: React.FC<{ n?: number }> = ({ n = 7 }) => {
  useFuentesNG();
  const d = D(n);
  const AREA = { x: 50, y: 580, w: 980, h: 880 };
  return (
    <AbsoluteFill style={{ background: NG.panel }}>
      <Escena from={T4.detalle} dur={54} primera fondo={<Noche />}>
        <Objeto n={n} caja={d.caja} cajaFin={cierra(d.caja, 0.92)} x={AREA.x} y={AREA.y} w={AREA.w} h={AREA.h} delay={-14} dur={84} />
        <Ingravido linea={d.gancho} acento={d.acento} y={340} size={100} accSize={104} color={NG.crema} accColor={NG.crema} delay={-8} />
      </Escena>
      {/* La cámara se aleja hasta el diseño completo y su objeto se despega y flota con el gesto de la pieza */}
      <Escena from={T4.completo} dur={96} fondo={<Noche />}>
        <Micro texto="No Gravity" y={318} orbita size={24} color={NG.crema} delay={20} />
        <Orbita cx={540} cy={1020} rx={500} ry={110} tilt={-8} delay={30} vel={0.03} mitad="atras" opacidad={0.8} />
        <Suspendido {...AREA} delay={0} desde={0} mece={0.4}>
          <Arte d={d} cajas={[cierra(d.caja, 0.92), COMPLETA]} tiempos={[0, 44]} w={AREA.w} h={AREA.h} aire={0.05} borde={0} />
          <Despegue d={d} w={AREA.w} h={AREA.h} desde={50} />
        </Suspendido>
        <Escapan n={n} ox={AREA.x + 150} oy={AREA.y + 150} ow={AREA.w - 300} oh={AREA.h - 300} desde={46} paso={4} max={3} escala={0.5} destinos={[[110, 610], [900, 640], [975, 1440]]} />
        <Orbita cx={540} cy={1020} rx={500} ry={110} tilt={-8} delay={30} vel={0.03} mitad="adelante" opacidad={0.8} />
        <Ingravido linea={d.nombre} y={370} size={116} color={NG.crema} delay={36} />
      </Escena>
      <Escena from={T4.espalda} dur={72} fondo={<EspaldaCerca n={n} dur={64} delay={4} />}>
        {/* solo dos, chicos, en las esquinas de arriba: nunca sobre el estampado ni sobre las caras */}
        <Escapan n={n} ox={300} oy={820} ow={480} oh={560} desde={16} paso={5} max={2} escala={0.45} destinos={[[82, 468], [1000, 436]]} />
        <Micro texto={d.ingles} y={338} size={34} espaciado={0.1} delay={8} peso={700} />
        <Micro texto={d.nombre} y={404} size={22} espaciado={0.3} delay={14} orbita />
      </Escena>
      <Escena from={T4.frente} dur={36} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.08, 1.1]} dur={52} />}>
        <Pecho n={n} x={130} y={380} w={760} delay={0} />
      </Escena>
      <Escena from={T4.colores} dur={42} fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.1, 1.12]} dur={58} />}>
        <Ingravido linea="EN NEGRO" acento="y tres más." y={340} size={104} accSize={96} delay={0} />
        <Abanico items={d.colores.map((c) => [n, c] as [number, string])} y={610} w={600} paso={190} delay={-2} />
        <Micro texto={d.colores.map(nombreColor).join(' · ')} y={1430} size={26} espaciado={0.14} delay={12} />
      </Escena>
      <Escena from={T4.cierre} dur={60} ultima fondo={<Set img="set-vacio-9x16.jpg" zoom={[1.02, 1.04]} dur={60} />}>
        <Suspendido x={250} y={300} w={580} h={725} delay={0} desde={300} rot={1.5} amp={5}>
          <TarjetaPrenda n={n} w={580} />
        </Suspendido>
        <Ingravido linea="YA DISPONIBLE" y={1080} size={76} delay={4} suelto={0.4} />
        <Cierre y={1190} delay={6} ancho={300} />
      </Escena>
      <LogoFijo abajo tramos={[[22, T4.espalda, true], [T4.espalda, T4.frente, true], [T4.frente, T4.cierre, false]]} />
      <Ambiente dur={T4.fin} />
      <Soplos en={[T4.completo, T4.espalda, T4.frente, T4.colores, T4.cierre]} />
    </AbsoluteFill>
  );
};

// ============================================================ Portadas 4:5 (1080x1350), el mismo lenguaje en quieto
const LogoEsquina: React.FC<{ claro?: boolean }> = ({ claro }) => (
  <div style={{ position: 'absolute', right: 76, bottom: 64, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 10 }}>
    <Img src={src(claro ? 'toclex-logo-light.png' : 'toclex-logo.png')} style={{ height: 44, display: 'block' }} />
    <span style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 14, letterSpacing: '0.3em', marginRight: '-0.3em', color: claro ? NG.crema : NG.ink }}>{SLOGAN_MAYUS}</span>
  </div>
);
const Quieto: React.FC<{ children: React.ReactNode }> = ({ children }) => <Sequence from={-400} layout="none">{children}</Sequence>;
const Fijo: React.FC<{ x: number; y: number; w: number; h: number; rot?: number; children: React.ReactNode }> = ({ x, y, w, h, rot = 0, children }) => (
  <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, transform: `rotate(${rot}deg)` }}>{children}</div>
);

export const NgPortada: React.FC<{ reel?: number; n?: number }> = ({ reel = 1, n = 7 }) => {
  useFuentesNG();
  if (reel === 1) {
    return (
      <AbsoluteFill style={{ background: NG.panel }}>
        <Quieto>
          <Noche />
          <Fijo x={90} y={330} w={900} h={800}><Arte d={D(10)} cajas={[[5, 0, 95, 54]]} w={900} h={800} exacto /></Fijo>
          <Ingravido quieto linea="LO DE TODOS LOS DÍAS," acento="de otro planeta." y={90} size={120} accSize={120} ancho={900} color={NG.crema} accColor={NG.crema} />
          <Micro quieto texto="No Gravity · Faltan 2 días" y={1170} orbita size={22} ancho={700} color={NG.crema} />
        </Quieto>
        <LogoEsquina claro />
      </AbsoluteFill>
    );
  }
  if (reel === 2) {
    return (
      <AbsoluteFill style={{ background: NG.paper }}>
        <Img src={src('set-vacio-4x5.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
        <Quieto>
          <Ingravido quieto linea="LO DE TODOS LOS DÍAS," acento="de otro planeta." y={64} size={120} accSize={110} ancho={900} />
          <Orbita cx={540} cy={1046} rx={500} ry={86} tilt={-4} fase={0.4} mitad="atras" satelite={false} />
          <div style={{ position: 'absolute', left: 150, top: 310, width: 780, height: 770, overflow: 'hidden', transform: 'rotate(-2deg)', boxShadow: '0 30px 60px rgba(35,28,24,.25)' }}>
            <Img src={src('hero-4x5.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 30%', display: 'block' }} />
          </div>
          <Orbita cx={540} cy={1046} rx={500} ry={86} tilt={-4} fase={0.4} mitad="adelante" />
          <Micro quieto texto="No Gravity · Ya disponible" y={1176} orbita size={24} ancho={640} />
        </Quieto>
        <LogoEsquina />
      </AbsoluteFill>
    );
  }
  if (reel === 3) {
    const BW = 500;
    const cartas = DISENOS_NG.map((dd, k) => {
      const a = (k * Math.PI * 2) / 12 - (Math.PI * 2) / 12;
      const z = Math.cos(a);
      return { dd, z, x: 540 + 330 * Math.sin(a), y: 700 + 90 * z, s: 0.3 + 0.7 * Math.pow(Math.max(0, z), 10) };
    }).sort((a, b) => a.z - b.z);
    return (
      <AbsoluteFill style={{ background: NG.paper }}>
        <Img src={src('set-vacio-4x5.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
        <Quieto>
          <Ingravido quieto linea="¿CUÁL" acento="te toca?" y={40} size={110} accSize={100} />
          <Orbita cx={540} cy={700} rx={420} ry={120} tilt={0} satelite={false} opacidad={0.6} />
          {cartas.map(({ dd, x, y, s }) => (
            <div key={dd.n} style={{ position: 'absolute', left: x - BW / 2, top: y - (BW * 1.25) / 2, width: BW, height: BW * 1.25, transform: `scale(${s})` }}>
              <TarjetaPrenda n={dd.n} w={BW} planeta={false} />
            </div>
          ))}
          <Micro quieto texto="Pausa y comenta el número" y={1130} orbita size={20} ancho={700} />
        </Quieto>
        <LogoEsquina />
      </AbsoluteFill>
    );
  }
  const d = D(n);
  return (
    <AbsoluteFill style={{ background: NG.panel }}>
      <Quieto>
        <Noche />
        <Fijo x={60} y={50} w={960} h={860}><Arte d={d} cajas={[d.caja]} w={960} h={860} exacto borde={40} /></Fijo>
        <Ingravido quieto linea={d.gancho} acento={d.acento} y={920} size={100} accSize={104} color={NG.crema} accColor={NG.crema} />
        <Micro quieto texto={d.nombre} y={1170} orbita size={22} color={NG.crema} ancho={700} />
      </Quieto>
      <LogoEsquina claro />
    </AbsoluteFill>
  );
};

// ============================================================ Reel 4 · portada 9:16 con el cuadro 4:5 útil al centro (y 285–1635)
/**
 * El arte completo de la espalda (PNG aprobado, nítido) dentro de su planeta noche; la órbita violeta cruza el planeta
 * por debajo del arte (nunca por encima), y dos o tres elementos del mismo arte se escapan hacia arriba por fuera del dibujo.
 * Nombre arriba (y ≥ 300), la frase abajo y el logo con el eslogan, todo dentro del 4:5 del centro.
 */
export const LUGAR_ESCAPE: Record<number, [number, number, number][]> = {};
export const NgPortadaHistoria: React.FC<{ n?: number }> = ({ n = 7 }) => {
  useFuentesNG();
  const d = D(n);
  const P = { cx: 540, cy: 1040, D: 760 };
  const caja = 650;
  const A = 1 / d.aspecto; // alto / ancho del arte
  const aw = A > 1 ? caja / A : caja, ah = A > 1 ? caja : caja * A;
  const aL = P.cx - aw / 2, aT = P.cy - ah / 2;
  const els = ELEMENTOS[n].slice(0, 3);
  // a dónde se escapan: arriba a los lados del planeta, por fuera del arte
  // por fuera de la caja del arte: dos arriba (entre el nombre y el arte) y uno abajo a la derecha
  const LADO = 150;
  const lugares: [number, number, number][] = LUGAR_ESCAPE[n] ?? [
    [150, Math.max(690, aT - LADO / 2 - 10), -14],
    [930, Math.max(705, aT - LADO / 2 + 6), 12],
    [968, aT + ah - 30, 8],
  ];
  return (
    <AbsoluteFill style={{ background: NG.panel }}>
      <Quieto>
        <Noche />
        <Micro quieto texto="No Gravity" y={300} orbita size={24} color={NG.crema} ancho={600} />
        <Ingravido quieto linea={d.nombre} y={346} size={104} color={NG.crema} ancho={900} suelto={0.6} />
        <Ingravido quieto linea={d.gancho} acento={d.acento} y={478} size={50} accSize={56} color={NG.crema} accColor={NG.crema} ancho={820} suelto={0.4} />
        <Orbita cx={P.cx} cy={aT + ah + 6} rx={560} ry={118} tilt={-7} fase={0.5} mitad="atras" satelite={false} opacidad={0.85} />
        <div style={{ position: 'absolute', left: P.cx - P.D / 2, top: P.cy - P.D / 2, width: P.D, height: P.D, borderRadius: '50%', background: `radial-gradient(circle at 36% 30%, #34296a 0%, #241c4a 45%, #150f2c 100%)`, boxShadow: `0 0 0 3px rgba(107,78,240,.35), 0 40px 80px rgba(0,0,0,.45)` }} />
        <div style={{ position: 'absolute', left: aL, top: aT, width: aw, height: ah }}>
          <Img src={src(`arte/${nn(n)}-espalda.png`)} style={{ width: '100%', height: '100%', display: 'block' }} />
        </div>
        {els.map(([file, size, nat], i) => {
          const [x, y, r] = lugares[i];
          const lado = Math.min(size * 0.7, nat * 1.6, LADO);
          return <Img key={i} src={src(`el/${file}.png`)} style={{ position: 'absolute', left: x - lado / 2, top: y - lado / 2, width: lado, height: lado, objectFit: 'contain', transform: `rotate(${r}deg)`, filter: 'drop-shadow(0 18px 22px rgba(0,0,0,.45))' }} />;
        })}
        <Orbita cx={P.cx} cy={aT + ah + 6} rx={560} ry={118} tilt={-7} fase={0.5} mitad="adelante" opacidad={0.85} />
      </Quieto>
      <div style={{ position: 'absolute', left: 80, top: 1500, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 8 }}>
        <Img src={src('toclex-logo-light.png')} style={{ height: 40, display: 'block' }} />
        <span style={{ fontFamily: HEAD, fontWeight: 600, fontSize: 13, letterSpacing: '0.3em', marginRight: '-0.3em', color: NG.crema }}>{SLOGAN_MAYUS}</span>
      </div>
    </AbsoluteFill>
  );
};
