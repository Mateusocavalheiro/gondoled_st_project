import streamlit as st
import requests
import random

# --- Configurações da API ---
API_URL = "https://gondoled003-gvdqfgduhpg5f0eg.brazilsouth-01.azurewebsites.net/esp32"
CHAVE_SECRETA = "Senha_2026!" # Deve ser exatamente a mesma do backend

st.set_page_config(page_title="Simulador ESP32", page_icon="🤖", layout="centered")

st.title("🤖 Simulador de Hardware (ESP32)")
st.markdown("Use esta ferramenta para simular a primeira conexão de uma nova etiqueta na rede.")
st.divider()

# Função para gerar um MAC Address aleatório realista
def gerar_mac_aleatorio():
    mac = [random.randint(0x00, 0xff) for _ in range(6)]
    return ':'.join(map(lambda x: f"{x:02X}", mac))

# Variável de estado para segurar o MAC na tela
if 'mac_gerado' not in st.session_state:
    st.session_state.mac_gerado = gerar_mac_aleatorio()

col1, col2 = st.columns([3, 1])
with col1:
    mac_input = st.text_input("Endereço MAC da Etiqueta", value=st.session_state.mac_gerado, max_chars=17)
with col2:
    st.write("")
    st.write("")
    if st.button("🎲 Gerar Novo MAC"):
        st.session_state.mac_gerado = gerar_mac_aleatorio()
        st.rerun()

st.subheader("Dados Iniciais do Produto")
st.info("Quando um ESP32 liga pela primeira vez, ele se cadastra com dados vazios ou padrão para você preencher depois no Painel Admin.")

with st.form("form_simulador"):
    nome = st.text_input("Nome do Produto", value="Produto Não Configurado")
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        preco = st.number_input("Preço Inicial (R$)", value=0.00, step=0.01)
    with col_p2:
        preco_clube = st.number_input("Preço Clube (R$)", value=0.00, step=0.01)
    
    validade = st.text_input("Prazo de Validade", value="---")
    
    submit = st.form_submit_button("🔌 Simular: Ligar ESP32 na Tomada", type="primary", use_container_width=True)

    if submit:
        # Monta o pacote de dados (JSON)
        payload = {
            "mac": mac_input,
            "nome_produto": nome,
            "preco": preco,
            "preco_clube": preco_clube,
            "prazo_validade": validade
        }
        
        # Monta o cabeçalho com a chave de segurança (Igual fizemos no código C++)
        headers = {
            "X-API-Key": CHAVE_SECRETA
        }
        
        with st.spinner("Enviando requisição POST para a FastAPI..."):
            try:
                # Dispara o POST
                resposta = requests.post(f"{API_URL}/registrar", json=payload, headers=headers)
                
                st.divider()
                st.subheader("📡 Resposta do Servidor")
                
                if resposta.status_code == 200:
                    st.success(f"✅ Sucesso! O servidor Azure aceitou o cadastro. (Código {resposta.status_code})")
                    st.json(resposta.json())
                elif resposta.status_code == 403:
                    st.error(f"⛔ Acesso Negado! A API Key está incorreta. (Código {resposta.status_code})")
                    st.json(resposta.json())
                else:
                    st.warning(f"⚠️ Erro inesperado. (Código {resposta.status_code})")
                    st.text(resposta.text)
                    
            except requests.exceptions.ConnectionError:
                st.error("🚨 Erro de Conexão! A sua FastAPI não está rodando. Ligue o servidor uvicorn primeiro.")