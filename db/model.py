from sqlalchemy import URL, create_engine, text

url_object = URL.create(
    "mariadb+aiomysql",
    username="aln",
    password="aln",  # plain (unescaped) text
    host="localhost",
    port="3306",
    database="compufacil",
)

engine = create_engine(url_object)

conn = engine.connect()
