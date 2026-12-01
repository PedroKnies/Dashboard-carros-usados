import streamlit as st

import dados
import favoritos as fav

NOMES_COLUNAS = {
    "favorito": "⭐",
    "nome": "Modelo",
    "marca": "Marca",
    "ano": "Ano",
    "preco": "Preço (₹)",
    "faixa_preco": "Faixa de preço",
    "km_rodados": "Km rodados",
    "combustivel": "Combustível",
    "vendedor": "Vendedor",
    "transmissao": "Transmissão",
    "proprietario": "Proprietário",
    "consumo": "Consumo (kmpl)",
    "motor_cc": "Motor (cc)",
    "potencia_bhp": "Potência (bhp)",
    "assentos": "Assentos",
}


def formatar(valor, sufixo=""):
    """Formata números para exibir nas métricas."""
    if valor is None:
        return "—"
    return f"{valor:,.0f}{sufixo}".replace(",", ".")


def descrever_carro(carro):
    return f"{carro['nome']} ({carro['ano']:.0f}) - {formatar(carro['preco'], ' ₹')}"


def mostrar_metricas(carros):
    metricas = dados.calcular_metricas(carros)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total de carros", formatar(metricas["total"]))
    col2.metric("Preço médio", formatar(metricas["preco_medio"], " ₹"))
    col3.metric("Preço mediano", formatar(metricas["preco_mediano"], " ₹"))

    col4, col5, col6 = st.columns(3)
    col4.metric("Km médio", formatar(metricas["km_medio"], " km"))
    col5.metric("Ano médio", f"{metricas['ano_medio']:.0f}" if metricas["ano_medio"] else "—")
    if metricas["combustivel_mais_comum"]:
        porcentagem = f"{metricas['percentual_mais_comum']:.0f}% dos carros"
        col6.metric("Combustível mais comum", metricas["combustivel_mais_comum"], porcentagem, delta_color="off")
    else:
        col6.metric("Combustível mais comum", "—")


def montar_tabela(carros, favoritos):
    """Troca os nomes das colunas pelos nomes legíveis e marca os favoritos."""
    linhas = []
    for carro in carros:
        # copia pra não mexer no carro original (ele é usado nas métricas e filtros)
        carro_exibicao = carro.copy()
        if carro["id"] in favoritos:
            carro_exibicao.update({"favorito": favoritos[carro["id"]].estrelas()})
        else:
            carro_exibicao.update({"favorito": ""})

        linha = {}
        for campo, nome_legivel in NOMES_COLUNAS.items():
            linha[nome_legivel] = carro_exibicao[campo]
        linhas.append(linha)
    return linhas


def mostrar_formulario(carros):
    """Formulário para adicionar um novo carro."""
    with st.expander("➕ Adicionar novo carro"):
        with st.form("form_novo_carro", clear_on_submit=True):
            nome = st.text_input("Modelo")
            col1, col2 = st.columns(2)
            ano = col1.number_input("Ano", min_value=1980, max_value=2030, value=2015)
            preco = col2.number_input("Preço (₹)", min_value=0, value=300000, step=10000)
            km = col1.number_input("Km rodados", min_value=0, value=50000, step=1000)
            assentos = col2.number_input("Assentos", min_value=1, max_value=14, value=5)
            combustivel = col1.selectbox("Combustível", dados.listar_categorias(carros, "combustivel"))
            vendedor = col2.selectbox("Vendedor", dados.listar_categorias(carros, "vendedor"))
            transmissao = col1.selectbox("Transmissão", dados.listar_categorias(carros, "transmissao"))
            proprietario = col2.selectbox("Proprietário", dados.listar_categorias(carros, "proprietario"))
            consumo = col1.number_input("Consumo (kmpl)", min_value=0.0, value=18.0)
            motor = col2.number_input("Motor (cc)", min_value=0, value=1200, step=50)
            potencia = col1.number_input("Potência (bhp)", min_value=0.0, value=80.0)

            enviado = st.form_submit_button("Salvar carro")

        if enviado:
            if nome.strip() == "":
                st.error("Informe o modelo do carro.")
            else:
                novo_carro = {
                    "nome": nome.strip(),
                    "ano": ano,
                    "preco": preco,
                    "km_rodados": km,
                    "combustivel": combustivel,
                    "vendedor": vendedor,
                    "transmissao": transmissao,
                    "proprietario": proprietario,
                    "consumo": consumo,
                    "motor_cc": motor,
                    "potencia_bhp": potencia,
                    "assentos": assentos,
                }
                dados.salvar_carro(novo_carro)
                st.success(f"{nome} adicionado com sucesso!")
                st.rerun()


def mostrar_filtros(carros, favoritos):
    """Busca, filtros e ordenação. Devolve a lista já filtrada e ordenada."""
    col_busca, col_filtro = st.columns([2, 1])
    termo = col_busca.text_input("Buscar pelo modelo", placeholder="Ex.: swift, honda, i20...")
    opcoes = ["Todos"] + dados.listar_categorias(carros, "combustivel")
    combustivel = col_filtro.selectbox("Combustível", opcoes)

    ano_min, ano_max = dados.menor_e_maior(carros, "ano")
    ano_min, ano_max = int(ano_min), int(ano_max)

    col_ano, col_ordem, col_sentido, col_fav = st.columns([2, 1, 1, 1])
    if ano_min < ano_max:
        anos = col_ano.slider("Ano do carro", ano_min, ano_max, (ano_min, ano_max))
    else:
        anos = (ano_min, ano_max)

    ordenar_por = col_ordem.selectbox("Ordenar por", list(dados.CAMPOS_ORDENACAO.keys()))
    sentido = col_sentido.radio("Sentido", ["Crescente", "Decrescente"], horizontal=True)
    so_favoritos = col_fav.checkbox("Só favoritos ⭐")

    resultado = dados.buscar_e_filtrar(carros, termo, combustivel)
    resultado = dados.filtrar_por_intervalo(resultado, "ano", anos[0], anos[1])
    if so_favoritos:
        resultado = dados.filtrar_favoritos(resultado, favoritos)

    campo = dados.CAMPOS_ORDENACAO[ordenar_por]
    resultado = dados.ordenar_carros(resultado, campo, sentido == "Decrescente")
    return resultado


def mostrar_favoritos(carros, resultado, favoritos):
    """Parte dos favoritos: adicionar, ver, editar e remover."""
    # pra achar o carro pelo id
    carros_por_id = {}
    for carro in carros:
        carros_por_id[carro["id"]] = carro

    st.subheader(f"⭐ Favoritos ({len(favoritos)})")

    with st.expander("Adicionar carro aos favoritos", expanded=len(favoritos) == 0):
        candidatos = [carro for carro in resultado if carro["id"] not in favoritos]
        if not candidatos:
            st.info("Todos os carros da busca atual já estão nos favoritos.")
        else:
            st.caption("A lista usa a busca e os filtros lá de cima.")
            with st.form("form_novo_favorito", clear_on_submit=True):
                id_escolhido = st.selectbox(
                    "Carro",
                    [carro["id"] for carro in candidatos],
                    format_func=lambda id_carro: descrever_carro(carros_por_id[id_carro]),
                )
                nota = st.slider("Nota", 1, 5, 3)
                comentario = st.text_input("Comentário (opcional)")
                if st.form_submit_button("Favoritar"):
                    fav.adicionar_favorito(favoritos, carros_por_id[id_escolhido], nota, comentario)
                    st.success("Carro adicionado aos favoritos!")
                    st.rerun()

    if not favoritos:
        st.write("Você ainda não tem favoritos.")
        return

    # maior nota primeiro
    lista = sorted(favoritos.values(), key=lambda favorito: favorito.nota, reverse=True)
    for favorito in lista:
        with st.expander(str(favorito)):
            carro = carros_por_id.get(favorito.id_carro)
            if carro:
                st.write(f"Ano {carro['ano']:.0f} | {formatar(carro['preco'], ' ₹')} | {formatar(carro['km_rodados'], ' km')} | {carro['combustivel']} | {carro['transmissao']}")
            with st.form(f"form_editar_{favorito.id_carro}"):
                nova_nota = st.slider("Nota", 1, 5, favorito.nota)
                novo_comentario = st.text_input("Comentário", favorito.comentario)
                col_salvar, col_remover = st.columns(2)
                salvar = col_salvar.form_submit_button("Salvar alterações")
                remover = col_remover.form_submit_button("Remover dos favoritos")

            if salvar:
                fav.atualizar_favorito(favoritos, favorito.id_carro, nova_nota, novo_comentario)
                st.rerun()
            if remover:
                fav.remover_favorito(favoritos, favorito.id_carro)
                st.rerun()


def juntar_marcas(marcas):
    if len(marcas) == 0:
        return "nenhuma"
    return ", ".join(sorted(marcas))


def mostrar_comparacao_marcas(carros):
    st.subheader("Comparar marcas por combustível")
    combustiveis = dados.listar_categorias(carros, "combustivel")
    if len(combustiveis) < 2:
        st.info("É preciso ter pelo menos dois combustíveis para comparar.")
        return

    col_a, col_b = st.columns(2)
    comb_a = col_a.selectbox("Combustível A", combustiveis, index=0)
    comb_b = col_b.selectbox("Combustível B", combustiveis, index=1)

    em_comum, so_no_a, so_no_b, todas = dados.comparar_marcas(carros, comb_a, comb_b)

    st.write(f"Marcas que têm {comb_a} e {comb_b}: {juntar_marcas(em_comum)}")
    st.write(f"Só {comb_a}: {juntar_marcas(so_no_a)}")
    st.write(f"Só {comb_b}: {juntar_marcas(so_no_b)}")
    st.write(f"Total de marcas somando os dois: {len(todas)}")


def main():
    st.set_page_config(page_title="Carros usados na Índia", layout="wide")
    st.title("🚗 Carros usados na Índia")
    st.caption("Dataset CarDekho (Kaggle)")

    carros = dados.tratar_carros(dados.ler_carros())
    if len(carros) == 0:
        st.error("Não foi possível carregar os dados. Confira o arquivo carros-usados.csv.")
        return

    # lê os favoritos do arquivo
    favoritos = fav.ler_favoritos()

    mostrar_formulario(carros)

    st.subheader("Métricas")
    mostrar_metricas(carros)

    st.subheader("Carros")
    resultado = mostrar_filtros(carros, favoritos)
    st.write(f"{len(resultado)} de {len(carros)} carros")

    if len(resultado) == 0:
        st.warning("Nenhum carro encontrado para essa busca e esse filtro.")
    else:
        st.dataframe(montar_tabela(resultado, favoritos), hide_index=True)

    mostrar_favoritos(carros, resultado, favoritos)
    mostrar_comparacao_marcas(carros)


if __name__ == "__main__":
    main()
