import streamlit as st
import pandas as pd

st.title("💰 Controle Financeiro")

# Entrada de renda
if "renda" not in st.session_state:
    st.session_state.renda = 0.0
st.session_state.renda = st.number_input(
    "Digite sua renda mensal", value=st.session_state.renda
)

# Lista de gastos na sessão
if "gastos" not in st.session_state:
    st.session_state.gastos = []

# Campos para novo gasto (não precisa usar key para limpar)
nome = st.text_input("Nome do gasto")
categoria = st.selectbox(
    "Categoria", ["alimentação", "lazer", "transporte", "moradia", "outros"]
)
valor = st.number_input("Valor", min_value=0.0, format="%.2f")
essencial = st.checkbox("É essencial?")

# Botão para adicionar gasto
if st.button("Adicionar gasto"):
    if nome.strip() == "":
        st.warning("Por favor, preencha o nome do gasto.")
    elif valor <= 0:
        st.warning("Valor deve ser maior que zero.")
    else:
        st.session_state.gastos.append({
            "nome": nome,
            "categoria": categoria,
            "valor": valor,
            "essencial": essencial
        })

# Mostrar tabela e análise dos gastos
if st.session_state.gastos:
    df = pd.DataFrame(st.session_state.gastos)

    st.subheader("📋 Seus gastos")
    st.dataframe(df)

    total = df["valor"].sum()
    st.write(f"### Total gasto: R${total:.2f}")

    sobra = st.session_state.renda - total
    if sobra > 0:
        st.success(f"💰 Você pode investir R${sobra:.2f}")
    else:
        st.error("❌ Seus gastos estão maiores que sua renda.")
    st.subheader("📊 Gastos por categoria")
    categoria_total = df.groupby("categoria")["valor"].sum()
    st.bar_chart(categoria_total)