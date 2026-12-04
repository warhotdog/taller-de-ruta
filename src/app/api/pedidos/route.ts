import { NextResponse } from "next/server";

import { isAuthorized } from "@/lib/admin-auth";
import { listOrders, ORDER_STATUSES, type OrderStatus } from "@/lib/orders";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/**
 * Panel de pedidos (operacion interna).
 *
 * GET /api/pedidos            -> todas las ordenes (mas recientes primero)
 * GET /api/pedidos?estado=paid&limite=20 -> filtradas
 *
 * En produccion exige el token de operacion (`ORDERS_API_TOKEN`), porque la
 * respuesta trae nombre, telefono y direccion del cliente.
 */
export async function GET(request: Request) {
  try {
    if (!isAuthorized(request)) {
      return NextResponse.json({ error: "No autorizado." }, { status: 401 });
    }

    const url = new URL(request.url);
    const estadoParam = url.searchParams.get("estado");
    const limiteParam = url.searchParams.get("limite");

    let status: OrderStatus | undefined;
    if (estadoParam) {
      if (!(ORDER_STATUSES as readonly string[]).includes(estadoParam)) {
        return NextResponse.json(
          {
            error: "Estado no valido.",
            estados: ORDER_STATUSES,
          },
          { status: 400 },
        );
      }
      status = estadoParam as OrderStatus;
    }

    const limite = limiteParam === null ? undefined : Number(limiteParam);
    if (limite !== undefined && !Number.isFinite(limite)) {
      return NextResponse.json(
        { error: "El limite debe ser un numero." },
        { status: 400 },
      );
    }

    const orders = await listOrders({
      status,
      limit: limite !== undefined && limite >= 0 ? limite : undefined,
    });

    return NextResponse.json({
      total: orders.length,
      orders,
    });
  } catch (error) {
    console.error("[api/pedidos] Error listando ordenes:", error);
    return NextResponse.json(
      { error: "No se pudieron leer los pedidos." },
      { status: 500 },
    );
  }
}
