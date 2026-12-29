/** Guion de un video de TOCLEX: lo escribe la skill en guiones/<nombre>.json. */
export type Fondo = 'oscuro' | 'claro' | 'acento' | 'focos' | 'rejilla' | 'diagonal';
export type Transicion = 'fundido' | 'deslizar' | 'subir' | 'zoom' | 'cortina';

interface Base {
  segundos: number;
  fondo?: Fondo;
  transicion?: Transicion;
  /** Texto que se narra con la voz del usuario (lo genera tools/narrar.mjs). */
  voz?: string;
  /** Los llena tools/narrar.mjs: audio en public/ y su duración. */
  vozAudio?: string;
  vozSegundos?: number;
}
export type Escena = Base & (
  | { tipo: 'gancho'; texto: string; sub?: string }
  | { tipo: 'producto'; producto: number; vista?: 'frente' | 'espalda'; texto?: string; etiqueta?: string }
  | { tipo: 'detalle'; producto: number; vista?: 'frente' | 'espalda'; x?: number; y?: number; zoom?: number; texto?: string }
  | { tipo: 'coleccion'; productos: number[]; texto?: string }
  | { tipo: 'giro3d'; giro: string; cuadros?: number; escala?: number; plantilla?: number; texto?: string; sub?: string; subida?: string; giroDiseno?: string }
  | { tipo: 'web'; producto: number; texto?: string }
  | { tipo: 'lista'; titulo: string; puntos: string[] }
  | { tipo: 'oferta'; valor: number; texto?: string; codigo?: string }
  | { tipo: 'comparar'; a: number; b: number; texto?: string }
  | { tipo: 'vitrina'; texto?: string; modelos: { giro: string; nombre: string; cuadros?: number; escala?: number }[] }
  | { tipo: 'confianza'; texto: string; sub?: string; pagos?: string[]; envios?: string }
  | { tipo: 'cierre'; cta?: string; texto?: string }
);

export interface Guion {
  titulo: string;
  fondo?: Fondo;
  mostrarPrecio?: boolean;
  /** Ruta en public/ (p. ej. "musica/pista.mp3"). */
  musica?: string;
  escenas: Escena[];
}

export interface Marca {
  nombre: string; lema: string; descripcion: string;
  colores: { primario: string; papel: string; secundario: string; acento: string };
  logos: Record<string, string | null>;
  web: string;
  redes: { red: string; usuario: string }[];
  whatsapp: string | null;
}
export interface Producto {
  id: number; nombre: string; slug: string; categoria: string; descripcion: string;
  precio: number; precioAntes: number | null; descuento: number | null;
  imagen: string | null; espalda: string | null;
}
export interface Personalizable {
  id: number; nombre: string; tipo: string; precioDesde: number;
  colores: { nombre: string; hex: string }[]; modelo3d: string | null; foto3d: string | null;
}
