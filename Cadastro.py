import streamlit as st
import pandas as pd

from dateutil.relativedelta import relativedelta

def calcular_datas(vencimento):

    inicio_renovacao = vencimento - relativedelta(months=8)
    entrega_cetesb = vencimento - relativedelta(months=4)

    return inicio_renovacao, entrega_cetesb


st.title("📋 Cadastro de Cliente")

with st.form("cadastro"):

    col1, col2 = st.columns(2)

    with col1:
        empresa = st.text_input(
            "Empresa"
        )

        responsavel = st.text_input(
            "Responsável"
        )

        email = st.text_input(
            "E-mail"
        )

        tipo = st.selectbox(
            "Tipo de Licença",
            ["RLO"]
        )

    with col2:

        emissao = st.date_input(
            "Data de Emissão"
        )

        vencimento = st.date_input(
            "Data de Vencimento"
        )

        link = st.text_input(
            "Link CETESB"
        )

    salvar = st.form_submit_button(
        "Salvar Cliente"
    )

if salvar:

    renovacao, entrega = calcular_datas(
        vencimento
    )

    dados = pd.DataFrame([{
        "empresa": empresa,
        "responsavel": responsavel,
        "email": email,
        "tipo": tipo,
        "emissao": emissao,
        "renovacao": renovacao,
        "entrega": entrega,
        "vencimento": vencimento,
        "link": link
    }])

    try:

        antigo = pd.read_csv(
            "data/clientes.csv"
        )

        dados = pd.concat(
            [antigo, dados],
            ignore_index=True
        )

    except:
        pass

    dados.to_csv(
        "data/clientes.csv",
        index=False
    )

    st.success(
        "Cliente cadastrado!"
    )

    st.info(
        f"""
        Início Renovação:
        {renovacao.strftime('%d/%m/%Y')}
        """
    )

    st.warning(
        f"""
        Entrega CETESB:
        {entrega.strftime('%d/%m/%Y')}
        """
    )