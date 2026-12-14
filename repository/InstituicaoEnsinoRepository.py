from sqlalchemy import select, func, case, and_
from sqlalchemy.exc import SQLAlchemyError

from helpers.logger import logger
from helpers.database import db
from models.instituicaoensino import InstituicaoEnsino
from models.municipio import Municipio
from models.uf import UF
from models.curso import Curso


CAMPOS_EDITAVEIS = (
    "no_entidade", "co_entidade", "no_uf", "sg_uf", "co_uf", "no_municipio",
    "co_municipio", "nu_ano_censo", "qt_mat_bas", "qt_mat_inf", "qt_mat_fund",
    "qt_mat_med", "qt_mat_prof", "qt_mat_eja", "qt_mat_esp", "municipio_id"
)


class InstituicaoEnsinoRepository():

    def get_all_Instituicoes(self, limit, offset):
        logger.info("Recuperando a conexão com o Banco de dados")
        stmt = (
            select(InstituicaoEnsino)
            .where(InstituicaoEnsino.deleted_at.is_(None))
            .order_by(InstituicaoEnsino.id)
            .limit(limit)
            .offset(offset)
        )
        return db.session.scalars(stmt).all()

    def count_instituicoes(self):
        stmt = (
            select(func.count(InstituicaoEnsino.id))
            .where(InstituicaoEnsino.deleted_at.is_(None))
        )
        return db.session.scalar(stmt)

    def getInstituicao(self, id):
        stmt = (
            select(InstituicaoEnsino)
            .where(InstituicaoEnsino.id == id, InstituicaoEnsino.deleted_at.is_(None))
        )
        return db.session.scalars(stmt).first()

    def getCursosByInstituicao(self, instituicao_id):
        stmt = (
            select(Curso)
            .join(InstituicaoEnsino, Curso.instituicao_id == InstituicaoEnsino.id)
            .where(
                InstituicaoEnsino.id == instituicao_id,
                InstituicaoEnsino.deleted_at.is_(None)
            )
            .order_by(Curso.no_curso)
        )
        cursos = db.session.scalars(stmt).all()
        return [curso.to_dict() for curso in cursos]

    def inserirInstituicao(self, data):
        try:
            instituicao = InstituicaoEnsino(**data)
            db.session.add(instituicao)
            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def atualizarInstituicao(self, id, data):
        try:
            instituicao = self.getInstituicao(id)

            if instituicao is None:
                return None

            for campo in CAMPOS_EDITAVEIS:
                if campo in data:
                    setattr(instituicao, campo, data[campo])

            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def softDeleteInstituicao(self, id):
        try:
            instituicao = self.getInstituicao(id)

            if instituicao is None:
                return False

            instituicao.deleted_at = func.current_timestamp()
            db.session.commit()
            return True
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def getIndicadoresByUf(self, co_uf):
        stmt = (
            select(
                func.count(InstituicaoEnsino.id).label("qt_instituicao_ensino"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_internet == 1, 1), else_=0)), 0).label("qt_internet"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_biblioteca == 1, 1), else_=0)), 0).label("qt_biblioteca"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_laboratorio_informatica == 1, 1), else_=0)), 0).label("qt_lab_informatica"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_quadra_esportes == 1, 1), else_=0)), 0).label("qt_quadra"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_acessibilidade_inexistente == 0, 1), else_=0)), 0).label("qt_acessibilidade"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_agua_potavel == 1, 1), else_=0)), 0).label("qt_agua_potavel"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_esgoto_inexistente == 0, 1), else_=0)), 0).label("qt_esgoto"),
            )
            .join(Municipio, InstituicaoEnsino.municipio_id == Municipio.id)
            .join(UF, Municipio.uf_id == UF.id)
            .where(UF.co_uf == co_uf, InstituicaoEnsino.deleted_at.is_(None))
        )
        row = db.session.execute(stmt).first()

        if row is None or row.qt_instituicao_ensino == 0:
            return None

        return dict(row._mapping)

    def getResumoByMunicipio(self, municipio_id):
        stmt = (
            select(
                func.count(InstituicaoEnsino.id).label("qt_instituicao_ensino"),
                func.coalesce(func.sum(InstituicaoEnsino.qt_mat_bas), 0).label("qt_matricula"),
            )
            .select_from(Municipio)
            .outerjoin(
                InstituicaoEnsino,
                and_(
                    InstituicaoEnsino.municipio_id == Municipio.id,
                    InstituicaoEnsino.deleted_at.is_(None)
                )
            )
            .where(Municipio.id == municipio_id)
            .group_by(Municipio.id)
        )
        row = db.session.execute(stmt).first()

        if row is None:
            return None

        return dict(row._mapping)