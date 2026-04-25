from sqlalchemy import URL
from sqlalchemy.orm import DeclarativeBase

# https://docs.sqlalchemy.org/en/20/tutorial/metadata.html#tutorial-orm-table-metadata
class Base(DeclarativeBase):
    pass


# Temporal: credentials to use using localhost for testing
url_object = URL.create(
    "mariadb+aiomysql",
    username="aln",
    password="aln",
    host="localhost",
    database="compufacil",
)
