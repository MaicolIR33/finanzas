from __future__ import annotations

from storage import add_movement, list_movements, clear_all
from report import build_report

# WhatsApp es opcional por si todavía no configuras Twilio
try:
    from whatsapp import send_whatsapp
    WHATSAPP_AVAILABLE = True
except Exception:
    WHATSAPP_AVAILABLE = False


def menu() -> None:
    while True:
        print("\n=== FINANZAS ===")
        print("1) Agregar ingreso")
        print("2) Agregar gasto")
        print("3) Ver reporte (en consola)")
        print("4) Enviar reporte por WhatsApp")
        print("5) Borrar todo (reset)")
        print("0) Salir")

        option = input("Elige una opción: ").strip()

        if option == "1":
            amount = float(input("Monto del ingreso: ").strip())
            desc = input("Descripción: ").strip()
            add_movement("ingreso", amount, desc)
            print("✅ Ingreso guardado.")

        elif option == "2":
            amount = float(input("Monto del gasto: ").strip())
            desc = input("Descripción: ").strip()
            add_movement("gasto", amount, desc)
            print("✅ Gasto guardado.")

        elif option == "3":
            movs = list_movements()
            print("\n" + build_report(movs))

        elif option == "4":
            movs = list_movements()
            msg = build_report(movs)
            if not WHATSAPP_AVAILABLE:
                print("⚠️ WhatsApp no está disponible aún (Twilio/.env). Igual te muestro el reporte:")
                print("\n" + msg)
            else:
                send_whatsapp(msg)
                print("📲 Reporte enviado por WhatsApp.")

        elif option == "5":
            confirm = input("¿Seguro? escribe SI para borrar todo: ").strip().upper()
            if confirm == "SI":
                clear_all()
                print("🗑️ Datos borrados.")
            else:
                print("Cancelado.")

        elif option == "0":
            print("Chao 👋")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
