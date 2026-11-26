import pandas as pd
import streamlit as st

from constantes import STATUS_VALIDOS
from database import listar_candidaturas


def pagina_candidaturas():
    todas_candidaturas = listar_candidaturas()

    if todas_candidaturas:
        df_candidaturas = pd.DataFrame(todas_candidaturas)

        # Converter as colunas que armazenam datas
        df_candidaturas["data_candidatura"] = pd.to_datetime(
            df_candidaturas["data_candidatura"]
        ).dt.date
        df_candidaturas["prazo_acompanhamento"] = pd.to_datetime(
            df_candidaturas["prazo_acompanhamento"]
        ).dt.date
        df_candidaturas["criada_em"] = pd.to_datetime(df_candidaturas["criada_em"])

        # o st.dataframe retorna nesse formato: {'selection': {'rows': [], 'columns': [], 'cells': []}}
        dataframe_candidaturas = st.dataframe(
            df_candidaturas,
            hide_index=True,
            on_select="rerun",
            selection_mode=["single-row"],
            column_config={
                "id": st.column_config.NumberColumn(label="ID"),
                "empresa": st.column_config.TextColumn(label="Empresa"),
                "cargo": st.column_config.TextColumn(label="Cargo"),
                "link_vaga": st.column_config.LinkColumn(label="Link da Vaga"),
                "data_candidatura": st.column_config.DateColumn(
                    label="Data da Candidatura", format="localized"
                ),
                "status": st.column_config.SelectboxColumn(
                    label="Status", options=STATUS_VALIDOS
                ),
                "prazo_acompanhamento": st.column_config.DateColumn(
                    label="Prazo de Acompanhamento", format="localized"
                ),
                "criada_em": st.column_config.DatetimeColumn(
                    label="Criada em", format="localized"
                ),
                "observacoes": st.column_config.TextColumn(label="Observações"),
            },
            alt="Tabela de Candidaturas",
        )

        # TO DO: conseguir pegaar o id da candidatura selecionada para poder editar ou excluir
        if dataframe_candidaturas["selection"]["rows"]:
                escolher_acao(dataframe_candidaturas)

    else:
        st.write("Nenhuma candidatura registrada ainda.")

@st.dialog("Escolher ação")
def escolher_acao(candidatura_selecionada):
    acao = st.radio(
        "Escolha uma ação:",
        options=["Editar", "Excluir"],
        horizontal=True
    )

    if acao == "Editar":
        st.write("Você escolheu editar a candidatura.")
        # TO DO: Adicionar a lógica para editar a candidatura selecionada
    elif acao == "Excluir":
        st.warning("Você escolheu excluir a candidatura. Tem certeza que deseja prosseguir?")
        st.button("Confirmar exclusão")
        # TO DO: Adicionar a lógica para excluir a candidatura selecionada
    

def main():
    st.title("Candidaturas")
    st.write("Aqui você pode visualizar todas as candidaturas registradas.")

    pagina_candidaturas()


if __name__ == "__main__":
    main()
