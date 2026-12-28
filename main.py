import argparse
import os
import sys

import requests
from twilio.base.exceptions import TwilioException
from twilio.rest import Client


def required(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise ValueError(f"Falta la variable de entorno {name}.")
    return value


def coordinate(name, limit):
    try:
        value = float(required(name))
    except ValueError:
        raise ValueError(f"{name} debe ser una coordenada válida.") from None
    if not -limit <= value <= limit:
        raise ValueError(f"{name} está fuera de rango.")
    return value


def forecast():
    params = {
        "lat": coordinate("LATITUDE", 90),
        "lon": coordinate("LONGITUDE", 180),
        "appid": required("OPENWEATHER_API_KEY"),
        "exclude": "current,minutely,daily,alerts",
    }
    response = requests.get(
        "https://api.openweathermap.org/data/3.0/onecall",
        params=params,
        timeout=20,
    )
    response.raise_for_status()
    return response.json().get("hourly", [])[:12]


def has_adverse_weather(hours):
    return any(
        200 <= condition.get("id", 0) < 700
        for hour in hours
        for condition in hour.get("weather", [])
    )


def send_alert():
    client = Client(required("TWILIO_ACCOUNT_SID"), required("TWILIO_AUTH_TOKEN"))
    client.messages.create(
        from_=required("TWILIO_WHATSAPP_FROM"),
        to=required("WHATSAPP_TO"),
        body="¡Atención! Se esperan condiciones meteorológicas adversas en las próximas horas.",
    )


def main():
    parser = argparse.ArgumentParser(description="Consulta el pronóstico y envía alertas por WhatsApp.")
    parser.add_argument("--dry-run", action="store_true", help="No enviar mensajes.")
    args = parser.parse_args()
    try:
        hours = forecast()
        if not hours:
            print("La API no devolvió un pronóstico por horas.", file=sys.stderr)
            return 1
        if not has_adverse_weather(hours):
            print("No se prevén condiciones adversas en las próximas 12 horas.")
        elif args.dry_run:
            print("Se prevén condiciones adversas. No se envió ningún mensaje.")
        else:
            send_alert()
            print("Alerta enviada.")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except (requests.RequestException, TwilioException):
        print("No se pudo completar la solicitud. Revisa la configuración y el servicio.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
