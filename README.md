# 🚀 Space Loc - Sistema de Gerenciamento de Locação de Espaços

Qualquer dúvida entrar em contato por email/ **ssnetoal@gmail.com** ou por celular/ **(79) 98846-1801**


## ⚙️ Instruções de Instalação e Execução
   
    ### Pré-requisitos:
        1 - Python 3.8 ou superior instalado no computador
        2 - Flask instalado

## Como instalar o flask:
    Abra o terminal do vs code e cole o seguinte comando
 -> **pip install flask**

## Como rodar:
    Após baixar você entra na parta main e clicar para executar o código
    1 - Em seguida no terminal abre um link (Pressionado Control clique)
    2 - Após isso vai abrir a página de login, faça seu cadastro e em seguida entre 

## 🎯 Objetivo do Projeto

O **Space Loc** é um sistema web completo para gerenciamento de locação de espaços como salas de reunião, laboratórios, auditórios e ambientes de coworking. Inspirado nas instalações de inovação do **CAJUHUB**, o sistema permite:

- Cadastro e visualização de espaços disponíveis
- Cadastro e autenticação de usuários
- Reserva de espaços com prevenção automática de conflitos de horário
- Visualização da agenda geral de ocupação

O projeto atende **todos os requisitos mínimos obrigatórios** do item 5.4.3 do edital e inclui melhorias de usabilidade e experiência do usuário.

## ✨ Funcionalidades Implementadas

| Funcionalidade                                           | Descrição |                                                       | Atende Edital |

| Cadastro de espaços             | Formulário completo com nome, descrições, capacidade, preço/hora, telefone e upload de foto  | Item a
| Listagem de espaços             | Cards dinâmicos na página inicial com status em tempo real (disponível/alugado hoje)         | Item a       
| Cadastro de usuários            | Tela dedicada para criação de conta (nome e senha)                                           | Item b 
| Autenticação                    | Login obrigatório para realizar reservas, com sessão persistente                             | Item b    
| Reserva de espaços              | Seleção de data e horários com validação no back-end                                         | Item c      
| Prevenção de conflitos          | Verificação automática de sobreposição de horários no mesmo espaço e data                    | Item c       
| Agenda de ocupação              | Página dedicada com todas as reservas, exibindo espaço, usuário, data e horário              | Item d      
| Interface intuitiva             | Navegação clara, design responsivo, modais, feedback visual (flashes)                        | Item e       

### Funcionalidades Adicionais (Inovações)
- Status em tempo real: indica se o espaço está alugado no dia
- Upload de imagens personalizadas para cada espaço (com fallback para imagem padrão)
- Saudação personalizada ao usuário logado
- Design moderno e consistente em todas as páginas
- Mensagens de sucesso/erro claras (Flask flashes)
- Exibição das reservas existentes do espaço na tela de reserva (auxilia no planejamento)

## 🛡️ Limitações e Melhorias Futuras

### Limitações:
- Uso de JSON como banco de dados (simples, mas não escalável); senhas sem hash (para demo)

### Melhorias:
- Integração com banco real (SQLite/MySQL), hashing de senhas, filtros avançados na agenda, integração com calendário externo.

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3 + Flask
- **Persistência de dados**: Arquivos JSON (`espacos.json`, `usuarios.json`, `reservas.json`)
- **Frontend**: HTML5, CSS3 (com variáveis e responsividade), Jinja2, JavaScript (modais e interações)
- **Bibliotecas Python**: Flask, datetime, os
- **Fontes**: Google Fonts (Poppins)

## 📂 Estrutura do Projeto

space-loc/

main.py                  -> Inicialização da aplicação Flask
auth.py                  -> Rotas de login e cadastro de usuários
espaco.py                -> Rotas de espaços, reservas e agenda


static/
    style.css            -> Estilos principais
    agenda.css           -> Estilos da página de agenda
    reserva.css          -> Estilos da página de reserva
l    ogin.css            -> Estilos da tela de login
    cadastro.css         -> Estilos da tela de cadastro
    imagens/             -> Imagens dos espaços e logo

script/
    inicio.js        -> Controle de modais (cadastro e detalhes)


   
templates/
    index.html           -> Página inicial com cards de espaços
    agenda.html          -> Visualização da agenda geral
    reserva.html         -> Formulário de reserva
    login.html           -> Tela de login
    cadastro.html        -> Tela de cadastro de usuário


espacos.json             -> Dados dos espaços cadastrados
usuarios.json            -> Dados dos usuários
reservas.json            -> Dados das reservas
README.md                -> Esta documentação