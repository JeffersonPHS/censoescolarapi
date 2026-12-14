from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class Municipio(db.Model):

    __tablename__ = "tb_municipios"

    id: Mapped[int] = mapped_column("id", Integer, primary_key=True, autoincrement=True)
    co_municipio: Mapped[int] = mapped_column("co_municipio", Integer, nullable=False, unique=True)
    no_municipio: Mapped[str] = mapped_column("no_municipio", String(255), nullable=False)
    uf_id: Mapped[int] = mapped_column("uf_id", Integer, ForeignKey("tb_ufs.id"), nullable=False)