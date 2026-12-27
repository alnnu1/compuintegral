from os import getenv

from dotenv import find_dotenv, load_dotenv
from sqlalchemy import URL

from constants import (
    COMPUFACIL_HOST,
    COMPUFACIL_PASSWORD,
    COMPUFACIL_PORT,
    COMPUFACIL_SCHEMA,
    COMPUFACIL_USER,
    DEFAULT_HOST,
    DEFAULT_PASSWORD,
    DEFAULT_PORT,
    DEFAULT_SCHEMA,
    DEFAULT_USER,
    DRIVER_NAME,
)

load_dotenv(find_dotenv())

HOST = getenv(COMPUFACIL_HOST, DEFAULT_HOST)
PORT = getenv(COMPUFACIL_PORT, DEFAULT_PORT)
USER = getenv(COMPUFACIL_USER, DEFAULT_USER)
PASSWORD = getenv(COMPUFACIL_PASSWORD, DEFAULT_PASSWORD)
SCHEMA = getenv(COMPUFACIL_SCHEMA, DEFAULT_SCHEMA)

url = URL.create(
    drivername=DRIVER_NAME,
    username=USER,
    port=PORT,
    password=PASSWORD,
    host=HOST,
    database=SCHEMA,
)
