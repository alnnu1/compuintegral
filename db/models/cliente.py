from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from db.base import Base
from constraints import name_lenght, telephone_lenght


# TODO: Add constrains for this table
class Cliente(Base):
    __tablename__ = "cliente"

    # Not sure if autoincrement is necessary
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(name_lenght), unique=True)
    telefono: Mapped[str] = mapped_column(String(telephone_lenght))

    def __repr__(self):
        return f"Cliente(id={self.id!r}, nombre={self.nombre!r}, telefono={self.telefono!r})"
