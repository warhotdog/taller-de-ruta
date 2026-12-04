/**
 * Backend de pedidos sobre Vercel Blob.
 *
 * POR QUE EXISTE: en produccion el filesystem del proyecto es de SOLO LECTURA,
 * asi que los pedidos se escribian en `/tmp`, que es efimero: un pedido pagado
 * se perdia en el siguiente redeploy (o si la peticion caia en otra
 * instancia). Blob es el unico almacenamiento que sobrevive al redeploy.
 *
 * Un pedido por blob (`pedidos/<id>.json`): dos ventas simultaneas no se
 * pisan entre si, porque cada una escribe su propio objeto. Escribir y leer
 * el archivo completo seria una carrera de lectura-modificacion-escritura.
 *
 * El archivo local (`data/orders.jsonl`) se sigue usando en desarrollo.
 */

import { get, list, put, type GetBlobResult } from "@vercel/blob";

/** Prefijo de los blobs de pedidos dentro del store. */
const PREFIX = "pedidos/";

/** Maximo de pedidos que se listing en una llamada. */
const MAX_BLOBS = 500;

function token(): string | undefined {
  return process.env.BLOB_READ_WRITE_TOKEN;
}

function storeId(): string | undefined {
  return process.env.BLOB_STORE_ID;
}

/** ¿Hay un Blobstore configurado? */
export function blobEnabled(): boolean {
  return Boolean(token() && storeId());
}

function blobPath(id: string): string {
  return `${PREFIX}${id}.json`;
}

/** Escribe (o sobreescribe) un pedido. */
export async function blobPutOrder(order: {
  id: string;
  [key: string]: unknown;
}): Promise<void> {
  await put(blobPath(order.id), JSON.stringify(order, null, 2), {
    access: "private",
    addRandomSuffix: false,
    allowOverwrite: true,
    contentType: "application/json",
    token: token(),
    storeId: storeId(),
  });
}

/** Lee el cuerpo de un blob como texto (vacio si el blob no tiene cuerpo). */
async function readText(result: GetBlobResult): Promise<string> {
  if (result.statusCode !== 200 || !result.stream) return "";

  return new Response(result.stream).text();
}

/** Lee un pedido crudo. Regresa `undefined` si no existe. */
export async function blobFetchOrder(
  id: string,
): Promise<unknown | undefined> {
  try {
    const result = await get(blobPath(id), {
      access: "private",
      token: token(),
      storeId: storeId(),
    });

    if (!result) return undefined;

    const text = await readText(result);
    return JSON.parse(text) as unknown;
  } catch (error) {
    // 404 / no encontrado: no hay pedido con ese id.
    const message = String((error as Error)?.message ?? error).toLowerCase();
    if (message.includes("not found") || message.includes("404")) {
      return undefined;
    }
    throw error;
  }
}

/** Lee todos los pedidos crudos (sin normalizar). */
export async function blobFetchOrders(): Promise<unknown[]> {
  const result = await list({
    prefix: PREFIX,
    limit: MAX_BLOBS,
    token: token(),
    storeId: storeId(),
  });

  const orders: unknown[] = [];

  for (const blob of result.blobs) {
    try {
      const single = await get(blob.pathname, {
        access: "private",
        token: token(),
        storeId: storeId(),
      });
      if (!single) continue;
      orders.push(JSON.parse(await readText(single)) as unknown);
    } catch {
      // Si un blob falló, se sigue con los demas: un pedido corrupto no debe
      // dejar de mostrar los demas.
    }
  }

  return orders;
}
