# WeatherAlert-Notifier

Script de Python que consulta las próximas 12 horas con OpenWeather One Call y envía una alerta por WhatsApp mediante Twilio cuando detecta lluvia, nieve o tormentas.

## Instalación

Requiere Python 3, una clave con acceso a One Call API 3.0 y una cuenta de Twilio con WhatsApp habilitado. Consulta las condiciones y posibles costes de ambos servicios.

```sh
python -m pip install requests twilio
```

## Configuración

Define estas variables de entorno en tu terminal o gestor de secretos. No guardes claves ni números reales en el repositorio.

- `OPENWEATHER_API_KEY` — clave de OpenWeather.
- `LATITUDE` y `LONGITUDE` — coordenadas decimales de la ubicación.
- `TWILIO_ACCOUNT_SID` y `TWILIO_AUTH_TOKEN` — credenciales de Twilio.
- `TWILIO_WHATSAPP_FROM` y `WHATSAPP_TO` — números habilitados con formato `whatsapp:+<número E.164>`.

## Uso

```sh
python main.py --dry-run
python main.py
```

La primera orden consulta el pronóstico sin enviar mensajes. La segunda puede enviar un mensaje si detecta condiciones adversas. Cada ejecución realiza una sola consulta.

Consulta la [documentación de OpenWeather](https://openweathermap.org/api/one-call-3) y el [inicio rápido de WhatsApp con Twilio](https://www.twilio.com/docs/whatsapp/quickstart) para habilitar los servicios y conocer las restricciones de envío.
