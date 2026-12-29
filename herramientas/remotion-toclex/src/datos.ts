/** Datos reales de la tienda que baja `node tools/toclex.mjs datos`. */
import marcaJson from '../public/datos/marca.json';
import productosJson from '../public/datos/productos.json';
import personalizablesJson from '../public/datos/personalizables.json';
import type { Marca, Personalizable, Producto } from './tipos';

export const MARCA = marcaJson as Marca;
export const PRODUCTOS = productosJson as Producto[];
export const PERSONALIZABLES = personalizablesJson as Personalizable[];
export const C = MARCA.colores;

export const producto = (id: number): Producto => {
  const p = PRODUCTOS.find((x) => x.id === id);
  if (!p) throw new Error(`El producto ${id} no está en public/datos/productos.json (corre "datos" otra vez)`);
  return p;
};
export const plantilla = (id: number) => PERSONALIZABLES.find((x) => x.id === id) ?? null;
export const pesos = (n: number) => `$${Math.round(n).toLocaleString('es-CO')}`;
