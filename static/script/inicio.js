// parte do cadastro
const modal = document.getElementById("modal");
const abrir = document.getElementById("abrirModal");
const fechar = document.getElementById("fecharModal");

// para abrir a janelinha (modal)
abrir.onclick = () => {
    modal.style.display = "flex";
}

// fechar a janelinha
fechar.onclick = () => {
    modal.style.display = "none";
}


// parte da aba dos detalhes
const modalDetalhes = document.getElementById("modal-detalhe");
const btnFecharDetalhes = document.getElementById("fecharDetalhes");

// Elementos dentro do modal
const imgDetalhe = document.getElementById("detalhe-imagem");
const nomeDetalhe = document.getElementById("detalhe-nome");
const descDetalhe = document.getElementById("detalhe-descricao");
const capDetalhe = document.getElementById("detalhe-capacidade");
const precoDetalhe = document.getElementById("detalhe-preco");

// Todos os botões "Ver detalhes"
const botoesDetalhes = document.querySelectorAll(".btn-ver-detalhes");

botoesDetalhes.forEach(botao => {
    botao.onclick = () => {
        const nome = botao.getAttribute("data-nome");
        const descricao = botao.getAttribute("data-descricao");
        const capacidade = botao.getAttribute("data-capacidade");
        const preco = botao.getAttribute("data-preco");
        const imagem = botao.getAttribute("data-imagem");
        const telefone = botao.getAttribute("data-telefone");

        // Preenche os dados do modal
        nomeDetalhe.textContent = nome;
        descDetalhe.textContent = descricao;
        imgDetalhe.src = imagem;
        imgDetalhe.alt = nome;

        // Abre o modal
        modalDetalhes.style.display = "flex";
    }
});

// Fechar com o icone do bootstrap
if (btnFecharDetalhes) {
    btnFecharDetalhes.onclick = () => {
        modalDetalhes.style.display = "none";
    }
}