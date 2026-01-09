from __future__ import annotations

import os
from dotenv import load_dotenv
from twilio.rest import Client


def send_whatsapp(message: str) -> None:
    load_dotenv()

    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_whatsapp = os.getenv("TWILIO_WHATSAPP_FROM")  # ejemplo: whatsapp:+14155238886
    to_whatsapp = os.getenv("WHATSAPP_TO")             # ejemplo: whatsapp:+573205945067

    if not all([account_sid, auth_token, from_whatsapp, to_whatsapp]):
        raise RuntimeError(
            "Faltan variables en .env. Revisa TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, "
            "TWILIO_WHATSAPP_FROM y WHATSAPP_TO"
        )

    client = Client(account_sid, auth_token)
    client.messages.create(
        from_=from_whatsapp,
        to=to_whatsapp,
        body=message,
    )
