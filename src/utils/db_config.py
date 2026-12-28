from os import getenv

from dotenv import find_dotenv, load_dotenv
from sqlalchemy import URL

from constants import (
    COMPUINTEGRAL_HOST,
    COMPUINTEGRAL_PASSWORD,
    COMPUINTEGRAL_PORT,
    COMPUINTEGRAL_SCHEMA,
    COMPUINTEGRAL_USER,
    DEFAULT_HOST,
    DEFAULT_PASSWORD,
    DEFAULT_PORT,
    DEFAULT_SCHEMA,
    DEFAULT_USER,
    DRIVER_NAME,
)

load_dotenv(find_dotenv())

HOST = getenv(COMPUINTEGRAL_HOST, DEFAULT_HOST)
PORT = getenv(COMPUINTEGRAL_PORT, DEFAULT_PORT)
USER = getenv(COMPUINTEGRAL_USER, DEFAULT_USER)
PASSWORD = getenv(COMPUINTEGRAL_PASSWORD, DEFAULT_PASSWORD)
SCHEMA = getenv(COMPUINTEGRAL_SCHEMA, DEFAULT_SCHEMA)

url = URL.create(
    drivername=DRIVER_NAME,
    username=USER,
    port=PORT,
    password=PASSWORD,
    host=HOST,
    database=SCHEMA,
)
