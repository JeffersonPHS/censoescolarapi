from flask import request
from sqlalchemy.exc import SQLAlchemyError as DatabaseError
from marshmallow import ValidationError
from flask_restful import Resource

from models.instituicaoensino import InstituicaoEnsino, InstituicaoEnsinoSchema, InstituicaoEnsinoCompactoSchema
from services.InstituicaoEnsinoService import InstituicaoEnsinoService
from helpers.logger import logger

instituicaoEnsinoSchema = InstituicaoEnsinoSchema()
instituicoesEnsinoSchema = InstituicaoEnsinoSchema(many=True)
instituicaoEnsinoCompactoSchema = InstituicaoEnsinoCompactoSchema(many=True)


# Rota: /v1/instituicoesensino (sem ID)
class InstituicoesResource(Resource):
    def get(self):
        try:
            page = int(request.args.get("page", 1))
            per_page = int(request.args.get("per_page", 10))

            logger.info(f"Listando as Instituições de Ensino - página {page} com {per_page} registros")

            service = InstituicaoEnsinoService()
            resultado = service.get_all(page, per_page)
            resultado["data"] = instituicaoEnsinoCompactoSchema.dump(resultado["data"])

            logger.info("Finalizando o processamento da Listagem")
            return resultado, 200

        except ValueError:
            return {"erro": "Parâmetros de paginação inválidos"}, 400
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def post(self):
        try:
            data = instituicaoEnsinoSchema.load(request.get_json())
            instituicao = InstituicaoEnsinoService().create(data)
            return instituicaoEnsinoSchema.dump(instituicao), 201

        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, 400
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500



class InstituicaoResource(Resource):
    def get(self, id):
        try:
            service = InstituicaoEnsinoService()
            instituicaoEnsino = service.get_by_id(id)

            if instituicaoEnsino is None:
                return {"mensagem": "Instituição de ensino não encontrada"}, 404

            return instituicaoEnsinoSchema.dump(instituicaoEnsino), 200

        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def put(self, id):
        try:
            data = instituicaoEnsinoSchema.load(request.get_json())
            instituicao = InstituicaoEnsinoService().update(id, data)

            if instituicao is None:
                return {"mensagem": "Instituição de ensino não encontrada"}, 404

            return instituicaoEnsinoSchema.dump(instituicao), 200

        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, 400
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def delete(self, id):
        try:
            removida = InstituicaoEnsinoService().delete(id)

            if not removida:
                return {"mensagem": "Instituição de ensino não encontrada"}, 404

            return "", 204

        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500




    # Rota: /v1/instituicoesensino/<int:id>/cursos
class InstituicaoCursosResource(Resource):
    def get(self, id):
        try:
            service = InstituicaoEnsinoService()
            cursos = service.get_cursos_by_instituicao(id)

            if cursos is None:
                return {"mensagem": "Instituição de ensino não encontrada"}, 404

            return cursos, 200

        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500




class InstituicaoIndicadoresResource(Resource):
    def get(self):
        try:
            co_uf = request.args.get("co_uf", type=int)

            if co_uf is None:
                return {"erro": "O parâmetro co_uf é obrigatório e deve ser numérico"}, 400

            service = InstituicaoEnsinoService()
            indicadores = service.get_indicadores_by_uf(co_uf)

            if indicadores is None:
                return {"mensagem": "UF não encontrada"}, 404

            return indicadores, 200

        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500










# Rota: /v1/municipios/<int:id>/resumo
class MunicipioResumoResource(Resource):
    def get(self, id):
        try:
            service = InstituicaoEnsinoService()
            resumo = service.get_resumo_by_municipio(id)

            if resumo is None:
                return {"mensagem": "Município não encontrado"}, 404

            return resumo, 200

        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500