import streamlit as st
import os, base64
import pandas as pd

st.set_page_config(
    page_title="Painel de Controle",
    page_icon="img/logo_red.svg",
    layout="centered",
    initial_sidebar_state="auto")

# Definindo logo em svg
svg_code = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="358.803 145.717 308.5 269.7" width="150">
    <path d="M453.674 399.702c2.544-1.029 4.36-2.472 5.983-4.178 31.013-32.59 62.071-65.136 93.003-97.803 6.506-6.871 8.635-15.634 8.987-24.827.465-12.145-1.28-23.941-6.675-34.959-1.553-3.173-.85-4.744 2.313-6.082 8.378-3.546 10.334-3.073 13.383 5.429 5.853 16.318 7.435 33.043 3.447 50.083-2.358 10.073-8.1 18.093-15.2 25.388-5.532 5.683-11.476 11.032-16.202 17.426 11.602 10.94 33.183 13.076 48.108 5.038a51.6 51.6 0 0 0 15.052-12.187c8.76-10.326 17.3-11.752 29.1-4.844 2.773 1.623 5.105 2.114 8.336 1.138 8.032-2.426 15.49 2.402 17.304 10.671 1.666 7.59-3.595 15.279-11.705 16.137-3.659.387-5.128 2.732-6.965 4.967-14.493 17.634-32.673 29.333-55.215 33.509-25.186 4.666-48.211-1.257-69.313-15.395-.527-.354-.905-.93-1.501-1.558 2.01-3.838 5.346-6.396 8.25-9.254 2.143-2.108 4.005.17 5.734 1.23 17.433 10.67 36.31 13.903 56.185 9.982 18.758-3.7 33.544-14.193 45.338-29.014 2.899-3.642 2.25-6.14-1.735-8.59-6.633-4.077-8.488-3.89-13.629 1.783-11.48 12.667-25.559 20.291-42.737 21.1-13.133.618-25.396-2.83-36.446-10.156-1.522-1.01-3.02-2.054-4.81-3.274-4.114 2.617-7.051 6.472-10.333 9.904-17.62 18.424-35.093 36.987-52.759 55.367-10.645 11.076-25.288 11.608-36.56 1.182a7399 7399 0 0 1-64.603-60.46c-11.824-11.2-11.957-24.218-.684-36.019 31.766-33.254 63.504-66.535 95.412-99.653 20.382-21.157 54.928-24.734 79.42-8.555.945.624 2.103 1.086 2.395 3.002-3.592 2.43-7.353 5.077-11.227 7.546-1.493.951-2.864-.29-4.188-.894-19.166-8.756-42.755-5.546-58.518 11.435-29.926 32.235-60.687 63.694-91.039 95.536-7.588 7.96-7.203 11.546.906 19.113 20.1 18.759 40.088 37.637 60.158 56.428 3.59 3.361 7.408 6.387 13.23 4.308m207.2-169.511c-6.078 3.415-11.662 2.961-16.529-1.3-4.697-4.113-6.011-9.492-3.687-15.4.856-2.176.315-3.793-.797-5.574-16.922-27.106-41.133-42.828-72.92-46.708-3.295-.403-6.612-.645-9.925-.873-4.618-.317-7.913-3.249-8.01-7.235-.11-4.427 2.964-7.357 8.182-7.383 22.653-.112 43.265 6.567 61.9 19.263 13.936 9.494 25.426 21.409 33.923 36.065 1.113 1.92 2.362 3.386 4.525 4.342 11.446 5.06 13.096 16.477 3.338 24.803 M577.69 209.916c17.121 4.775 27.998 15.55 33.544 31.865 1.68 4.942.18 8.995-3.747 10.386-4.348 1.54-8.428-.414-10.22-5.406-1.774-4.938-4.164-9.41-7.698-13.29-11.894-13.059-32.626-13.442-44.544-.837-1.56 1.65-2.333 3.217-2.08 5.731.786 7.815-4.66 14.313-12.081 14.973-8.39.747-14.704-4.274-15.745-12.518-.882-6.99 4.826-14.135 12.427-14.934 2.887-.303 4.87-1.283 6.847-3.322 11.88-12.246 26.285-16.27 43.297-12.648 M603.344 207.66c-11.2-9.308-23.569-14.821-37.916-15.468-.989-.045-1.99-.2-2.95-.439-4.487-1.118-6.632-4.076-6.057-8.29.61-4.472 3.576-6.171 7.679-6.24 30.215-.503 63.23 23.945 71.58 52.957 1.275 4.428-.546 8.04-4.781 9.484-3.938 1.341-7.523-.404-9.34-5.173-3.921-10.294-9.707-19.256-18.215-26.83M520.3 299.719c1.28 4.394 2.621 8.364 4.94 11.845 1.81 2.718 1.662 4.819-.865 6.909-2.523 2.087-4.35 4.987-7.766 6.872-4.086-4.874-6.65-10.39-8.808-16.095-4.771-12.614-5.386-25.62-3.142-38.795 1.003-5.89 4.434-8.583 8.976-7.543 4.314.987 6.15 4.823 5.314 10.257-1.353 8.783-1.436 17.547 1.35 26.55" fill="#FF4B4B"/>
</svg>
"""


# função para converter imagem em base64
def image_to_base64(img_path):
    if os.path.exists(img_path):
        with open(img_path, "rb") as f:
            data = f.read()
            encoded = base64.b64encode(data).decode()
            return f"data:image/jpeg;base64,{encoded}"
    return None

df = pd.DataFrame({
        "Imagem": [image_to_base64("img/mercado_hipotetico_1.jpeg"), image_to_base64("img/mercado_hipotetico_2.jpeg"), image_to_base64("img/mercado_hipotetico_3.jpeg")],
        "Descricao": ["Mercado (Curitiba - Hauer)", "Mercado (Curitiba - Portão)", "Mercado (Colombo)"],
        "Status": [True, False, True],
        "Volume": [120, 200, 100],
        "Ultima_alteracao": ["2026-01-01 22:00:00", "2024-02-04 22:30:00", "2025-06-01 23:00:00"]
        
     })


# Criando um layout de duas colunas para o conteúdo
col1, col2 = st.columns([1, 3], gap="xxsmall", vertical_alignment="center")

with col1:
    #st.image("img/svgviewer-output.svg")
    st.markdown(svg_code, unsafe_allow_html=True)
with col2:
    st.title("PAINEL DE CONTROLE", text_alignment="left", anchor=False)
    
with st.container(horizontal_alignment="center"):
    st.write("<p style=\"text-align: center;\">Aqui você pode monitorar e gerenciar suas operações de forma eficiente.</p>", unsafe_allow_html=True)
    
st.divider()

selection = st.dataframe(
    df.style.highlight_max(subset=["Volume"], color="#FF4B4B"),
    column_config={
        "Descricao": st.column_config.TextColumn("Descrição", width="auto"),
        #"Status": st.column_config.TextColumn("Status", width="auto"),
        "Volume": st.column_config.NumberColumn("Volume", width="auto"),
        "Imagem": st.column_config.ImageColumn("Mercado", width="50"),
        "Ultima_alteracao": st.column_config.DatetimeColumn("Última Alteração", width="auto", format="DD/MM/YYYY HH:mm")
    },
    hide_index=True,
    selection_mode="single-row",
    on_select="rerun"
)

with st.container(border=1):
    #st.expander("Detalhes do Mercado", expanded=False).write("Aqui você pode adicionar detalhes adicionais sobre o mercado selecionado, como histórico de preços, análises de concorrência, ou qualquer outra informação relevante para a tomada de decisões.")
    
    with st.expander("Programação de Preços - Futuros", expanded=False):
        st.dataframe(
            data= {"Produto": ["Produto A", "Produto B", "Produto C"], "Preço Atual": [10.99, 15.49, 8.75], "Preço Futuro": [11.49, 14.99, 9.25], "Data de Alteração": ["2024-07-01", "2024-07-01", "2024-07-01"]},
            column_config={
                "Produto": st.column_config.TextColumn("Produto", width="auto"),
                "Preço Atual": st.column_config.NumberColumn("Preço Atual", width="auto", format="%.2f"),
                "Preço Futuro": st.column_config.NumberColumn("Preço Futuro", width="auto", format="%.2f"),
                "Data de Alteração": st.column_config.DatetimeColumn("Data de Alteração", width="auto", format="DD/MM/YYYY")
            }
        )
    
    
    
    #st.header("Programação de Preços")
    
    
    #st.button("Atualizar Dados", type="primary", use_container_width=True)
    