# Patrón: camiseta oversize (modelo de la tienda `camiseta-oversize-v11`)

Hecho con GarmentCode sobre el cuerpo promedio masculino (brazos a ~33°), jersey de 230 g/m² (`tela-230g.yaml`).

## Medidas que se decidieron

- **Cuerpo:** `shirt.width: 1.2` (pecho 123 cm de contorno, ~20 cm de holgura), `shirt.length: 1.7`
  (largo de espalda 74 cm). El ancho del panel hace el **hombro caído** (~11 cm sobre el brazo).
- **Manga ancha y recta** (lo que distingue a una oversize): bíceps 43 cm y boca 45,5 cm de contorno
  (`connecting_width: 0.9` = sisa amplia, `end_width: 1.06`, `length: 0.18`, `sleeve_angle: 50`).
  - Solo subir `end_width` abre la boca y deja el bíceps angosto → manga acampanada (no oversize).
  - El bíceps crece con `connecting_width` (sisa); `end_width` ≈ 1,05 deja la boca apenas mayor (recta).
- **Cuello:** el mismo de la básica (`CrewNeckHalf`).

Conversión: `GARMENT=oversize REST=.../reposo-oversize.npy WALKF=.../walk-oversize.npy conversion/build_store.sh gco camiseta-oversize-vNN`.
