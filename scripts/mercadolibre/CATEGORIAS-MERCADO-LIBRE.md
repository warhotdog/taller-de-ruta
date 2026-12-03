# Mercado Libre: categorias, planilla y publicacion

Estado: **16 de 17 productos publicados en Mercado Libre** (planilla masiva
subida, aceptada y con los 2 pendientes corregidos desde el editor de ML).
Este archivo deja el mapa final de categorias y lo que falta.

## Las 13 categorias finales (hojas de la planilla)

Se eligen en **Central de sellers > Publicar > Publicar masivamente >
"Configurar planilla para crear publicaciones"**. Pestana **"Buscar
categorias"**, se escribe el termino, y se le da **"Agregar"** al resultado.
ML muestra la categoria como un *grupo* con un chevron: hay que **expandirlo**
con el chevron y agregar la **hoja** concreta que tenga boton "Agregar".

| # | Buscar | Hoja a agregar | Ruta completa | Sirve para |
|---|---|---|---|---|
| 1 | `soporte de celular para moto` | **Soportes para Celulares** | Celulares y Telefonía > Accesorios para Celulares > Colgantes y Soportes > Soportes para Celulares | kit antivibracion 360 + soporte impermeable con espejo |
| 2 | `punos para motos` | **Puños** | Accesorios para Vehículos > Refacciones para Motos > Chasis > Puños | punos universales 22-25 mm |
| 3 | `candados para motos` | **Candados de Discos** | Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Lingas y Candados > Candados > Candados de Discos | candado de disco con alarma |
| 4 | `candados para motos` | **De Seguridad** | Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Lingas y Candados > Lingas > De Seguridad | cable recordatorio |
| 5 | `emblemas para motos` | **Emblemas** | Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Emblemas | pack de calcomanias + calcomanias reflectivas |
| 6 | `llaveros para moto` | **Llaveros** | Ropa, Bolsas y Calzado > Accesorios de Moda > Llaveros | llavero de tela |
| 7 | `bolsas portaherramientas` | **Bolsas Portaherramientas** | Herramientas > Cajas y Organizadores > Bolsas Portaherramientas | bolsa de herramientas de cuero |
| 8 | `mochilas para motos` | **Mochilas** | Ropa, Bolsas y Calzado > Equipaje y Bolsas > Mochilas | mochila 25 L + bolsa de pierna |
| 9 | `alforjas para motos` | **Alforjas** | Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Alforjas | alforjas 36-58 L |
| 10 | `redes elasticas para motos` | **Redes Portabultos** | Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Redes Portabultos | red elastica porta carga |
| 11 | `protectores de manos moto` | **Protectores de Manos** | Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Protectores de Manos | protector de manos (handguards) |
| 12 | `fundas para vehiculos moto` | **Fundas para Vehículos** | Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Fundas para Vehículos | cubre moto impermeable |
| 13 | `fundas para asientos de moto` | **Fundas para Asientos** | Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Fundas para Asientos | cubre de asiento impermeable |

> **Ojo con "Mototools".** ML tiene una categoria "Mototools" que es
> *Herramientas > Herramientas Eléctricas > Lijado, Desbaste* (herramienta
> electrica). NO sirve para mochilas, alforjas ni fundas: los atributos
> obligatorios (tipo de alimentacion, voltaje, fuente de alimentacion) no tienen
> sentido y ML penaliza la ubicacion.

## Producto -> hoja (los 16 publicados)

| Producto | Precio MXN | Hoja |
|---|---|---|
| Candado de Disco para Moto con Alarma | 449 | Candados de Discos |
| Cable Recordatorio para Candado de Disco | 129 | De Seguridad |
| Pack Calcomanias para Moto y Casco | 149 | Emblemas |
| Calcomanias Reflectivas para Moto y Casco | 149 | Emblemas |
| Llavero de Tela para Llaves de Moto | 149 | Llaveros |
| Kit Soporte Celular Moto Antivibracion 360 | 599 | Soportes para Celulares |
| Soporte Celular Moto Impermeable con Espejo | 469 | Soportes para Celulares |
| Bolsa de Herramientas para Moto Enrollable | 349 | Bolsas Portaherramientas |
| Punós Universales para Moto 22-25 mm | 349 | Puños |
| Cubre Moto Impermeable con Hebilla | 599 | Fundas para Vehículos |
| Cubre de Asiento para Moto Impermeable | 299 | Fundas para Asientos |
| Mochila Impermeable para Moto 25 L | 1699 | Mochilas |
| Bolsa Impermeable para la Pierna de Moto | 299 | Mochilas |
| Alforjas Impermeables para Moto 36-58 L | 1599 | Alforjas |
| Red Elastica para Moto con Ganchos 30x30 cm | 199 | Redes Portabultos |
| Protector de Manos para Moto Universal | 499 | Protectores de Manos |

**Pendiente (1):** `Cepillo Limpiador de Cadena para Moto 3 Caras` ($179) no
tiene categoria adecuada en esta tanda. La categoria que le corresponde es
`Accesorios para Vehículos > Acc. para Motos y Cuatrimotos > Accesorios para
motos > Universales`. Para publicarlo: agregar esa categoria, **descargar una
planilla nueva**, llenar la hoja y volver a subir.

## Como se lleno la planilla

`tools/llenar-planilla-ml.py` (copia en el repo: `scripts/mercadolibre/llenar-planilla-ml.py`).

```
python store/scripts/mercadolibre/llenar-planilla-ml.py \
       mercadolibre/Publicar-plantilla.xlsx mercadolibre/Publicar-llena.xlsx
```

Aprendizajes de la plantilla de ML (importantes si se vuelve a llenar):

- Cada hoja tiene **columnas distintas**. Las columnas se localizan por
  **nombre de encabezado**, no por letra.
- Los datos empiezan en la **fila 8** en las hojas con "Código de catálogo ML"
  (la fila 7 es de instrucciones) y en la **fila 7** en las demas.
- Las columnas con **lista desplegable** solo aceptan valores de la lista (la
  lista esta en la hoja `extra info`). El script valida cada valor.
- **`Código universal de producto`**: si la columna NO tiene lista desplegable,
  ML la valida como GTIN numerico de 8-14 digitos y rechaza el texto
  "El producto no tiene código registrado" (asi fallo la hoja "Soportes para
  Celulares"). En ese caso se deja **vacio**. Si tiene lista, si se escribe el
  texto.
- La columna **Fotos** viene con una FORMULA (dice "este producto cuenta con
  las imagenes del catalogo"). Se **reemplaza** por las URLs propias separadas
  por `;`. Las formulas que si deja ML (Cargo por venta, BUYBOX_FORMULA) no se
  tocan.
- La columna **Cantidad de caracteres** tambien viene con formula; se escribe
  el numero de caracteres del titulo.
- Hay que **borrar los placeholders** del archivo de ejemplo: `Seleccionar` y
  `Escribe o elige un valor` en las celdas que no se llenan (ML los rechaza),
  y los hipervinculos de la fila de instrucciones.
- La **Marca** (`Taller de Ruta`) no aparece en la lista desplegable de algunas
  hojas (ML solo sugiere marcas de catalogo). En ML la marca es texto libre y
  si se acepta.

## Cuando ML rechaza 2 productos: el editor masivo

ML manda un correo **"Creaste algunas publicaciones, pero te quedan productos
por revisar"** con un boton **"Revisar y publicar"** que abre
`vendedores.mercadolibre.com.mx/bulk-manager?draftId=<id>`. Ahi se ven las
pestanas **Procesados / Con errores o incompletos / Listos para publicar /
Publicados** y se corrige celda por celda (el mismo error aparece con el
icono rojo y su tooltip). Despues: seleccionar las filas -> **Publicar
productos**.

Trucos de ese editor:

- El campo se borra con `focus()` + `select()` en el input y luego la tecla
  `Delete`. Un `fill` con "" no lo registra.
- Las validaciones se recalculan al guardar: recargar para ver el estado real.
- **Cada planilla se puede subir una sola vez**, asi que si se quiere volver a
  subir hay que descargar una planilla nueva (y volver a elegir las categorias).

## Estado de las publicaciones

ML deja los anuncios nuevos **"Inactiva"** con el aviso *"La pausamos
temporalmente porque estamos verificando que tu foto se haya cargado
correctamente"* y **"Pendientes por corregir / Inactivas por incumplir
políticas"**. Es la revision estandar de ML para anuncios de una cuenta
nueva: se activan solos cuando aprueba las fotos. Las fotos sirven desde
`https://store-lake-iota.vercel.app/mercadolibre/fotos/` (48 URLs verificadas
con HTTP 200), no hizo falta subirlas al Gestor de fotos.

Comision que ML muestra por anuncio (es la que se descuenta de la venta):
$15.48 en el cable de $129, $89.85 en el kit de $599, $70.35 en el soporte
de $469. Es la comision clasica de ML (15%), no un costo extra.

## Fotos

Las 51 fotos estan servidas en `https://store-lake-iota.vercel.app/mercadolibre/fotos/`
y se referencian por URL directo en la columna Fotos (ML las descarga). No hizo
falta subirlas al Gestor de fotos.

## Decisiones de los datos

- **Titulo con marca real**, <=60 caracteres (limite de las hojas de catalogo):
  "... Taller de Ruta".
- **Codigo universal**: "El producto no tiene codigo registrado" (los
  proveedores no dan EAN).
- **Descripcion**: se eliminaron los datos de contacto (WhatsApp, correo) y el
  plazo viejo 7-15 dias; ahora cierra con "Plazo de entrega de 8 a 18 dias
  habiles".
- **Garantia**: 3 meses, del vendedor.
- **Envio**: "Mercado Envios". "Ofreces envio gratis" solo en los dos productos
  de mas de $999 (mochila 1699 y alforjas 1599), que es donde el envio ya va
  incluido en el precio. En los demas, "A cargo del comprador".
- **Sin marcas de terceros** ni en titulo, descripcion ni fotos.

## Aviso importante: Mercado Envios y el envio desde China

ML solo ofrece "Mercado Envios" y calcula el costo de envio con el peso y las
medidas declaradas: para el llavero de $149 el comprador paga **$3.38** de
envio, pero el costo real de mandar ese producto desde China a Mexico es
**$149**. Ademas, Mercado Envios exige despachar desde una direccion nacional:
hoy el flujo real es AliExpress -> cliente final, que Mercado Envios no cubre.

Antes de dejar las publicaciones activas hay que decidir:

1. **Almacen local en Mexico** (stock importado y reenviado): ahi si aplica
   Mercado Envios con su guia.
2. **"Ofreces envio gratis" + precio de venta mas alto** para absorber el envio
   real.
3. **Dejar las publicaciones en pausa** y reactivarlas cuando haya ruta de
   entrega compatible (ML permite pausar y reactivar sin perder el anuncio).

Ojo: los 2 soportes de celular quedaron con "Ofreces envio gratis" (ML lo
puso por defecto al corregir el GTIN) y los otros 14 con "A cargo del
comprador". Conviene igualarlos.
