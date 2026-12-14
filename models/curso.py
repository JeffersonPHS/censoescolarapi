from marshmallow import Schema, fields, validate
from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class Curso(db.Model):

    __tablename__ = "tb_cursos"

    id: Mapped[int] = mapped_column("id", Integer, primary_key=True, autoincrement=True)
    instituicao_id: Mapped[int] = mapped_column(
        "instituicao_id", Integer, ForeignKey("tb_instituicoes.id"), nullable=False)
    co_curso: Mapped[int] = mapped_column("co_curso", Integer, nullable=False)
    no_curso: Mapped[str] = mapped_column("no_curso", String(255), nullable=False)

    def __init__(self, instituicao_id, co_curso, no_curso, id=None):
        self.id = id
        self.instituicao_id = instituicao_id
        self.co_curso = co_curso
        self.no_curso = no_curso

    def to_dict(self):
        return {
            "id": self.id,
            "instituicao_id": self.instituicao_id,
            "co_curso": self.co_curso,
            "no_curso": self.no_curso,
        }


class CursoSchema(Schema):

    id = fields.Int(dump_only=True)
    instituicao_id = fields.Int(dump_only=True)

    co_curso = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    no_curso = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )