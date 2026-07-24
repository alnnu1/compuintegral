import os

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

HOST = os.getenv(COMPUFACIL_HOST, DEFAULT_HOST)
PORT = os.getenv(COMPUFACIL_PORT, DEFAULT_PORT)
USER = os.getenv(COMPUFACIL_USER, DEFAULT_USER)
PASSWORD = os.getenv(COMPUFACIL_PASSWORD, DEFAULT_PASSWORD)
SCHEMA = os.getenv(COMPUFACIL_SCHEMA, DEFAULT_SCHEMA)

url = URL.create(
    drivername=DRIVER_NAME,
    username=USER,
    port=PORT,
    password=PASSWORD,
    host=HOST,
    database=SCHEMA,
)
