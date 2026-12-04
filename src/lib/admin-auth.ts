/**
 * Autorizacion de los endpoints internos de pedidos.
 *
 * `/api/pedidos` expone datos personales del cliente (nombre, telefono y
 * direccion de entrega). Sin proteccion cualquiera que conozca la URL puede
 * leerlos, asi que en produccion exigimos un token.
 *
 * El token se toma de `ORDERS_API_TOKEN`. Si la variable NO esta definida la
 * API queda abierta, que es lo comodo en desarrollo.
 */

import { timingSafeEqual } from "node:crypto";

export const ORDERS_TOKEN_HEADER = "x-orders-token";

function safeEqual(a: string, b: string): boolean {
  const left = Buffer.from(a);
  const right = Buffer.from(b);

  if (left.length !== right.length) return false;

  return timingSafeEqual(left, right);
}

/** `true` si la peticion viene autorizada. */
export function isAuthorized(request: Request): boolean {
  const expected = process.env.ORDERS_API_TOKEN?.trim();

  // Sin token configurado (desarrollo) la API queda abierta.
  if (!expected) return true;

  const url = new URL(request.url);
  const header = request.headers.get(ORDERS_TOKEN_HEADER);
  const query = url.searchParams.get("token");
  const authorization = request.headers.get("authorization");
  const bearer =
    authorization && authorization.toLowerCase().startsWith("bearer ")
      ? authorization.slice(7).trim()
      : null;

  const given = header ?? query ?? bearer;

  if (typeof given !== "string" || given.length === 0) return false;

  return safeEqual(given, expected);
}
