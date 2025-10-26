# Site-de-Musicas a parte do App

# Para rodar o código digite no terminal: "streamlit run App.py" que é o nome do arquivo

import streamlit as st
import urllib.parse

# --- Configurações da Página e CSS ---
# Carrega o arquivo CSS
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css("style.css")

# --- Título e Conteúdo do Site ---
st.title("Encontre a sua música favorita!!")
st.write("As mais tocadas você só encontra aqui!")
st.image("https://wallpapers.com/images/hd/grayscale-photography-chris-brown-9m6fexrltlez35cx.jpg")

# --- Campos de Entrada ---
cantor = st.text_input("Digite o nome do cantor:", key="cantor")
musica = st.text_input("Digite o nome da música:", key="musica")

# --- Botão de Pesquisa ---
pesquisar = st.button("Buscar")

# --- Lógica para Redirecionar ao YouTube ---
if pesquisar:
    if cantor and musica:
        # Codifica a busca para ser usada em uma URL
        query = urllib.parse.quote(f"{cantor} {musica}")
        
        # Constrói a URL de busca do YouTube
        youtube_url = f"https://www.youtube.com/results?search_query={query}"
        
        # Exibe o link para redirecionar o usuário
        st.success("Música encontrada!")
        st.markdown(f"**[Clique aqui para assistir a {musica} de {cantor} no YouTube]({youtube_url})**")
    else:
        st.error("Por favor, preencha o nome do cantor e da música.")
