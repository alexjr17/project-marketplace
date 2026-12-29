import React from 'react';
import { Composition } from 'remotion';
import { duracion, FPS, Video } from './Video';
import type { Guion } from './tipos';
import { PortadaCS, ReelCualTeToca, ReelLanzamiento, ReelTeaser, ReelVirtud } from './campana/CampanaCS';
import { NgCualTeToca, NgHistoria, NgLanzamiento, NgPortada, NgPortadaHistoria, NgTeaser } from './campana/ng/Reels';
import { DURACION_REEL_MODELOS, PortadaModelos, ReelModelos } from './campana/ReelModelos';
import { NgLanzamientoModelos, NgPortadaModelos, T2M } from './campana/ng/ReelModelos';
import { DURACION_PERSONALIZA, ReelPersonaliza } from './campana/marca/ReelPersonaliza';
import { Cs2CualTeToca, Cs2Lanzamiento, Cs2Portada, Cs2Teaser, Cs2Virtud } from './campana/cs2/Reels';

const MUESTRA: Guion = {
  titulo: 'Muestra',
  escenas: [
    { tipo: 'gancho', segundos: 2, texto: 'Hecho con intención' },
    { tipo: 'cierre', segundos: 3 },
  ],
};

/** Una sola composición: el guion llega por --props=guiones/<nombre>.json. */
export const Root: React.FC = () => (
  <>
  <Composition
    id="Toclex"
    component={Video as unknown as React.FC<Record<string, unknown>>}
    width={1080} height={1920} fps={FPS}
    durationInFrames={duracion(MUESTRA)}
    defaultProps={MUESTRA as unknown as Record<string, unknown>}
    calculateMetadata={({ props }) => ({ durationInFrames: duracion(props as unknown as Guion) })}
  />
  {/* Campaña CONSTRUCTED SPIRITS (reels del plan, sin voz) */}
  <Composition id="CsTeaser" component={ReelTeaser} width={1080} height={1920} fps={30} durationInFrames={360} />
  <Composition id="CsLanzamiento" component={ReelLanzamiento} width={1080} height={1920} fps={30} durationInFrames={750} />
  <Composition id="CsCualTeToca" component={ReelCualTeToca as unknown as React.FC<Record<string, unknown>>} width={1080} height={1920} fps={30} durationInFrames={600} defaultProps={{ final: 9 }} />
  <Composition id="CsVirtud" component={ReelVirtud as unknown as React.FC<Record<string, unknown>>} width={1080} height={1920} fps={30} durationInFrames={360} defaultProps={{ n: 8 }} />
  <Composition id="CsPortada" component={PortadaCS as unknown as React.FC<Record<string, unknown>>} width={1080} height={1350} fps={30} durationInFrames={1} defaultProps={{ reel: 1, n: 8 }} />
  <Composition id="CsLanzamientoModelos" component={ReelModelos} width={1080} height={1920} fps={30} durationInFrames={DURACION_REEL_MODELOS} />
  <Composition id="CsLanzamientoModelosMusica" component={ReelModelos as unknown as React.FC<Record<string, unknown>>} width={1080} height={1920} fps={30} durationInFrames={DURACION_REEL_MODELOS} defaultProps={{ musica: 'musica/cs-tema-coleccion.mp3' }} />
  <Composition id="CsLanzamientoModelosPortada" component={PortadaModelos} width={1080} height={1350} fps={30} durationInFrames={1} />
  {/* CONSTRUCTED SPIRITS v2 (dic-2026): el lenguaje del mármol, sin voz, sin IA y sin créditos */}
  <Composition id="Cs2Teaser" component={Cs2Teaser} width={1080} height={1920} fps={30} durationInFrames={360} />
  <Composition id="Cs2Lanzamiento" component={Cs2Lanzamiento} width={1080} height={1920} fps={30} durationInFrames={750} />
  <Composition id="Cs2CualTeToca" component={Cs2CualTeToca as unknown as React.FC<Record<string, unknown>>} width={1080} height={1920} fps={30} durationInFrames={600} defaultProps={{ final: 9 }} />
  <Composition id="Cs2Virtud" component={Cs2Virtud as unknown as React.FC<Record<string, unknown>>} width={1080} height={1920} fps={30} durationInFrames={390} defaultProps={{ n: 8 }} />
  <Composition id="Cs2Portada" component={Cs2Portada as unknown as React.FC<Record<string, unknown>>} width={1080} height={1350} fps={30} durationInFrames={1} defaultProps={{ reel: 1 }} />
  {/* Campaña NO GRAVITY (reels del plan, sin voz y sin IA) */}
  <Composition id="NgTeaser" component={NgTeaser} width={1080} height={1920} fps={30} durationInFrames={360} />
  <Composition id="NgLanzamiento" component={NgLanzamiento} width={1080} height={1920} fps={30} durationInFrames={750} />
  <Composition id="NgCualTeToca" component={NgCualTeToca as unknown as React.FC<Record<string, unknown>>} width={1080} height={1920} fps={30} durationInFrames={600} defaultProps={{ final: 2, web: false }} />
  <Composition id="NgHistoria" component={NgHistoria as unknown as React.FC<Record<string, unknown>>} width={1080} height={1920} fps={30} durationInFrames={360} defaultProps={{ n: 7 }} />
  <Composition id="NgPortadaHistoria" component={NgPortadaHistoria as unknown as React.FC<Record<string, unknown>>} width={1080} height={1920} fps={30} durationInFrames={1} defaultProps={{ n: 7 }} />
  <Composition id="NgPortada" component={NgPortada as unknown as React.FC<Record<string, unknown>>} width={1080} height={1350} fps={30} durationInFrames={1} defaultProps={{ reel: 1, n: 7 }} />
  {/* NO GRAVITY · Reel 2 con modelos en movimiento (3 clips Kling 3 Pro, Paso 8) */}
  <Composition id="NgLanzamientoModelos" component={NgLanzamientoModelos} width={1080} height={1920} fps={30} durationInFrames={T2M.fin} />
  <Composition id="NgLanzamientoModelosPortada" component={NgPortadaModelos} width={1080} height={1350} fps={30} durationInFrames={1} />
  {/* Marca TOCLEX antes del lanzamiento (dic-2026): personalizador 3D, sin voz ni IA */}
  <Composition id="MarcaPersonaliza" component={ReelPersonaliza} width={1080} height={1920} fps={30} durationInFrames={DURACION_PERSONALIZA} />
  </>
);
