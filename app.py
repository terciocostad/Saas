import streamlit as st
import google.generativeai as genai
import os

# --- CONFIGURAÇÃO DA MÁQUINA (Você vai pegar sua chave grátis no Google) ---
# Para rodar localmente, substitua 'SUA_API_KEY' pela chave real.
# No servidor, usaremos "Secrets" para segurança.
API_KEY = os.environ.get("GEMINI_API_KEY") 

def otimizar_candidatura(vaga, curriculo):
    if not API_KEY:
        return "Erro: Chave de API não configurada."
    
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""
    Aja como um recrutador especialista em RH internacional.
    
    DESCRIÇÃO DA VAGA:
    {vaga}
    
    CURRÍCULO DO CANDIDATO:
    {curriculo}
    
    TAREFA:
    1. Crie uma Carta de Apresentação (Cover Letter) altamente persuasiva conectando os pontos fortes do candidato à vaga.
    2. Liste 3 pontos que o candidato deve melhorar no currículo para essa vaga específica.
    3. Dê uma nota de 0 a 100 de compatibilidade.
    """
    
    response = model.generate_content(prompt)
    return response.text

# --- INTERFACE DO USUÁRIO (O que o cliente vê) ---
st.set_page_config(page_title="Gerador de Empregos IA", page_icon="🚀")

st.title("🚀 Acelerador de Carreiras IA")
st.write("Aumente suas chances de ser contratado usando Inteligência Artificial.")

# Entradas
col1, col2 = st.columns(2)
with col1:
    vaga_text = st.text_area("Cole a Descrição da Vaga Aqui", height=200)
with col2:
    cv_text = st.text_area("Cole seu Currículo (Texto) Aqui", height=200)

# Botão de Ação
if st.button("Gerar Minha Candidatura Perfeita"):
    if not API_KEY:
        st.error("⚠️ O dono do site precisa configurar a Chave de API.")
    elif vaga_text and cv_text:
        with st.spinner('A IA está trabalhando para você...'):
            resultado = otimizar_candidatura(vaga_text, cv_text)
            st.success("Pronto!")
            st.markdown(resultado)
    else:
        st.warning("Por favor, preencha os dois campos acima.")

# --- RODAPÉ (Onde você pode vender serviços extras) ---
st.markdown("---")
st.write("💡 Gostou? [Clique aqui para contratar minha consultoria personalizada](#)")
