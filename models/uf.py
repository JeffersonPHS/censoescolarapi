from sqlalchemy import String, CHAR, Integer
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class UF(db.Model):

    __tablename__ = "tb_ufs"

    id: Mapped[int] = mapped_column("id", Integer, primary_key=True, autoincrement=True)
    co_uf: Mapped[int] = mapped_column("co_uf", Integer, nullable=False, unique=True)
    no_uf: Mapped[str] = mapped_column("no_uf", String(255), nullable=False)
    sg_uf: Mapped[str] = mapped_column("sg_uf", CHAR(2), nullable=False)