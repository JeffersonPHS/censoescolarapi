
CREATE TABLE IF NOT EXISTS tb_ufs (
    id SERIAL PRIMARY KEY,
    co_uf INTEGER NOT NULL UNIQUE,
    no_uf TEXT NOT NULL,
    sg_uf TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS tb_municipios (
    id SERIAL PRIMARY KEY,
    co_municipio INTEGER NOT NULL UNIQUE,
    no_municipio TEXT NOT NULL,
    uf_id INTEGER NOT NULL REFERENCES tb_ufs(id)
);



CREATE TABLE IF NOT EXISTS tb_instituicoes (
    id SERIAL PRIMARY KEY,
    no_entidade TEXT NOT NULL,
    co_entidade TEXT NOT NULL,
    no_uf TEXT NOT NULL,
    sg_uf TEXT NOT NULL,
    co_uf INTEGER NOT NULL,
    no_municipio TEXT NOT NULL,
    co_municipio INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,
    qt_mat_bas INTEGER NOT NULL,
    qt_mat_inf INTEGER NOT NULL,
    qt_mat_fund INTEGER NOT NULL,
    qt_mat_med INTEGER NOT NULL,
    qt_mat_prof INTEGER NOT NULL,
    qt_mat_eja INTEGER NOT NULL,
    qt_mat_esp INTEGER NOT NULL,
    in_internet INTEGER NOT NULL DEFAULT 0,
    in_biblioteca INTEGER NOT NULL DEFAULT 0,
    in_laboratorio_informatica INTEGER NOT NULL DEFAULT 0,
    in_quadra_esportes INTEGER NOT NULL DEFAULT 0,
    in_esgoto_inexistente INTEGER NOT NULL DEFAULT 0,
    in_agua_potavel INTEGER NOT NULL DEFAULT 0,
    in_acessibilidade_inexistente INTEGER NOT NULL DEFAULT 0,
    municipio_id INTEGER NOT NULL REFERENCES tb_municipios(id),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL
);


CREATE TABLE IF NOT EXISTS tb_cursos (
    id SERIAL PRIMARY KEY,
    co_curso INTEGER NOT NULL,
    no_curso TEXT NOT NULL,
    qt_mat_curso_tec INTEGER NOT NULL,
    qt_mat_curso_tec_iftp INTEGER NOT NULL,
    qt_mat_curso_tec_conc INTEGER NOT NULL,
    qt_mat_curso_tec_subs INTEGER NOT NULL,
    qt_mat_curso_tec_eja INTEGER NOT NULL,
    qt_mat_curso_tec_nm INTEGER NOT NULL,
    instituicao_id INTEGER NOT NULL REFERENCES tb_instituicoes(id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL,
    UNIQUE (instituicao_id, co_curso)
);




CREATE TABLE IF NOT EXISTS tb_usuario (
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    cpf TEXT NOT NULL UNIQUE,
    nascimento TEXT,
    email TEXT
);