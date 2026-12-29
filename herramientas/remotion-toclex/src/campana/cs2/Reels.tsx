/**
 * Reels v2 de CONSTRUCTED SPIRITS (guiones: recursos/colecciones/constructed-spirits/campana/TEXTOS-Y-GUIONES.md §7).
 * Lenguaje propio: el bloque se parte a golpes y adentro está la camiseta; cortes secos en el golpe; todo cae y
 * se asienta; la veta grafito se enciende en lima en lo que se vende. Sin voz, sin IA y sin créditos.
 * Zona segura 9:16: textos desde y = 270, nada importante bajo y = 1580 ni a la derecha de x = 960.
 */
import React from 'react';
import { AbsoluteFill, Easing, Img, Sequence, interpolate, useCurrentFrame } from 'remotion';
import { SLOGAN_MAYUS } from '../marca';
import {
  Ambiente, BloqueParte, CS, Cae, Camara, Cierre, D, DISENOS_CS, Encuadre, Escudo, Fragmento, Golpes, Halo, Lascas, LogoFijo,
  Marmol, Micro, Papel, Pedestal, Polvo, SOMBRA, Sello, Tela, Titular, Toma, Veta, colorPrincipal, cs, lin, nn, nombreColor,
  useFuentesCS, v2, azar,
} from './base';

// ---------------------------------------------------------------- piezas de los reels
/** La espalda de cerca (foto real de la pareja): la cámara empuja hasta una sola espalda; entra con un corte de cincel en diagonal. */
export const EspaldaCincel: React.FC<{ n: number; x: number; y: number; w: number; h: number; corte?: number; ver?: [number, number]; dur?: number; lascas?: boolean; dir?: 1 | -1 }> = ({ n, x, y, w, h, corte = 0, ver = [0.7, 0.6], dur = 40, lascas = true, dir = 1 }) => {
  const f = useCurrentFrame();
  const d = D(n);
  const pct = lin(f, corte, corte + 6, 12, 135, Easing.out(Easing.quad));
  const clip = dir > 0 ? `polygon(0 0, ${pct}% 0, ${pct - 30}% 100%, 0 100%)` : `polygon(${100 - pct}% 0, 100% 0, 100% 100%, ${130 - pct}% 100%)`;
  return (
    <>
      <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, clipPath: clip, filter: SOMBRA }}>
        <Encuadre img={v2(`zoom/${nn(n)}-espalda.jpg`)} iw={1080} ih={1350} W={w} H={h} fx={d.zoom[0]} fy={d.zoom[1]} ver={ver} dur={dur} delay={corte} />
      </div>
      {lascas && <Lascas x={x + (dir > 0 ? w * 0.92 : w * 0.08)} y={y + 40} desde={corte + 5} n={2} suelo={y + h + 30} semilla={n * 3} fuerza={0.7} tam={0.8} />}
    </>
  );
};

/** Sillar del muro: cara de mármol con la tela negra y el escudo completo en el centro. */
export const Sillar: React.FC<{ n: number; s: number; marca?: number }> = ({ n, s, marca = 0 }) => (
  <div style={{ position: 'absolute', left: 0, top: 0, width: s, height: s, filter: 'drop-shadow(6px 12px 10px rgba(40,34,30,.28))' }}>
    <Marmol w={s} h={s} pos={`${(n * 37) % 100}% ${(n * 53) % 100}%`} />
    <div style={{ position: 'absolute', left: s * 0.08, top: s * 0.08, width: s * 0.84, height: s * 0.84, background: '#161515', boxShadow: 'inset 0 2px 8px rgba(0,0,0,.6)', overflow: 'hidden' }}>
      <Img src={v2(`escudo/${nn(n)}.png`)} style={{ position: 'absolute', left: -s * 0.02, top: -s * 0.02, width: s * 0.88, height: s * 0.88 }} />
    </div>
    {marca > 0 && <div style={{ position: 'absolute', inset: -6, border: `${Math.max(5, s * 0.03)}px solid ${CS.mark}`, opacity: marca }} />}
  </div>
);

/** El muro de los 12 (4-4-4): los sillares caen fila por fila, de abajo hacia arriba, y se asientan. */
export const Muro: React.FC<{ x: number; y: number; s: number; gap?: number; desde?: number; paso?: number; quieto?: boolean; encendido?: number }> = ({ x, y, s, gap = 12, desde = 0, paso = 3, quieto, encendido }) => {
  const f = useCurrentFrame();
  return (
    <>
      {DISENOS_CS.map((d, i) => {
        const fila = Math.floor(i / 4), col = i % 4;
        const orden = (2 - fila) * 4 + col; // la fila de abajo cae primero
        const imp = desde + orden * paso + 8;
        const t = quieto ? 1 : lin(f, imp - 8, imp, 0, 1, Easing.in(Easing.quad));
        if (t <= 0) return null;
        return (
          <div key={d.n} style={{ position: 'absolute', left: x + col * (s + gap), top: y + fila * (s + gap) - (1 - t) * 900, width: s, height: s }}>
            <Sillar n={d.n} s={s} marca={encendido === d.n ? 1 : 0} />
          </div>
        );
      })}
    </>
  );
};
const impactosMuro = (desde: number, paso = 3) => [0, 4, 8].map((k) => desde + k * paso + 8);

/** Camiseta de color: cae y aterriza en su bloque (foto real de la tienda). */
const ColorEnBloque: React.FC<{ n: number; c: string; x: number; y: number; w: number; impacto: number; rot?: number }> = ({ n, c, x, y, w, impacto, rot = 0 }) => {
  const h = w * 1.18;
  return (
    <>
      <Cae x={x - w * 0.02} y={y + h - 8} w={w * 1.04} h={w * 1.04 * 0.6} impacto={impacto - 4} caida={10} sombra={false}>
        <Pedestal cx={w * 0.52} top={0} w={w * 1.04} />
      </Cae>
      <Cae x={x} y={y} w={w} h={h} impacto={impacto} caida={11} rot={rot}>
        <div style={{ position: 'absolute', inset: 0, overflow: 'hidden', background: '#bdb6ab' }}>
          <Encuadre img={v2(`color/${nn(n)}-${c}-espalda.jpg`)} iw={800} ih={1000} W={w} H={h} fx={0.47} fy={0.42} ver={[0.78, 0.78]} />
        </div>
      </Cae>
      <Polvo x={x + w / 2} y={y + h} desde={impacto} n={14} />
    </>
  );
};

/** Frente de cerca (foto estampada) + su escudo en círculo con el halo, unidos por la veta que se vuelve lima. */
const FrenteEscudo: React.FC<{ n: number; desde?: number; y?: number; fy?: number; ver?: [number, number] }> = ({ n, desde = 0, y = 440, fy = 0.4, ver = [0.95, 0.82] }) => {
  const dy = y - 440;
  return (
    <>
      <Veta guia={[[1120, 470 + dy], [960, 560 + dy], [880, 760 + dy], [840, 960 + dy], [760, 1080 + dy]]} ancho={6} lima={0.55} desde={desde + 10} dur={20} semilla={n + 4} />
      <Cae x={80} y={y} w={660} h={794} impacto={desde + 6} caida={10} rot={-1.2}>
        <div style={{ position: 'absolute', inset: 0, overflow: 'hidden' }}>
          <Encuadre img={v2(`tomas/${nn(n)}-frente.jpg`)} iw={900} ih={1083} W={660} H={794} fx={0.58} fy={fy} ver={ver} dur={50} delay={desde} />
        </div>
      </Cae>
      <Escudo n={n} cx={740} cy={1200 + dy} d={400} impacto={desde + 16} />
    </>
  );
};

/** Recortes de los teasers (en % del PNG): solo la cara o el farol, sin letras partidas del título. */
const ROSTRO_MENDED: [number, number, number, number] = [26, 30, 66, 60];
const FAROL_WATCHER: [number, number, number, number] = [32, 22, 80, 70];

// ============================================================ Reel 1 · Teaser (12 s) · D-2
const T1 = { a: 0, b: 120, c: 195, d: 270, fin: 360 };
export const Cs2Teaser: React.FC = () => {
  useFuentesCS();
  const golpes = [6, 30, 52, 128, 152, 203, 278];
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Camara golpes={golpes}>
        {/* 0–4 s: el bloque recibe dos golpes, la grieta lima lo recorre y se parte: adentro, el rostro de MENDED */}
        <Toma from={T1.a} dur={T1.b}>
          <Papel dur={120} />
          <BloqueParte x={135} y={620} w={810} h={880} golpes={[6, 30]} abre={52} suelo={1500} semilla={4}>
            <Fragmento n={8} caja={ROSTRO_MENDED} W={810} H={880} roto="der" ver={[1, 1.1]} dur={70} />
          </BloqueParte>
          <Titular linea="¿QUÉ TE" acento="construye?" y={278} size={170} accSize={130} delay={8} />
        </Toma>
        {/* 4–6,5 s: por la grieta asoma el farol de THE WATCHER y su luz cobalto se sale del bloque */}
        <Toma from={T1.b} dur={T1.c - T1.b}>
          <Papel zoom={[1.03, 1.06]} dur={75} />
          <Halo cx={540} cy={980} rIn={120} rOut={560} desde={10} dur={50} paso={18} />
          <BloqueParte x={135} y={520} w={810} h={960} golpes={[-20, -10]} abre={8} apertura={0.3} abreDur={60} suelo={1480} semilla={9} grieta={[0.5, 0.48, 0.53, 0.5, 0.47, 0.51, 0.5]}>
            <Fragmento n={3} caja={FAROL_WATCHER} W={810} H={960} roto="izq" ver={[1.15, 1]} dur={75} />
          </BloqueParte>
          <Titular acento="12 virtudes." y={290} accSize={150} delay={6} />
        </Toma>
        {/* 6,5–9 s: la espalda de LEAP cae y se asienta con polvo */}
        <Toma from={T1.c} dur={T1.d - T1.c}>
          <Papel zoom={[1, 1.03]} dur={75} />
          <Cae x={130} y={420} w={820} h={1066} impacto={8} caida={8} desde={1100}>
            <div style={{ position: 'absolute', inset: 0, overflow: 'hidden' }}>
              <Encuadre img={v2('tomas/11-espalda.jpg')} iw={1200} ih={1560} W={820} H={1066} fx={0.5} fy={0.4} ver={[1, 0.86]} dur={70} delay={8} />
            </div>
          </Cae>
          <Polvo x={540} y={1480} desde={8} n={30} ancho={1.6} />
          <Lascas x={900} y={1440} desde={8} n={3} suelo={1500} semilla={21} fuerza={0.6} tam={0.8} />
          <Titular linea="CONSTRUCTED SPIRITS" y={282} size={120} delay={14} />
        </Toma>
        {/* 9–12 s: la veta sale del bloque, cruza el papel y se enciende en lima bajo el texto */}
        <Toma from={T1.d} dur={T1.fin - T1.d}>
          <Papel zoom={[1, 1.02]} dur={90} />
          <Veta guia={[[800, 1230], [720, 1110], [600, 1050], [400, 1030], [90, 1024]]} ancho={7} lima={0.5} desde={8} dur={26} semilla={7} ramas={2} />
          <Cae x={680} y={900} w={260} h={260 * (1488 / 588)} impacto={8} caida={7} desde={900} sombra>
            <Img src={v2('bloque-alto.png')} style={{ width: '100%', height: '100%', display: 'block' }} />
          </Cae>
          <Titular linea="FALTAN" acento="2 días." y={330} size={270} accSize={210} delay={2} />
          {/* frase de apoyo del plan (TEXTOS-Y-GUIONES §1): la veta se enciende en lima justo debajo */}
          <Titular acento="12 virtudes" y={808} accSize={86} ancho={555} delay={28} />
          <Titular acento="para llevar puestas." y={900} accSize={86} ancho={555} delay={31} />
          <Cierre y={1130} delay={34} ancho={420} web={false} lineaAncho={540} />
        </Toma>
      </Camara>
      <LogoFijo tramos={[[0, T1.b, false], [T1.b, T1.d, false]]} />
      <Ambiente dur={T1.fin} />
      <Golpes fuertes={[6, 30, 52, 203, 278]} suaves={[128, 152]} />
    </AbsoluteFill>
  );
};

// ============================================================ Reel 2 · Lanzamiento (25 s) · D0
const T2 = { bloque: 0, espaldas: 105, frente: 465, colores: 540, muro: 645, fin: 750 };
const PASO2 = 30;
export const Cs2Lanzamiento: React.FC = () => {
  useFuentesCS();
  const f = useCurrentFrame();
  const cortes = DISENOS_CS.map((_, k) => T2.espaldas + k * PASO2);
  const golpesCam = [4, 22, 45, ...cortes, T2.frente + 6, T2.colores + 6, T2.colores + 18, T2.colores + 30, ...impactosMuro(T2.muro - 3)];
  const k = Math.max(0, Math.min(11, Math.floor((f - T2.espaldas) / PASO2)));
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Camara golpes={golpesCam} fuerza={0.8}>
        {/* 0–3,5 s: la grieta lima se abre y de adentro sale la pareja con THE SIGNATURE */}
        <Toma from={T2.bloque} dur={T2.espaldas}>
          <Papel dur={105} />
          <BloqueParte x={90} y={520} w={900} h={960} golpes={[4, 22]} abre={45} suelo={1480} semilla={6}>
            <div style={{ position: 'absolute', inset: 0, overflow: 'hidden' }}>
              <Encuadre img={v2('hero-4x5.jpg')} iw={1224} ih={1530} W={900} H={960} fx={0.5} fy={0.42} ver={[0.95, 0.82]} dur={60} delay={45} />
            </div>
          </BloqueParte>
          <Titular linea="LO QUE TE CONSTRUYE," y={282} size={120} delay={2} />
          <Sequence from={45} layout="none"><Titular acento="llévalo puesto." y={398} accSize={104} delay={4} /></Sequence>
        </Toma>
        {/* 3,5–15,5 s: las 12 espaldas de cerca, 1 s cada una; cada una entra con un corte de cincel en diagonal */}
        <Toma from={T2.espaldas} dur={T2.frente - T2.espaldas}>
          <Papel zoom={[1.02, 1.06]} dur={360} />
          {DISENOS_CS.map((d, i) => (i < k - 1 || i > k ? null : (
            <Sequence key={d.n} from={i * PASO2} durationInFrames={PASO2 + 8} layout="none">
              <EspaldaCincel n={d.n} x={110} y={420} w={860} h={1075} corte={0} dir={i % 2 ? -1 : 1} />
              <Sello n={d.n} x={136} y={1370} size={84} impacto={4} />
            </Sequence>
          )))}
          {/* la palabra y la foto cambian en el mismo cuadro (el del golpe) */}
          {DISENOS_CS.map((d, i) => (i !== k ? null : (
            <Sequence key={'p' + d.n} from={i * PASO2} durationInFrames={PASO2} layout="none">
              <Titular linea={d.palabra} y={282} size={124} delay={0} />
            </Sequence>
          )))}
        </Toma>
        {/* 15,5–18 s: el frente y su escudo, unidos por la veta */}
        <Toma from={T2.frente} dur={T2.colores - T2.frente}>
          <Papel zoom={[1, 1.03]} dur={75} />
          {/* igual que en el Reel 4: la foto baja a y = 520 (aire bajo el titular) y arranca bajo la barbilla */}
          <FrenteEscudo n={1} desde={0} y={520} fy={0.53} ver={[0.85, 0.75]} />
          <Titular linea="DISEÑO EN LA ESPALDA." acento="Escudo en el pecho." y={276} size={92} accSize={74} delay={2} />
        </Toma>
        {/* 18–21,5 s: tres colores caen y aterrizan en bloques de alturas distintas */}
        <Toma from={T2.colores} dur={T2.muro - T2.colores}>
          <Papel zoom={[1, 1.03]} dur={105} />
          <ColorEnBloque n={8} c="azul-marino" x={60} y={560} w={380} impacto={6} rot={-2} />
          <ColorEnBloque n={5} c="beige" x={600} y={690} w={360} impacto={18} rot={2} />
          <ColorEnBloque n={1} c="vinotinto" x={300} y={760} w={420} impacto={30} rot={-1} />
          <Titular linea="EN NEGRO" acento="y tres colores más." y={276} size={130} accSize={92} delay={2} />
        </Toma>
        {/* 21,5–25 s: el muro de los 12; la veta lo cruza y se enciende en lima; cierre */}
        <Toma from={T2.muro} dur={T2.fin - T2.muro}>
          <Papel zoom={[1, 1.02]} dur={105} />
          <Veta guia={[[-40, 700], [240, 760], [560, 820], [820, 900], [1120, 960]]} ancho={6} lima={0.0001} desde={40} dur={20} semilla={12} ramas={1} />
          <Muro x={102} y={540} s={210} desde={-3} paso={3} encendido={f - T2.muro > 58 ? 1 : undefined} />
          <Titular linea="¿CUÁL TE" acento="construye a ti?" y={276} size={130} accSize={96} delay={2} />
          <Cierre y={1240} delay={50} ancho={340} llamado="o pídela por WhatsApp." />
        </Toma>
      </Camara>
      <LogoFijo tramos={[[0, T2.muro, false]]} />
      <Ambiente dur={T2.fin} />
      <Golpes fuertes={[4, 22, 45, T2.frente + 6, T2.colores + 6, T2.colores + 18, T2.colores + 30]} suaves={[...cortes, ...impactosMuro(T2.muro - 3)]} />
    </AbsoluteFill>
  );
};

// ============================================================ Reel 3 · ¿Cuál te toca? (20 s) · D+2
const T3 = { gira: 60, para: 390, sale: 400, cierre: 510, fin: 600 };
const S3 = 300, G3 = 14, P3 = S3 + G3, ARRIBA3 = 580;
/** Diseño de la celda (fila, columna): 5 y 12 son primos entre sí, así la columna del centro pasa por los 12. */
const celda = (r: number, c: number) => ((((r * 5 + c * 4) % 12) + 12) % 12) + 1;
const filaFinal = (n: number) => { for (let r = 0; r < 12; r++) if (celda(r, 1) === n) return r; return 0; };
const Torre: React.FC<{ final: number }> = ({ final }) => {
  const f = useCurrentFrame();
  const rf = filaFinal(final) + 36;
  const S = interpolate(f, [0, T3.para - T3.gira], [rf + 34, rf], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  const centro = 1035;
  const filas: number[] = [];
  for (let r = Math.floor(S) - 3; r <= Math.ceil(S) + 3; r++) filas.push(r);
  const marcada = Math.round(S);
  const parado = f >= T3.para - T3.gira;
  return (
    <div style={{ position: 'absolute', left: 0, top: ARRIBA3, width: 1080, height: 1490 - ARRIBA3, overflow: 'hidden' }}>
      {filas.map((r) => [0, 1, 2].map((c) => {
        const y = centro - ARRIBA3 + (S - r) * P3 - S3 / 2;
        if (y < -S3 || y > 1490 - ARRIBA3) return null;
        const n = celda(r, c);
        const m = r === marcada && c === 1;
        return (
          <div key={`${r}_${c}`} style={{ position: 'absolute', left: 540 - P3 * 1.5 + G3 / 2 + c * P3, top: y, width: S3, height: S3, transform: m ? `scale(${parado ? 1.04 : 1.02})` : undefined, zIndex: m ? 2 : 1 }}>
            <Sillar n={n} s={S3} marca={m ? 1 : 0} />
          </div>
        );
      }))}
    </div>
  );
};
export const Cs2CualTeToca: React.FC<{ final?: number }> = ({ final = 9 }) => {
  useFuentesCS();
  const f = useCurrentFrame();
  const salida = lin(f, T3.sale, T3.sale + 14, 0, 1, Easing.out(Easing.cubic));
  const chica = lin(f, T3.cierre, T3.cierre + 14, 0, 1, Easing.inOut(Easing.cubic));
  const fw = 960 - 200 * chica;
  const fy = 540 + 20 * chica;
  // ticks de la ruleta: solo cuando ya va lenta (que el golpe se oiga, no un zumbido)
  const ticks: number[] = [];
  let prev = -1;
  for (let t = T3.gira; t < T3.para; t++) {
    const rf = filaFinal(final) + 36;
    const S = interpolate(t - T3.gira, [0, T3.para - T3.gira], [rf + 34, rf], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
    const m = Math.round(S);
    if (prev !== -1 && m !== prev && t > T3.gira + 150) ticks.push(t);
    prev = m;
  }
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Camara golpes={[8, T3.para, T3.sale, ...ticks]} fuerza={0.6}>
        <Papel zoom={[1, 1.03]} dur={600} />
        <Toma from={0} dur={T3.gira}>
          <Muro x={60} y={560} s={225} gap={12} desde={-6} paso={2} />
          <Titular linea="¿CUÁL TE" acento="toca?" y={278} size={150} accSize={120} delay={2} />
        </Toma>
        <Toma from={T3.gira} dur={T3.sale - T3.gira + 20}>
          <div style={{ position: 'absolute', inset: 0, transform: `translateY(${salida * 1300}px)` }}>
            <Torre final={final} />
          </div>
          <Titular linea="PAUSA" acento="la pantalla." y={278} size={150} accSize={110} delay={0} sale={T3.para - T3.gira - 4} />
        </Toma>
        <Toma from={T3.sale} dur={T3.fin - T3.sale}>
          <Lascas x={540} y={1040} desde={0} n={6} suelo={1560} semilla={final} />
          <Polvo x={540} y={1040} desde={0} n={30} ancho={1.4} />
          <div style={{ position: 'absolute', left: 540 - fw / 2, top: fy, width: fw, height: fw, transform: `scale(${0.31 + 0.69 * salida})`, transformOrigin: '50% 60%', filter: SOMBRA }}>
            <Img src={v2(`ficha/${nn(final)}.jpg`)} style={{ width: '100%', height: '100%', display: 'block' }} />
          </div>
          <Sequence durationInFrames={T3.cierre - T3.sale} layout="none">
            <Titular linea="LA QUE TE TOCÓ" acento="dice algo de ti." y={278} size={120} accSize={88} delay={6} sale={T3.cierre - T3.sale - 6} />
          </Sequence>
          <Sequence from={T3.cierre - T3.sale} layout="none">
            <Titular linea="COMENTA" acento="el número." y={278} size={120} accSize={96} delay={4} />
            <Cierre y={1340} delay={16} ancho={300} />
          </Sequence>
        </Toma>
      </Camara>
      <LogoFijo tramos={[[0, T3.sale, false]]} />
      <Ambiente dur={T3.fin} />
      <Golpes fuertes={[8, T3.para, T3.sale]} suaves={ticks} />
    </AbsoluteFill>
  );
};

// ============================================================ Reel 4 · Una virtud (13 s, plantilla x12) · desde D+4
const T4 = { detalle: 0, completo: 60, espalda: 150, par: 24, frente: 240, colores: 285, cierre: 330, fin: 390 };
export const Cs2Virtud: React.FC<{ n?: number }> = ({ n = 8 }) => {
  useFuentesCS();
  const d = D(n);
  const otros = d.colores.filter((c) => c !== colorPrincipal(d));
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Camara golpes={[T4.completo, T4.espalda + 4, T4.espalda + T4.par, T4.frente + 6, T4.colores + 4, T4.colores + 14, T4.colores + 24, T4.cierre + 6]} fuerza={0.8}>
        {/* 0–5 s: el detalle en su fragmento; un golpe lo parte y queda el arte completo */}
        <Toma from={T4.detalle} dur={T4.espalda}>
          <Papel zoom={[1, 1.04]} dur={150} />
          <div style={{ position: 'absolute', left: 90, top: 530, width: 900, height: 980 }}>
            <Fragmento n={n} caja={d.detalle} W={900} H={980} roto={d.roto} ver={[1, 1.08]} dur={60} completo={T4.completo} semilla={n} />
            <Lascas x={d.roto === 'der' ? 900 : 0} y={200} desde={T4.completo} n={5} suelo={1010} semilla={n + 2} hacia={d.roto === 'der' ? 1 : -1} fuerza={0.8} />
            <Polvo x={450} y={520} desde={T4.completo} n={26} ancho={1.5} />
          </div>
          <Sequence durationInFrames={T4.completo} layout="none">
            <Titular linea={d.gancho} acento={d.acento} y={278} size={120} accSize={96} delay={2} sale={T4.completo - 6} />
          </Sequence>
          <Sequence from={T4.completo} layout="none">
            <Micro texto="Constructed Spirits" y={290} punto size={26} delay={4} />
            <Titular linea={d.nombre} y={330} size={120} delay={8} />
          </Sequence>
        </Toma>
        {/* 5–8 s: la pareja entera (un instante, nadie cortado) y, en el golpe, corte seco a una sola espalda de cerca */}
        <Toma from={T4.espalda} dur={T4.frente - T4.espalda}>
          <Papel zoom={[1, 1.03]} dur={90} />
          <Sequence durationInFrames={T4.par} layout="none">
            <Cae x={100} y={420} w={880} h={1100} impacto={4} caida={6}>
              <div style={{ position: 'absolute', inset: 0, overflow: 'hidden' }}>
                <Encuadre img={v2(`zoom/${nn(n)}-espalda.jpg`)} iw={1080} ih={1350} W={880} H={1100} fx={0.5} fy={0.5} ver={[1, 1]} />
              </div>
            </Cae>
            <Polvo x={540} y={1510} desde={4} n={20} ancho={1.5} />
          </Sequence>
          <Sequence from={T4.par} layout="none">
            <div style={{ position: 'absolute', left: 100, top: 420, width: 880, height: 1070, overflow: 'hidden', filter: SOMBRA }}>
              <Encuadre img={v2(`tomas/${nn(n)}-espalda.jpg`)} iw={1200} ih={1560} W={880} H={1070} fx={0.5} fy={0.42} ver={[0.92, 0.74]} dur={T4.frente - T4.espalda - T4.par} />
            </div>
          </Sequence>
          <Titular linea="EN LA ESPALDA." y={282} size={124} delay={4} />
          <Sello n={n} x={130} y={1380} size={84} impacto={T4.par + 4} />
        </Toma>
        {/* 8–9,5 s: el frente y el escudo, unidos por la veta */}
        <Toma from={T4.frente} dur={T4.colores - T4.frente}>
          <Papel zoom={[1, 1.02]} dur={45} />
          {/* la foto baja a y = 520 (aire bajo «en el pecho.») y el encuadre arranca bajo la barbilla: el pecho, sin media cara */}
          <FrenteEscudo n={n} desde={0} y={520} fy={0.53} ver={[0.85, 0.75]} />
          <Titular linea="ESCUDO" acento="en el pecho." y={270} size={104} accSize={78} delay={2} />
        </Toma>
        {/* 9,5–11 s: sus tres colores aterrizan en sus bloques */}
        <Toma from={T4.colores} dur={T4.cierre - T4.colores}>
          <Papel zoom={[1, 1.02]} dur={45} />
          {/* las camisetas caen por detrás de una línea bajo el titular: nunca pasan por encima de «EN NEGRO» */}
          <AbsoluteFill style={{ clipPath: 'polygon(-300px 530px, 1380px 530px, 1380px 2300px, -300px 2300px)' }}>
            <ColorEnBloque n={n} c={otros[0]} x={60} y={570} w={380} impacto={4} rot={-2} />
            <ColorEnBloque n={n} c={otros[1]} x={600} y={690} w={360} impacto={14} rot={2} />
            <ColorEnBloque n={n} c={colorPrincipal(d)} x={300} y={760} w={420} impacto={24} rot={-1} />
          </AbsoluteFill>
          <Titular linea="EN NEGRO" acento="y tres más." y={278} size={130} accSize={96} delay={2} />
        </Toma>
        {/* 11–13 s: su ficha y la marca (2 s de cierre) */}
        <Toma from={T4.cierre} dur={T4.fin - T4.cierre}>
          <Papel dur={30} />
          <Cae x={150} y={290} w={780} h={780} impacto={6} caida={8} rot={-1.5}>
            <Img src={v2(`ficha/${nn(n)}.jpg`)} style={{ width: '100%', height: '100%', display: 'block' }} />
          </Cae>
          <Cierre y={1130} delay={8} ancho={330} />
        </Toma>
      </Camara>
      <LogoFijo tramos={[[0, T4.cierre, false]]} />
      <Ambiente dur={T4.fin} />
      <Golpes fuertes={[T4.completo, T4.espalda + 4, T4.cierre + 6]} suaves={[T4.espalda + T4.par, T4.frente + 6, T4.colores + 4, T4.colores + 14, T4.colores + 24]} />
    </AbsoluteFill>
  );
};

// ============================================================ Portadas 4:5 (1080x1350)
const LogoEsquina: React.FC<{ claro?: boolean }> = ({ claro }) => (
  <div style={{ position: 'absolute', right: 80, bottom: 66, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 10 }}>
    <Img src={cs(claro ? 'toclex-logo-light.png' : 'toclex-logo.png')} style={{ height: 40, display: 'block' }} />
    <span style={{ fontFamily: '"Barlow Condensed"', fontWeight: 700, fontSize: 16, letterSpacing: '0.34em', marginRight: '-0.34em', color: claro ? CS.crema : CS.ink }}>{SLOGAN_MAYUS}</span>
  </div>
);
const Q: React.FC<{ children: React.ReactNode }> = ({ children }) => <Sequence from={-300} layout="none">{children}</Sequence>;

export const Cs2Portada: React.FC<{ reel?: number; n?: number }> = ({ reel = 1, n = 8 }) => {
  useFuentesCS();
  if (reel === 4) {
    // Una virtud: la espalda real (protagonista, 63 % del ancho) unida a su escudo con halo cobalto por la veta grafito → lima
    const d = D(n);
    return (
      <AbsoluteFill style={{ background: CS.paper }}>
        <Img src={cs('paper-4x5.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
        <Q>
          <Veta guia={[[1130, 330], [1010, 470], [930, 640], [880, 780], [850, 860]]} ancho={6} lima={0.6} desde={0} dur={1} semilla={n + 4} ramas={1} />
          <Halo cx={838} cy={1000} rIn={320 * 0.36} rOut={320 * 0.7} desde={0} dur={1} />
          <div style={{ position: 'absolute', left: 70, top: 336, width: 680, height: 856, transform: 'rotate(-1.2deg)', overflow: 'hidden', filter: SOMBRA }}>
            <Encuadre img={v2(`tomas/${nn(n)}-espalda.jpg`)} iw={1200} ih={1560} W={680} H={856} fx={0.5} fy={0.42} ver={[0.86, 0.86]} />
          </div>
          <Escudo n={n} cx={838} cy={1000} d={320} impacto={0} halo={false} />
          <Titular quieto linea={d.gancho} acento={d.acento} y={64} size={124} accSize={98} ancho={920} />
          <Micro quieto texto={`Constructed Spirits · ${d.nombre}`} y={1240} punto size={24} ancho={600} />
        </Q>
        <LogoEsquina />
      </AbsoluteFill>
    );
  }
  if (reel === 1) {
    return (
      <AbsoluteFill style={{ background: CS.paper }}>
        <Img src={cs('paper-4x5.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
        <Q>
          <Veta guia={[[985, 1100], [900, 1160], [620, 1250], [300, 1256], [96, 1222]]} ancho={6} lima={0.55} desde={0} dur={1} semilla={5} ramas={1} />
          <div style={{ position: 'absolute', left: 70, top: 330, width: 900, height: 780, transform: 'rotate(-1.2deg)' }}>
            <Fragmento n={8} caja={ROSTRO_MENDED} W={900} H={780} roto="der" ver={[1, 1]} />
          </div>
          <Lascas x={980} y={600} desde={-300} n={3} suelo={1110} semilla={4} fuerza={0.5} tam={0.9} />
          <Titular quieto linea="¿QUÉ TE" acento="construye a ti?" y={70} size={140} accSize={104} />
          <Micro quieto texto="Constructed Spirits · Faltan 2 días" y={1180} punto size={24} ancho={620} />
        </Q>
        <LogoEsquina />
      </AbsoluteFill>
    );
  }
  if (reel === 2) {
    return (
      <AbsoluteFill style={{ background: CS.paper }}>
        <Img src={cs('paper-4x5.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
        <Q>
          <div style={{ position: 'absolute', left: 60, top: 340, width: 960, height: 800, overflow: 'hidden', filter: SOMBRA }}>
            <Encuadre img={v2('hero-4x5.jpg')} iw={1224} ih={1530} W={960} H={800} fx={0.5} fy={0.36} ver={[0.86, 0.86]} />
          </div>
          <Titular quieto linea="LO QUE TE CONSTRUYE," acento="llévalo puesto." y={70} size={128} accSize={100} ancho={920} />
          <Micro quieto texto="Constructed Spirits · Ya disponible" y={1180} punto size={24} ancho={620} />
        </Q>
        <LogoEsquina />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ background: CS.paper }}>
      <Img src={cs('paper-4x5.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
      <Q>
        <Veta guia={[[-40, 600], [200, 640], [520, 700], [800, 760], [1120, 800]]} ancho={6} lima={0.0001} desde={0} dur={1} semilla={12} ramas={1} />
        <Muro x={64} y={330} s={226} gap={12} quieto encendido={9} />
        <Titular quieto linea="¿CUÁL" acento="te toca?" y={60} size={150} accSize={110} />
        <Micro quieto texto="Pausa y comenta el número" y={1180} punto size={24} ancho={620} />
      </Q>
      <LogoEsquina />
    </AbsoluteFill>
  );
};
export { azar, Halo };
