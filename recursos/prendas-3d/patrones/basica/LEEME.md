# Patrón: camiseta básica (modelo de la tienda `camiseta-basica-v14`)

Hecho con GarmentCode sobre el cuerpo promedio masculino (`cuerpo-medidas.yaml`: pecho 103, cintura 89,
cadera 103, alto 179 cm), con los brazos a ~33° del cuerpo.

- `basica_specification.json`: el patrón completo (piezas, curvas y costuras) que lee GarmentCode.
- `basica_pattern.svg` / `.png`: dibujo de las piezas.
- `basica_print_pattern.pdf` / `.svg`: para imprimir a escala real y cortar tela.
- `diseno-basica.yaml`: los parámetros del diseño (los que se ajustan para otra versión).

## Medidas que se decidieron

- **Cuello redondo** de confección (`CrewNeckHalf`, agregado a GarmentCode): 17 cm de ancho, baja 8 cm
  adelante y 2,3 cm atrás; frente y espalda llegan perpendiculares al hombro (un solo óvalo).
- **Cuerpo:** ancho 1,08 (holgura de básica sobre el pecho), largo a la cadera.
- **Manga corta:** cortada para el brazo que cuelga (ángulo 50), ~25 cm de pieza; holgura pequeña y
  pareja: bíceps 14,7 cm y borde 14,3 cm por mitad de manga (sisa 0,25, borde 0,97). Más ancha solo
  abajo queda "murciélago"; bajar mucho la sisa (0,35) también.
- **Tela:** jersey de algodón de 180 g/m² (`tela-180g.yaml`).

Para otra talla o prenda: copiar `diseno-basica.yaml`, cambiar valores y correr
`garmentcode/run_vexa.py` (ver el README de `prendas-3d`).
