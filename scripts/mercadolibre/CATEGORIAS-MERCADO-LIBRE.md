# Categorias que hay que agregar en la planilla de Mercado Libre

La pestana **"Configurar planilla para crear publicaciones"** tiene una hoja por
categoria. Si solo agregas una, la plantilla descargada trae una sola hoja y
solo puedes publicar los productos de esa categoria.

Estos son los **11 pedidos** que debes agregar. En cada uno: escribes el termino
de busqueda en el buscador y le das **"Agregar"** al resultado que te salga.

| # | Buscar este texto | Agregar esta categoria | Sirve para |
|---|---|---|---|
| 1 | `moto` | **Mototools** | candado, llavero, red, cepillo, cubre punos, punos, cubre moto, cubre asiento, bolsa pierna |
| 2 | `soporte de celular para moto` | **Soportes para Celulares** | kit antivibracion 360 |
| 3 | `carcasas y fundas para celulares` | **Carcasas y fundas para celulares** | soporte impermeable con espejo |
| 4 | `punos de moto` | **Puños para motos** | punos universales 22 y 25 mm |
| 5 | `maletas laterales y mochilas para motos` | **Maletas laterales y mochilas para motos** | alforjas 36-58 L y mochila 25 L |
| 6 | `candados para vehiculos` | **Candados para bicicletas y motos** | candado de disco y cable recordatorio |
| 7 | `calcomanias para moto` | **Calcomanías fluorescentes decorativas** | stickers reflectivos |
| 8 | `red elastica moto` | **Redes elásticas para motos y cuatrimotos** | red porta carga |
| 9 | `fundas para moto` | **Fundas para vehículos** | cubre moto y cubre de asiento |
| 10 | `bolsas portaherramientas` | **Bolsas portaherramientas** | bolsa de herramientas |
| 11 | `llaveros para moto` | **Repuestos para motos** (o Mototools) | llavero de tela |

## Despues

1. Cuando los tengas agregados, el panel debe decir **"11 categorías"** (o mas).
2. Presiona **"Descargar planilla"**. Se baja un `Publicar-<fecha>.xlsx`.
3. **Avisame** y yo:
   - lleno las 11 hojas con los 17 productos (titulo con la marca "Taller de
     Ruta", condicion, codigo universal, fotos, SKU, stock, precio, descripcion,
     forma de envio y garantia),
   - subo las 51 fotos al Gestor de fotos de ML (ya estan publicadas en
     `store-lake-iota.vercel.app/mercadolibre/fotos/`),
   - y subo la planilla ya llena.

## Lo que ya esta listo

| Archivo | Que es |
|---|---|
| `mercadolibre/listing.json` | Los 17 productos con titulo de ML (<=60 car.), categoria, precio, stock, peso, dimensiones y descripcion completa con specs y preguntas frecuentes |
| `mercadolibre/fotos/` | 51 fotos (3 por producto: principal, detalle y con fondo oscuro) |
| `mercadolibre/FICHAS-MERCADO-LIBRE.md` | Las fichas en texto, para pegar a mano si prefieres |
| `mercadolibre/planilla-productos.csv` | Los mismos datos en CSV |
| `tools/llenar-planilla-ml.py` | El script que llena la plantilla de ML automaticamente |

## Decisiones que ya estan tomadas en los datos

- **Titulo con marca real.** Mercado Libre pide poner la marca cuando el
  producto es generico. La nuestra es **Taller de Ruta**, y asi queda en todos
  los titulos.
- **Codigo universal.** Nuestros proveedores no dan EAN/UPC, asi que va el
  valor valido de la propia plantilla: *"El producto no tiene codigo
  registrado"*. Si mas adelante consigues el EAN del proveedor, se cambia esa
  celda y ML te rellena la ficha sola desde su catalogo.
- **Envio.** "Mercado Envios" + "Ofreces envio gratis" con el peso y las
  dimensiones de cada pieza. **Aqui si hay que revisar a mano**: los pesos y
  medidas son estimados y Mercado Envios calcula el costo con esos numeros.
  Cuando recibas el producto, pesalo y midelo y ajustalos.
- **Garantia.** 3 meses, vendedor.
- **Sin marcas de terceros** ni en el titulo ni en la descripcion ni en las
  fotos: es lo que puede hacer que te bloqueen la cuenta.
