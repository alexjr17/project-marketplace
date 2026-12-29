# Precios de los planes del servicio (propuesta del 2026-12-28)

Reemplaza los precios provisionales de `api/database/seeders/data/plataforma/plans.php`, que se pusieron sin cálculo.
Dólar a $3.450 (TRM de diciembre de 2026: entre $3.386 y $3.517).

## 1. Lo que cuesta atender cada licencia al mes

| Concepto | Tienda | Tienda + Social | Negocio | Completo | De dónde sale |
|---|---|---|---|---|---|
| Hosting (parte del servidor) | 15.000 | 15.000 | 20.000 | 25.000 | Hostinger Cloud Startup renueva a USD 25,99/mes (≈ $90.000) y aguanta unas 8 a 10 tiendas activas; más disco y fotos en los planes grandes |
| IA de textos y chat | 0 | 20.000 | 40.000 | 80.000 | Groq de pago: ≈ $10 por respuesta con el catálogo en contexto × respuestas incluidas (2.000 / 4.000 / 8.000) |
| IA de fotos (personalizador, colecciones) | 0 | 0 | 0 | 15.000 | ≈ 100 fotos al mes a ≈ USD 0,04 |
| Soporte y mantenimiento (su tiempo) | 25.000 | 50.000 | 75.000 | 125.000 | 0,5 / 1 / 1,5 / 2,5 horas al mes a $50.000 la hora |
| **Costo total** | **40.000** | **85.000** | **135.000** | **245.000** | |

- Hoy la IA usa la cuenta gratis de cada licencia y cuesta $0. Se cuenta igual porque, cuando haya más clientes, la va a pagar usted.
- La hora a $50.000 es una tarifa media de desarrollador independiente en Colombia (rango de $35.000 a $75.000).
- El cobro por la pasarela de pago (≈ 3,5 %) se suma aparte.
- Lo que paga el cliente por su cuenta: el dominio (≈ $60.000 al año), la comisión de su pasarela y los mensajes de marketing de WhatsApp que envíe.

**Piso de precio** (precio mínimo para ganar el 50 % después de la pasarela): costo ÷ 0,465.

| | Tienda | Tienda + Social | Negocio | Completo |
|---|---|---|---|---|
| Piso de precio | 86.000 | 183.000 | 290.000 | 527.000 |

## 2. Lo que cobra la competencia (al mes)

| Lo que incluye | Competencia | Precio |
|---|---|---|
| Tienda en línea | Tiendanube: Básico $33.900 / Tiendanube $74.900 / Avanzado $249.900 | Shopify Basic ≈ USD 25 (≈ $87.000) **+ 2 % de cada venta** (en Colombia no hay Shopify Payments) |
| Chat de WhatsApp con IA | Atendio USD 49–99 ($170.000–$340.000) · Leadsales USD 97 + 87 por la IA (≈ $635.000) · Treble desde USD 399 | |
| POS | Alegra POS: Pyme $79.900 / Pro $139.900 | |
| Personalizador de producto | Zakeke ≈ USD 70–150 ($240.000–$520.000) + 1,5–1,9 % de cada venta | |

Si el cliente arma lo mismo con varias herramientas:
- **Tienda + Social:** ≈ $250.000 o más (Tiendanube + Atendio).
- **Negocio:** ≈ $330.000 o más (lo anterior + Alegra POS).
- **Completo:** ≈ $600.000 o más (lo anterior + Zakeke), y todavía sin la parte de fábrica.

## 3. Precios propuestos

| Plan | Mes | Año (15 % de descuento) | Montaje (una vez; gratis si paga el año) | Precio de fundador (primeros 10 clientes, 12 meses) |
|---|---|---|---|---|
| Tienda | **$79.900** | $814.900 | $200.000 | $55.900 |
| Tienda + Social (recomendado) | **$179.900** | $1.834.900 | $250.000 | $125.900 |
| Negocio | **$289.900** | $2.956.900 | $300.000 | $199.900 |
| Completo | **$489.900** | $4.996.900 | $500.000 | $339.900 |

Por qué estos precios:
- **Tienda, $79.900.** Casi igual al plan medio de Tiendanube y debajo de Shopify, que además cobra el 2 % de cada venta. No se compite con el Básico de $33.900: con su tiempo de soporte se perdería plata.
- **Tienda + Social, $179.900.** Es el plan que más le conviene vender. Cuesta menos que una tienda más un chat con IA por separado, y la IA conoce el catálogo y vende sola.
- **Negocio, $289.900.** Más barato que tienda + chat + Alegra POS, y con un solo inventario para el local y la tienda en línea.
- **Completo, $489.900.** Debajo de la suma de herramientas. Además, ninguna competencia trae fábrica y personalizador 3D juntos. Es para marcas que producen, no para tiendas pequeñas.
- **Montaje.** Cubre las horas de dejar cada licencia lista: 4 / 5 / 6 / 10 horas.
- **Precio de fundador.** Sigue la idea original de empezar barato para conseguir las primeras ventas. Todos los precios de fundador quedan por encima del costo (el Completo gana poco: ≈ 24 %). Dura 12 meses y luego pasa al precio normal. Así no queda amarrado a un precio que le hace perder plata.
- **Topes de IA.** Si el cliente los pasa, cada 1.000 respuestas extra cuestan $20.000 (le cuestan ≈ $10.000).

### Cobro
- Dos formas: enlace de Wompi de un solo uso desde la tarjeta del plan (con la comisión de Wompi —2,65 % + $700 + IVA— sumada si se quiere) o coordinar el pago directo por WhatsApp (transferencia, sin comisión). Desde $800.000 se sugiere coordinar.
- Pago anual: 15 % de descuento (se dejó en 15 y no 20 porque el precio ya es económico), sin puesta en marcha y con la portada de la tienda diseñada a su gusto sin costo.

## 4. Cuántos clientes necesita

- **Para cubrir el servidor y sus horas:** 10 clientes en Tienda + Social a precio de fundador ≈ $1.260.000 al mes. Su costo es ≈ $890.000 (servidor, IA y ≈ 10 horas de soporte), así que le queda ≈ $370.000 al mes.
- **A precio normal:** los mismos 10 dejan ≈ $1.800.000 al mes y le quedan ≈ $900.000 al mes. Las horas de soporte ya están contadas en el costo.

## 5. Lo que hay que vigilar

- **IVA.** Si sus ingresos pasan de 3.500 UVT al año (≈ $183 millones en 2026), queda responsable de IVA y los precios llevan 19 % adicional. Al principio no aplica.
- **Servidor.** Medir cuántas tiendas aguanta el Cloud Startup (4 GB de RAM). Al pasar de unas 10 activas, subir de plan, y repartir ese costo en la tabla del punto 1.
- **Horas reales.** Medir las horas de soporte reales por cliente durante los primeros 3 meses. Si son más que las del punto 1, subir el precio o cobrar el soporte extra.
- **Respuestas de IA.** Revisar cada trimestre cuántas respuestas de IA gasta cada plan.

Fuentes: [Tiendanube Colombia: precios 2026](https://www.tiendanube.com/blog/precio-tiendanube/) · [Shopify Colombia 2026 (orbitlabco)](https://orbitlabco.com/recursos/cuanto-cuesta-shopify-colombia/) · [Shopify Basic en Colombia (consultorseo)](https://consultorseo.info/blog/funciones-shopify-basic/) · [Alegra POS: precios](https://www.alegra.com/colombia/pos/precios/) · [Leadsales: precios (atendio)](https://atendio.co/blog/leadsales-precios-y-alternativas) · [Leadsales vs Treble](https://atendio.co/blog/leadsales-vs-treble) · [Zakeke: precios (Capterra)](https://www.capterra.com/p/162400/Zakeke/pricing/) · [Zakeke: precios (Fibbl)](https://fibbl.com/zakeke-pricing/) · [Hostinger Cloud Startup 2026](https://host-compass.com/en/blog/hostinger-cloud-startup-review) · [Precios de Hostinger 2026](https://www.stackscored.com/blog/hostinger-pricing-2026/) · [Tarifa de independiente (ColombiaMove)](https://colombiamove.com/herramientas/tarifa-independientes) · [Tarifas de desarrolladores en Colombia (Lemon.io)](https://lemon.io/rate-calculator/colombia/) · [TRM de diciembre de 2026](https://www.dolar-colombia.com/2026-12-25)
