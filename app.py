"""Smart Major — ponto de entrada do Streamlit.

Responsável apenas por bootstrap, autenticação e navegação. A verificação de
permissão também ocorre no serviço que executa cada ação (não só aqui no menu).
"""
import streamlit as st

from autenticacao.database import inicializar as inicializar_autenticacao
from administracao.database import inicializar as inicializar_administracao
from administracao.registro_modulos import semear_catalogo_inicial
from administracao.permissoes import possui_permissao
from administracao.contexto import obter_contexto, ErroContextoInvalido
from autenticacao.login import autenticar
from autenticacao.sessoes import revogar_sessao

st.set_page_config(page_title="Smart Major", layout="wide")


def _bootstrap_banco() -> None:
    inicializar_autenticacao()
    inicializar_administracao()
    semear_catalogo_inicial()


def _tela_login() -> None:
    st.title("Smart Major")
    st.caption("Acesso restrito. Faça login para continuar.")
    with st.form("form_login"):
        login_unico = st.text_input("Login")
        senha = st.text_input("Senha", type="password")
        enviado = st.form_submit_button("Entrar")
    if enviado:
        resultado = autenticar(login_unico, senha)
        if resultado.sucesso:
            st.session_state["token_sessao"] = resultado.token_sessao
            st.rerun()
        else:
            st.error(resultado.mensagem)


MODULOS_DISPONIVEIS = [
    ("Arquivo Passivo", "arquivo_passivo.consultar"),
    ("Folha de Ponto", "folha_ponto.consultar"),
    ("Cadastro de Funcionários", "funcionarios.consultar"),
    ("Almoxarifado", "almoxarifado.consultar"),
    ("Relatórios do Diário Eletrônico", "relatorios.consultar"),
    ("Administração", "administracao.permissoes"),
]


def _tela_principal(contexto) -> None:
    st.sidebar.title("Smart Major")
    if st.sidebar.button("Sair"):
        revogar_sessao(st.session_state["token_sessao"])
        del st.session_state["token_sessao"]
        st.rerun()

    itens_permitidos = [
        nome for nome, permissao in MODULOS_DISPONIVEIS if possui_permissao(contexto.conta_id, permissao)
    ]
    if not itens_permitidos:
        st.warning(
            "Sua conta não possui nenhuma permissão concedida ainda. "
            "Contate o Master para solicitar acesso."
        )
        return

    escolha = st.sidebar.radio("Módulos", itens_permitidos)

    if escolha == "Arquivo Passivo":
        from arquivo_passivo.modulo import renderizar
        renderizar(contexto)
    elif escolha == "Folha de Ponto":
        from folha_ponto.modulo import renderizar
        renderizar(contexto)
    elif escolha == "Cadastro de Funcionários":
        from autenticacao_ui import renderizar_cadastro_funcionarios
        renderizar_cadastro_funcionarios(contexto)
    elif escolha == "Almoxarifado":
        from almoxarifado.modulo import renderizar
        renderizar(contexto)
    elif escolha == "Relatórios do Diário Eletrônico":
        st.header("Relatórios do Diário Eletrônico")
        st.info(
            "Nenhum robô legado encontrado em modulos/ (projeto criado do zero nesta "
            "sessão). Quando os robôs reais forem adicionados a modulos/, esta tela "
            "deve invocá-los após a verificação de permissão acima."
        )
    elif escolha == "Administração":
        from administracao_ui import renderizar_administracao
        renderizar_administracao(contexto)


def main() -> None:
    _bootstrap_banco()
    token = st.session_state.get("token_sessao")
    try:
        contexto = obter_contexto(token)
    except ErroContextoInvalido:
        _tela_login()
        return
    _tela_principal(contexto)


if __name__ == "__main__":
    main()
