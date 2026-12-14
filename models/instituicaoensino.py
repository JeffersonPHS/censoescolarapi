from marshmallow import Schema, fields, validate
from datetime import datetime
from typing import Optional

from sqlalchemy import String, CHAR, Integer, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class InstituicaoEnsino(db.Model):

    __tablename__ = "tb_instituicoes"

    id: Mapped[int] = mapped_column(
        "id", Integer, primary_key=True, autoincrement=True)
    no_entidade: Mapped[str] = mapped_column(
        "no_entidade", String(255), nullable=False)
    co_entidade: Mapped[str] = mapped_column(
        "co_entidade", String(20), nullable=False)
    no_uf: Mapped[str] = mapped_column("no_uf", String(255), nullable=False)
    sg_uf: Mapped[str] = mapped_column("sg_uf", CHAR(2), nullable=False)
    co_uf: Mapped[int] = mapped_column("co_uf", Integer, nullable=False)
    no_municipio: Mapped[str] = mapped_column(
        "no_municipio", String(255), nullable=False)
    co_municipio: Mapped[int] = mapped_column(
        "co_municipio", Integer, nullable=False)
    nu_ano_censo: Mapped[int] = mapped_column(
        "nu_ano_censo", Integer, nullable=False)
    qt_mat_bas: Mapped[int] = mapped_column(
        "qt_mat_bas", Integer, nullable=False, default=0)
    qt_mat_inf: Mapped[int] = mapped_column(
        "qt_mat_inf", Integer, nullable=False, default=0)
    qt_mat_fund: Mapped[int] = mapped_column(
        "qt_mat_fund", Integer, nullable=False, default=0)
    qt_mat_med: Mapped[int] = mapped_column(
        "qt_mat_med", Integer, nullable=False, default=0)
    qt_mat_prof: Mapped[int] = mapped_column(
        "qt_mat_prof", Integer, nullable=False, default=0)
    qt_mat_eja: Mapped[int] = mapped_column(
        "qt_mat_eja", Integer, nullable=False, default=0)
    qt_mat_esp: Mapped[int] = mapped_column(
        "qt_mat_esp", Integer, nullable=False, default=0)
    in_internet: Mapped[int] = mapped_column(
        "in_internet", Integer, nullable=False, default=0)
    in_biblioteca: Mapped[int] = mapped_column(
        "in_biblioteca", Integer, nullable=False, default=0)
    in_laboratorio_informatica: Mapped[int] = mapped_column(
        "in_laboratorio_informatica", Integer, nullable=False, default=0)
    in_quadra_esportes: Mapped[int] = mapped_column(
        "in_quadra_esportes", Integer, nullable=False, default=0)
    in_esgoto_inexistente: Mapped[int] = mapped_column(
        "in_esgoto_inexistente", Integer, nullable=False, default=0)
    in_agua_potavel: Mapped[int] = mapped_column(
        "in_agua_potavel", Integer, nullable=False, default=0)
    in_acessibilidade_inexistente: Mapped[int] = mapped_column(
        "in_acessibilidade_inexistente", Integer, nullable=False, default=0)
    municipio_id: Mapped[int] = mapped_column(
        "municipio_id", Integer, ForeignKey("tb_municipios.id"), nullable=False)
    created: Mapped[datetime] = mapped_column(
        "created_at", DateTime, nullable=False, server_default=func.current_timestamp())
    deleted_at: Mapped[Optional[datetime]] = mapped_column(
        "deleted_at", DateTime, nullable=True)

    def __init__(
        self,
        no_entidade,
        co_entidade,
        no_uf,
        sg_uf,
        co_uf,
        no_municipio,
        co_municipio,
        nu_ano_censo,
        qt_mat_bas,
        qt_mat_inf,
        qt_mat_fund,
        qt_mat_med,
        qt_mat_prof,
        qt_mat_eja,
        qt_mat_esp,
        municipio_id=None,
        in_internet=0,
        in_biblioteca=0,
        in_laboratorio_informatica=0,
        in_quadra_esportes=0,
        in_esgoto_inexistente=0,
        in_agua_potavel=0,
        in_acessibilidade_inexistente=0,
        id=None,
        created=None,
        deleted_at=None,
    ):
        self.id = id
        self.no_entidade = no_entidade
        self.co_entidade = co_entidade
        self.no_uf = no_uf
        self.sg_uf = sg_uf
        self.co_uf = co_uf
        self.no_municipio = no_municipio
        self.co_municipio = co_municipio
        self.nu_ano_censo = nu_ano_censo
        self.qt_mat_bas = qt_mat_bas
        self.qt_mat_inf = qt_mat_inf
        self.qt_mat_fund = qt_mat_fund
        self.qt_mat_med = qt_mat_med
        self.qt_mat_prof = qt_mat_prof
        self.qt_mat_eja = qt_mat_eja
        self.qt_mat_esp = qt_mat_esp
        self.municipio_id = municipio_id
        self.in_internet = in_internet
        self.in_biblioteca = in_biblioteca
        self.in_laboratorio_informatica = in_laboratorio_informatica
        self.in_quadra_esportes = in_quadra_esportes
        self.in_esgoto_inexistente = in_esgoto_inexistente
        self.in_agua_potavel = in_agua_potavel
        self.in_acessibilidade_inexistente = in_acessibilidade_inexistente
        if isinstance(created, str):
            created = datetime.fromisoformat(created)
        self.created = created
        self.deleted_at = deleted_at


class InstituicaoEnsinoCompactoSchema(Schema):

    id = fields.Int(dump_only=True)

    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    co_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1)
    )

    co_uf = fields.Int(
        required=True
    )

    co_municipio = fields.Int(
        required=True
    )

    nu_ano_censo = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_bas = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )


class InstituicaoEnsinoSchema(Schema):

    id = fields.Int(dump_only=True)
    created = fields.DateTime(dump_only=True)

    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    co_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1)
    )

    no_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    sg_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=2)
    )

    co_uf = fields.Int(
        required=True
    )

    no_municipio = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    co_municipio = fields.Int(
        required=True
    )

    municipio_id = fields.Int(
        required=True
    )

    nu_ano_censo = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_bas = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_inf = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_fund = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_med = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_prof = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_eja = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_mat_esp = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )