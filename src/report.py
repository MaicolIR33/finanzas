from __future__ import annotations

from typing import Iterable


def _sum_by_type(movs: Iterable[dict], movement_type: str) -> float:
    total = 0.0
    for m in movs:
        if m.get("type") == movement_type:
            total += float(m.get("amount", 0))
    return total


def build_report(movs: list[dict]) -> str:
    ingresos = _sum_by_type(movs, "ingreso")
    gastos = _sum_by_type(movs, "gasto")
    saldo = ingresos - gastos

    lines = []
    lines.append("📊 *Reporte de Finanzas*")
    lines.append("")
    lines.append(f"✅ Ingresos: {ingresos:,.2f}")
    lines.append(f"❌ Gastos:   {gastos:,.2f}")
    lines.append(f"💰 Saldo:    {saldo:,.2f}")
    lines.append("")
    lines.append("🧾 Últimos movimientos:")

    last = movs[-5:] if len(movs) > 5 else movs
    if not last:
        lines.append("— (sin movimientos aún)")
    else:
        for m in reversed(last):
            t = "➕" if m["type"] == "ingreso" else "➖"
            lines.append(f"{t} {m['amount']:,.2f} - {m['description']} ({m['created_at']})")

    return "\n".join(lines)
