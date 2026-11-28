---
name: prendas-3d
description: Crear o ajustar prendas 3D realistas (camisetas, oversize, buzos, pantalones) para el personalizador de Vexa Marketplace con patrón de confección real, simulación de tela (GarmentCode) y Blender. Usar cuando el usuario pida un modelo 3D de prenda nuevo, corregir caída, mangas, cuello, costuras, textura de tela o la animación "Ver caminando".
---

# Prendas 3D por patrón real

La guía completa, con los valores que funcionaron y lo que ya se resolvió, está en el repositorio:
`D:\laragon\www\project-marketplace\recursos\prendas-3d\README.md`. **Leerla primero, entera**; los
patrones de cada prenda están en `recursos/prendas-3d/patrones/<prenda>/`.

## Reglas (lo que el usuario exige)

1. **Nada se inventa en la forma**: la prenda sale de un patrón con medidas reales, cosido y caído con
   física sobre un cuerpo de contextura promedio. No arreglar escaneos de IA (Tripo) a mano.
2. **Medidas de confección reales**: no cambiar largos para arreglar otra cosa. Si un parámetro de
   GarmentCode altera el largo de manga, compensarlo y medirlo.
3. **Proporción**: holguras pequeñas y parejas (una básica no es murciélago ni ajustada). Cuello redondo
   = un solo óvalo, perpendicular al hombro (`CrewNeckHalf`).
4. **La tela pesa según su gramaje**: lo apoyado (cuello, hombros, pecho) casi no se mueve; se mueven
   ruedo, cintura y mangas. Movimiento fluido, sin brincos.
5. **Mostrar en vivo**: abrir Blender con `recursos/prendas-3d/vivo/vivo.py` antes de simular y revisar
   uno mismo (capturas de frente, lado y espalda) antes de avisar.
6. **Probar en el personalizador** antes de entregar: diseño arriba/medio/abajo en las 4 zonas, en blanco
   y negro, "Ver caminando", consola sin errores; medir de nuevo las piezas (zonas).
7. **Guardar el patrón** (JSON, SVG, PDF, diseño, tela, medidas) en `patrones/<prenda>/` y actualizar el
   README con lo nuevo que se resuelva.

## Flujo corto

1. Diseño `.yaml` (copiar `patrones/basica/diseno-basica.yaml`), tela (`garmentcode/vexa_180.yaml` u otra
   según gramaje), cuerpo `mean_male33`.
2. Simular con `garmentcode/run_vexa.py` (≈25 min en CPU; correr en segundo plano, vista en vivo).
3. `conversion/build_store.sh <tag> <nombre-vNN>` → modelo quieto, paso caminando y costuras.
4. `models.ts`: `model`, `walk`, `seams`, `knit`, `frame`, `pieces`. Nombre de archivo nuevo en cada
   cambio (el hosting guarda los `.glb` en caché 30 días).
5. Commit solo cuando el usuario lo pida (ver memoria del proyecto).
