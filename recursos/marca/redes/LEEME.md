# Kit de perfiles de redes — TOCLEX (marca)

Es de la marca, no de una colección: logo oficial (`web/public/brand`), colores del brand board
(Charcoal #1F1D1E, Off-White #F3F3EE, Graphite #747474, Elegant Lime #ABD04C), Inter y el eslogan «Hazlo tuyo».
No usa IA. Todo sale del script `plantillas/build_kit.py`.

## Qué archivo va en cada red

| Archivo | Red | Dónde se sube |
|---|---|---|
| `perfil-toclex-oscura.png` (1080×1080) | Instagram, TikTok, Facebook, WhatsApp Business | Foto de perfil. Recomendada: la oscura en las cuatro redes, para que se reconozca igual en todas |
| `perfil-toclex-clara.png` (1080×1080) | Cualquiera | Alternativa clara (por ejemplo, si el fondo de la portada es oscuro) |
| `destacada-<tema>-oscura.png` (1080×1920) | Instagram | Perfil → mantener presionada la destacada → Editar destacada → Editar portada → elegir la imagen. Temas: colecciones, como-comprar, tallas, envios, clientes, personaliza |
| `destacada-<tema>-clara.png` | Instagram | Juego claro, por si se prefiere. Usar un solo juego (todas oscuras o todas claras) |
| `portada-facebook-toclex.png` (1640×624) | Facebook (página) | Página → Editar foto de portada → Subir foto |
| `portada-whatsapp-business-toclex.jpg` (1920×1080) | WhatsApp Business | App → Ajustes → Herramientas para la empresa → Perfil de empresa → foto de portada |

El nombre de cada destacada (Colecciones, Cómo comprar, Tallas, Envíos, Clientes, Personaliza) se escribe en Instagram, no va en la imagen.

## Medidas usadas (revisadas en diciembre de 2026)

- Foto de perfil: 1080×1080. Las redes la recortan en círculo; el ícono queda dentro del círculo con margen y se lee a 110 px.
- Destacadas: historia 1080×1920. Instagram muestra el círculo central (el cuadro de 1080 entre y=420 y y=1500). El ícono va en el centro, en un cuadro de 640×640.
- Facebook: 1640×624 (el doble de 820×312, lo que se ve en computador). En el celular se ve 640×360, que recorta los lados: lo importante queda en la franja central x 280–1360, y 132–492. La esquina inferior izquierda queda libre porque ahí cae la foto de perfil.
- WhatsApp Business: WhatsApp no publica una medida oficial para la portada. Las guías de 2026 dan 16:9 (1211×681 o 1920×1080). Se entrega en 1920×1080 con el contenido en la parte superior central, y el tercio de abajo queda libre por si la foto de perfil lo tapa. Revisa cómo se ve en la app después de subirla.

## Plantillas para las imágenes de IA (fondo e íconos)

Las portadas y las destacadas también pueden llevar imágenes hechas aparte con IA. El script les pone encima el logo y los textos exactos:

- Guías con las zonas marcadas: `plantillas/guia-portada-facebook-1640x624.png`, `plantillas/guia-portada-whatsapp-1920x1080.png` y `plantillas/guia-destacada-1080x1920.png`.
- **Fondo de Facebook**: imagen a sangre de 1640×624 o más grande, en la misma proporción. El detalle va hacia los bordes y el centro (la franja segura) tiene que quedar calmo y oscuro, porque encima van el logo claro, «HAZLO TUYO» y toclex.com, con un velo oscuro. Sin textos ni logos dentro de la imagen.
- **Fondo de WhatsApp**: 16:9 (1920×1080) con la misma regla. Lo calmo va en la parte superior central.
- **Íconos de las destacadas**: un PNG cuadrado por tema con fondo transparente, que se ve bien sobre #1F1D1E (juego oscuro) o #F3F3EE (juego claro). Se nombran `colecciones.png`, `como-comprar.png`, `tallas.png`, `envios.png`, `clientes.png` y `personaliza.png`. Si un juego necesita su propia versión, se nombra `<tema>-oscura.png` o `<tema>-clara.png`. Se colocan en el cuadro central de 640×640.

## Cómo regenerar

Requiere Python con Pillow y Google Chrome instalado.

```bash
cd D:/laragon/www/project-marketplace/recursos/marca/redes/plantillas
python build_kit.py                                  # todo: versión gráfica sin imágenes
python build_kit.py --solo facebook --fondo-facebook ruta/fondo-fb.jpg --foco-facebook "50% 40%"
python build_kit.py --solo whatsapp --fondo-whatsapp ruta/fondo-wa.jpg
python build_kit.py --solo destacadas --iconos ruta/carpeta-iconos
python build_kit.py --solo guias
python preview.py                                    # hoja de revisión: recorte circular, 110 px, franja segura
```

- `--foco-*` mueve el punto de recorte del fondo (posición CSS).
- Con fondo, la portada de Facebook sale en JPG (`portada-facebook-toclex.jpg`) y se borra el PNG. Sin fondo, pasa al revés.
- Los temas que no tengan ícono en la carpeta conservan el ícono de línea del kit.
- La hoja de revisión se guarda en la carpeta temporal de la sesión (`.../scratchpad/ng/kit-redes.jpg`). Si se usa en otra máquina, cambia la ruta `NG` en `preview.py`.
