import os

import redis
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")

if not REDIS_URL:
    raise RuntimeError(
        "Falta la variable de entorno REDIS_URL. "
        "Crea el archivo .env (ver .env.example)."
    )

# rediss:// activa TLS (Redis Cloud). decode_responses devuelve str en vez de bytes.
redis_client = redis.from_url(REDIS_URL, decode_responses=True)


def probar_conexion() -> bool:
    try:
        return bool(redis_client.ping())
    except redis.RedisError:
        return False
