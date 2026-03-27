from main import app
from flask import render_template, request, redirect, url_for, session, flash
import json, os
from datetime import datetime, date


UPLOAD_FOLDER = "static/imagens"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def carregar_dados(arquivo): # Função para Ler qualquer JSON
    if os.path.exists(arquivo) and os.path.getsize(arquivo) > 0:
        with open(arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    return []     # Retorna uma lista vazia se o arquivo não existir ou estiver vazio


def ler_espacos(): # função de ler_espacos
    return carregar_dados("espacos.json")


@app.route("/inicio")
def inicio():
    espacos = ler_espacos()
    reservas = carregar_dados("reservas.json")
    hoje = date.today().strftime('%Y-%m-%d')
    disponiveis_hoje = 0
 
    for espaco in espacos: # Verifica se cada espaço está alugado AGORA     
        id_f = espaco['nome'].lower().replace(' ', '-') # Formata o nome do espaço para uso na URL
        alugado = False
        
        for r in reservas:
            if r['id_espaco'] == id_f and r['data'] == hoje:
                
                alugado = True # Se a data de hoje já tem uma reserva, está ALUGADO o dia todo.
                break
                    
        espaco['reservado_hoje'] = alugado
        
        if not alugado:
            disponiveis_hoje += 1

    return render_template("index.html", espacos=espacos, nome_usuario=session.get('usuario_logado'), disponiveis=disponiveis_hoje ) # CRÍTICO: Passa o nome para o index.html


@app.route("/cadastro-novo-espaco", methods=["POST", "GET"])  # O nome foi alterado para evitar o conflito que estava causando o BuildError
def cadastro_novo_espaco():
    if request.method == "POST":
        espacos = ler_espacos()
        
        arquivo = request.files.get("imagem")
        nome_img = "imagens/padrao.jpg"
        if arquivo and arquivo.filename:  # Salva a imagem e define o caminho
            caminho_completo = os.path.join(UPLOAD_FOLDER, arquivo.filename)
            arquivo.save(caminho_completo)
            nome_img = f"imagens/{arquivo.filename}"

        espacos.append({
            "nome": request.form["nome"],
            "descricao_curta": request.form["descricao_curta"],
            "descricao_longa": request.form["descricao_longa"],
            "capacidade": request.form["capacidade"], 
            "preco": request.form["preco"],
            "telefone": request.form["telefone"],
            "imagem": nome_img
        })

        with open("espacos.json", "w", encoding="utf-8") as f:
            json.dump(espacos, f, indent=4, ensure_ascii=False)
        
        flash("Espaço cadastrado com sucesso!", "sucesso")
        return redirect(url_for('inicio'))
        
    return redirect(url_for('inicio')) # Se for um GET direto, volta para o início

@app.route('/reservar-detalhe/<id_espaco>')
def reservar_detalhe(id_espaco):
    espaco = None
    for e in ler_espacos():
        nome_formatado = e['nome'].lower().replace(' ', '-')
        if nome_formatado == id_espaco:
            espaco = e
            break
            
    if espaco is None:
        flash('Espaço não encontrado.', 'erro')
        return redirect(url_for('inicio'))
        
    return render_template('reserva.html', 
                           espaco=espaco, 
                           id_espaco_formatado=id_espaco,
                           nome_usuario=session.get('usuario_logado'))
    

@app.route("/reservar", methods=["POST"])
def reservar_espaco():
    if 'usuario_logado' not in session:
        flash('Você precisa estar logado para fazer uma reserva.', 'erro')
        return redirect(url_for('login')) 

    dados = request.form
    reservas = carregar_dados("reservas.json")
    id_espaco_solicitado = dados.get('id_espaco')
    data_reserva = dados.get('data')
    hora_inicio_str = dados.get('hora_inicio')
    hora_fim_str = dados.get('hora_fim')

    try:         # Tenta converter a data para um objeto Python
        data_solicitada = datetime.strptime(data_reserva, '%Y-%m-%d').date()
    except ValueError:
        flash("Formato de data inválido.", "erro")
        return redirect(url_for('reservar_detalhe', id_espaco=id_espaco_solicitado))
        
    hoje = date.today()
    
    if data_solicitada < hoje:
        flash("Você não pode reservar um espaço para uma data que já passou!", "erro")
        return redirect(url_for('reservar_detalhe', id_espaco=id_espaco_solicitado))

    for r in reservas:  # Lógica de verificação de conflito de horário
        
        if r['id_espaco'] == id_espaco_solicitado and r['data'] == data_reserva: # Verifica se há sobreposição de horário
            

                flash("Dia já reservado! Por favor, escolha outro período.", "erro")
                return redirect(url_for('reservar_detalhe', id_espaco=id_espaco_solicitado))
            
      
    reservas.append({ # ... (restante do código para salvar a reserva) ...
        "usuario": session['usuario_logado'],
        "id_espaco": id_espaco_solicitado,
        "data": data_reserva,
        "hora_inicio": hora_inicio_str if hora_inicio_str else "00:00",
        "hora_fim": hora_fim_str if hora_fim_str else "23:59",
    })

    with open("reservas.json", "w", encoding="utf-8") as f:
        json.dump(reservas, f, indent=4, ensure_ascii=False)

    flash("Reserva feita com sucesso!", "sucesso")
    return redirect(url_for('inicio'))


@app.route("/agenda") 
def agenda():
    reservas = carregar_dados("reservas.json")  #Carrega as reservas usando a função que já existe no seu código

    espacos = ler_espacos()  # Busca todos os espaços para mostrar o nome completo (não só o ID)
    
    mapa_espacos = {e['nome'].lower().replace(' ', '-'): e['nome'] for e in espacos}  # Dicionário para mapear ID formatado -> Nome Completo do Espaço

    reservas_formatadas = []    # Formata as reservas para serem mais fáceis de exibir
    for r in reservas:
        reservas_formatadas.append({    # Usa o mapa para exibir o nome completo
            'usuario': r['usuario'],
            'nome_espaco': mapa_espacos.get(r['id_espaco'], 'Espaço Desconhecido'),
            'data': r['data'],
            'hora_inicio': r['hora_inicio'],
            'hora_fim': r['hora_fim']
        })

    return render_template("agenda.html", 
                           reservas=reservas_formatadas, # Lista de reservas enviada!
                           nome_usuario=session.get('usuario_logado'))