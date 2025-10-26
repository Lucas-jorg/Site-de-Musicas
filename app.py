# Parte do Style do Site, cores, nomes e slides.

/* style.css */

/* Estiliza o contêiner principal do aplicativo para o fundo */
[data-testid="stAppViewContainer"] {
    background-color: hwb(0 0% 100%); /* Cor de fundo escura, um cinza bem escuro */
}

/* Ou, para usar uma imagem de fundo, use o seletor principal */
[data-testid="stAppViewContainer"] {
    background-image: url('https://pop.inquirer.net/files/2023/02/Chris-brown-defens-pop-inqpop.png');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* Muda a cor do título */
h1 {
    color: oklch(9.693% 0.00001 271.152); /* Um verde vibrante */
}

/* Muda a cor do texto padrão e dos rótulos */
p, label, .stMarkdown, .css-1iyx4r8 {
    color: #F0F0F0; /* Um cinza claro para o texto */
}

/* Estiliza os botões */
.stButton>button {
    background-color: #F8B400;
    color: white;
    font-weight: bold;
    border-radius: 5px;
}

.stButton>button:hover {
    background-color: #E6A200; /* Cor um pouco mais escura ao passar o mouse */
}

/* Estiliza os campos de texto */
.stTextInput>div>div>input {
    background-color: #383838;
    color: #F0F0F0;
    border-radius: 5px;
}

/* Esconde a barra superior do Streamlit */
header[data-testid="stHeader"] {
    display: none;
}

/* Esconde o rodapé padrão do Streamlit */
footer {
    visibility: hidden;
}

/* Remove a margem superior que sobra */
main.block-container {
    padding-top: 0rem;
}

body {
    background-color: #000;
    color: #fff;
}
