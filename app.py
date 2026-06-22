import eventlet
eventlet.monkey_patch(all=True) # Força a correção em absolutamente tudo antes de carregar o Flask

import os
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
import random
import copy
import re

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)

# Configuração refinada para garantir o funcionamento do WebSocket no Render
socketio = SocketIO(
    app, 
    cors_allowed_origins="*", 
    async_mode='eventlet', 
    ping_timeout=60, 
    ping_interval=25
)

# Banco de dados original de cartas
ORIGINAL_CARDS = {
    "fase1": {
        "H": [
            "DE 0 A 10, quão tarado você está se sentindo agora e o que te faria chegar ao 10?",
            "Qual foi o pensamento mais safado que você teve comigo hoje enquanto pensava na vida?",
            "O que você prefere: me ver totalmente nua ou de salto alto e calcinha fio-dental com fenda?",
            "Tire a sua camisa de forma bem lenta, fazendo uma pose provocante só para mim.",
            "Chupe e morda o lóbulo da minha orelha enquanto sussurra a coisa mais suja que quer fazer comigo hoje.",
            "Venha por trás de mim, puxe meu corpo contra o seu e aperte meus seios por cima da roupa com firmeza."
        ],
        "M": [
            "O que eu faço na cama que te dá tanto tesão a ponto de te fazer perder o controle?",
            "Qual é o seu maior fetiche visual? O que eu visto ou faço que liga o seu modo ninfomaníaca na hora?",
            "Existe algum lugar público ou inusitado onde você ainda tem desejo de transar comigo?",
            "Prenda o seu cabelo, olhe para mim com o olhar mais safado que tiver e lamba os seus próprios lábios devagar.",
            "Faça um biquinho sexy e passe a mão pelos seus próprios seios olhando fixamente nos meus olhos.",
            "Vá até o guarda-roupa e coloque o seu par de saltos mais altos e sexy, mesmo que esteja de lingerie ou sem nada. Dê uma caminhada lenta pelo quarto e pare na minha frente.",
            "Sentada na minha frente, use o salto alto para acariciar levemente as minhas pernas e a minha intimidade por cima da calça.",
            "Tire um dos saltos e use a planta do seu pé descalço para massagear o meu membro por cima do tecido da calça/cueca por 1 minuto."
        ],
        "A": [
            "Qual lingerie ou roupa que o outro usou que você nunca esqueceu o tesão que sentiu?",
            "Se você pudesse descrever o outro na cama usando apenas três palavras bem obscenas, quais seriam?",
            "Aproxime-se e dê uma mordida de leve no lábio inferior do outro, puxando antes de soltar com um beijo.",
            "Tire uma peça da sua própria roupa de forma provocante olhando nos olhos do outro.",
            "Chupe um dos dedos da mão do outro como se estivesse saboreando a coisa mais gostosa do mundo.",
            "Quem sorteou deve pegar o óleo corporal, espalhar nas mãos e fazer uma massagem intensamente lenta nas costas e glúteos do outro por 2 minutos."
        ]
    },
    "fase2": {
        "H": [
            "Use seus dedos e sua boca para excitar intensamente a minha intimidade por 2 minutos, mas pare imediatamente quando eu mandar.",
            "Tire a calça e a cueca agora. Você vai jogar o resto desta rodada completamente nu.",
            "Vá até a cozinha e traga uma pedra de gelo. Use sua boca para passar esse gelo nos meus mamilos e na minha barriga por 1 minuto.",
            "Tire a minha calcinha usando apenas os seus dentes, sem usar as mãos.",
            "Sente-se na minha frente e comece a se masturbar olhando nos meus olhos até eu mandar você parar.",
            "Fique de joelhos e lamba as minhas pernas subindo devagar até a borda da minha calcinha por 1 minuto.",
            "Pegue o sugador de clitóris (a rosa), coloque na velocidade média e use na intimidade dela por 2 minutos seguidos. Ela não pode fechar as pernas.",
            "Passe un pouco de gel lubrificante ou de aquecimento na intimidade dela e use o vibrador para massagear toda a região externa por 2 minutos.",
            "Sente-se aos pés dela. Pegue o óleo ou gel, faça uma massagem bem caprichada e firme nos pés dela, subindo os beijos pelas pernas por 2 minutos.",
            "Deite-se de costas e abra as pernas devagar. Vou lubrificar meus dedos e usar minhas unhas (com muito cuidado e leveza) para arrastar e fazer cócegas eróticas na sua virilha e nos grandes lábios por 1 minuto, sem penetrar."
        ],
        "M": [
            "Sente no meu colo de frente para mim, rebole devagar e sussurre no meu ouvido o quão molhada você já está por 1 minuto.",
            "Tire o seu sutiã (ou blusa) de forma bem lenta e sensual, deixando seus seios totalmente livres para mim.",
            "Tire a sua calcinha discretamente por baixo da roupa e jogue ela no meu rosto.",
            "Abaixe-se e lamba e chupe o meu membro por cima do tecido da minha cueca por 45 segundos.",
            "Coloque a mão por dentro da minha calça e segure o meu membro para sentir o quanto eu estou duro por sua causa por 1 minuto.",
            "Sente-se de costas no meu colo, guie a minha mão para dentro da sua roupa e me mostre exatamente onde quer ser toda.",
            "Coloque o seu pé direito na minha boca. Eu vou lamber e chupar os seus dedos e o arco do seu pé por 1 minuto enquanto você assiste.",
            "Deite-se na cama usando apenas os saltos altos. Pegue o vibrador, passe gel nele e use na sua intimidade por 1 minuto enquanto eu apenas assisto.",
            "Sente-se na minha frente. Segure o meu membro ereto com uma das mãos e use as unhas da outra mão para contornar e arrastar bem de leve toda a extensão da cabeça do pênis (glande) por 45 segundos."
        ],
        "A": [
            "Use o seu cinto ou uma gravata para amarrar frouxamente as mãos do outro para trás pelas próximas duas rodadas.",
            "Faça uma massagem intensamente sensual na parte interna das coxas do outro por 2 minutos, beijando bem perto da intimidade.",
            "Tire uma peça de roupa do outro usando apenas os seus dentes.",
            "Dê 5 palmadas firmes e estaladas na bunda nua do outro, do jeito que faz o corpo arrepiar.",
            "Deite de costas e deixe o outro usar a língua para traçar uma linha reta desde o seu umbigo até a sua virilha por 1 minuto."
        ]
    },
    "fase3": {
        "H": [
            "POSIÇÃO: Me pegue de surpresa, me vire de costas na posição de quatro, puxe meu cabelo com carinho e penetre com força até a próxima carta.",
            "POSIÇÃO: Deite de costas. Eu vou sentar no seu membro na posição de Cowboy Invertido (de costas para você), e você vai guiar o ritmo.",
            "Me pegue no colo, me leve até a cama e me dê um beijo de tirar o fôlego enquanto me prensa contra o colchão antes de me possuir.",
            "Deite na cama e feche os olhos. Vou subir em você e comandar o sexo por 2 minutos; você não pode se mover.",
            "Diga com voz firme e dominante exatamente em qual buraco ou de qual jeito você vai me usar agora.",
            "Prenda meus dois pulsos acima da minha cabeça com apenas uma das suas mãos e penetre-me olhando no fundo dos meus olhos por 1 minuto.",
            "Pegue o plug anal, passe bastante lubrificante e, com muito cuidado, introduza-o nela. Deixe a pedra brilhosa à mostra enquanto transam de quatro.",
            "Enquanto penetra nela por trás, segure o dildo de borracha (ou vibrador) com uma das mãos e use-o para estimulá-la pela frente ao mesmo tempo por 2 minutos.",
            "Deixe-me assumir o controle total. Vou te penetrar por trás (de quatro) e usar uma das minhas mãos para puxar levemente o seu cabelo, enquanto a outra mão arrasta as unhas pelas suas costas descendo até a sua intimidade."
        ],
        "M": [
            "POSIÇÃO: Fique de quatro na cama. Eu vou subir atrás de você para te pegar no estilo 'estocada profunda', enquanto você olha para trás para ver entrar.",
            "POSIÇÃO: Deite na cama com as pernas jogadas por cima dos meus ombros (Frango Assado) para que eu consiga ir o mais fundo possível.",
            "Deite-se de costas e deixe-me sentar no seu rosto. Quero sentir a sua língua na minha intimidade enquanto esfrego meu corpo em você por 1 minuto.",
            "Toque-se na minha frente na cama enquanto eu te penetro. Quero ver seus dedos trabalhando junto com o meu ritmo por 2 minutos.",
            "Sente-se na ponta da cama e abra bem as pernas, deixando sua intimidade totalmente exposta para eu penetrar enquanto você assiste.",
            "Abaixe-se e chupe o meu membro intensamente até eu sentir que vou perder o controle, parando apenas no último segundo.",
            "COWBOY COM SALTO: Sente-se na cama e deixe ela por cima de você. Detalhe obrigatório: ela deve continuar usando apenas os saltos altos.",
            "Durante a penetração, estique uma das suas pernas e coloque o seu pé no meu ombro. Quero olhar para o seu salto alto enquanto sinto o atrito.",
            "O DILDO DE BORRACHA: Fique de quatro na cama. Pegue o dildo de borracha com a sua mão e comece a penetrar a si mesma devagar, me mostrando o ritmo por 1 minuto.",
            "Enquanto eu te penetro no ritmo que você escolher, jogue suas mãos para trás, segure minhas nádegas e crave/arraste suas unhas na minha bunda a cada estocada."
        ],
        "A": [
            "POSIÇÃO: Deitem na posição clássica, mas o homem deve erguer o quadril da mulher com almofadas e dar tapas na bunda dela a cada estocada.",
            "POSIÇÃO (A Colher): Deitem-se de lado, encaixados de costas (estilo conchinha) para uma penetração lenta e profunda com toques nos seios.",
            "Mudem de posição imediatamente para o lugar mais inusitado do quarto (ex: tapete, contra a parede ou cadeira).",
            "Continuem transando na posição atual, mas ambos estão proibidos de se beijar na boca pelos próximos 2 minutos.",
            "O homem deve segurar a mulher contra a parede e penetrá-la dali mesmo, sustentando o peso dela pelas coxas.",
            "Interrompam a penetração por 30 segundos. Fiquem se olhando bem de perto, trocando carícias íntimas com os dedos, aumentando o desespero.",
            "DESEJO FINAL: Esqueçam os celulares. Escolham a posição favorita de vocês agora e terminem o que começaram até os dois gozarem."
        ]
    }
}

DICE_DATA = {
    "acoes": [
        "Lamber intensamente", 
        "Chupar e morder de leve", 
        "Dar beijos quentes e molhados em", 
        "Soprar suavemente após lamber", 
        "Passar a ponta da língua bem devagar por", 
        "Passar gel / óleo com a boca em", 
        "Dar palmadas em",
        "Arrastar as unhas bem levemente por",
        "Estimular com a ponta dos dedos"
    ],
    "corpo": [
        "o Pescoço", 
        "o Pé descalço", 
        "os Dedos do pé", 
        "as Costas", 
        "a Nuca", 
        "o Abdômen / Barriga", 
        "a Virilha", 
        "a Bunda nua", 
        "os Mamilos", 
        "a Coxa interna",
        "a Cabeça do pênis (glande)",
        "o Clitóris e os grandes lábios"
    ]
}

SESSION_CARDS = copy.deepcopy(ORIGINAL_CARDS)

game_state = {
    "players": {}, 
    "current_player": None,
    "target_player": None,
    "current_cards": {},
    "game_started": False
}

def discover_time(text):
    text_lower = text.lower()
    min_match = re.search(r'(\d+)\s*minuto', text_lower)
    if min_match:
        return int(min_match.group(1)) * 60
    sec_match = re.search(r'(\d+)\s*segundo', text_lower)
    if sec_match:
        return int(sec_match.group(1))
    return 0

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('join_game')
def handle_join(data):
    player_name = data.get('name')
    gender = data.get('gender')
    if len(game_state["players"]) < 2:
        game_state["players"][request.sid] = {"name": player_name, "gender": gender, "ready": False}
        update_all_clients()
    else:
        emit('error', {'msg': 'O casal já está na sala!'})

@socketio.on('player_ready')
def handle_ready():
    global SESSION_CARDS
    if request.sid in game_state["players"]:
        game_state["players"][request.sid]["ready"] = True
        p_ids = list(game_state["players"].keys())
        
        if len(p_ids) == 2 and all(game_state["players"][uid]["ready"] for uid in p_ids):
            game_state["game_started"] = True
            SESSION_CARDS = copy.deepcopy(ORIGINAL_CARDS)
            
            random.shuffle(p_ids)
            game_state["current_player"] = p_ids[0]
            game_state["target_player"] = p_ids[1]
            
            socketio.emit('start_roulette_animation', {
                'winner_id': game_state["current_player"],
                'winner_name': game_state["players"][game_state["current_player"]]["name"]
            })
            return
            
        update_all_clients()

@socketio.on('draw_card')
def handle_draw(data):
    if not game_state["game_started"]: return
    fase = data.get('fase')
    if request.sid != game_state["current_player"]: return 
    
    target_sid = game_state["target_player"]
    target_gender = game_state["players"][target_sid]["gender"]
    
    if fase in SESSION_CARDS:
        pool_genero = SESSION_CARDS[fase][target_gender]
        pool_ambos = SESSION_CARDS[fase]["A"]
        
        if not pool_genero and not pool_ambos:
            SESSION_CARDS[fase][target_gender] = copy.deepcopy(ORIGINAL_CARDS[fase][target_gender])
            SESSION_CARDS[fase]["A"] = copy.deepcopy(ORIGINAL_CARDS[fase]["A"])
            pool_genero = SESSION_CARDS[fase][target_gender]
            pool_ambos = SESSION_CARDS[fase]["A"]

        chosen_pool_key = random.choice([k for k in [target_gender, "A"] if SESSION_CARDS[fase][k]])
        text = random.choice(SESSION_CARDS[fase][chosen_pool_key])
        SESSION_CARDS[fase][chosen_pool_key].remove(text)
        
        time_seconds = discover_time(text)
        fase_labels = {"fase1": "🧊 AQUECIMENTO", "fase2": "🔥 PRELIMINAR", "fase3": "👅 O ATO"}
        
        game_state["current_cards"] = {
            "type": fase_labels[fase], 
            "text": text,
            "duration": time_seconds
        }
        update_all_clients()

@socketio.on('roll_dice')
def handle_roll_dice():
    if not game_state["game_started"]: return
    if request.sid != game_state["current_player"]: return
    
    if DICE_DATA["acoes"] and DICE_DATA["corpo"]:
        acao = random.choice(DICE_DATA["acoes"])
        corpo = random.choice(DICE_DATA["corpo"])
        
        text = f"Sua missão com o parceiro agora é:\n\n👉 {acao} {corpo}."
        time_seconds = discover_time(text)
        
        game_state["current_cards"] = {
            "type": "🎲 DADOS ERÓTICOS",
            "text": text,
            "duration": time_seconds
        }
        update_all_clients()

@socketio.on('start_synced_timer')
def handle_start_timer(data):
    socketio.emit('trigger_visual_timer', {'duration': data.get('duration')})

@socketio.on('next_turn')
def handle_next_turn():
    if not game_state["game_started"]: return
    if request.sid != game_state["current_player"]: return
    p_ids = list(game_state["players"].keys())
    if len(p_ids) == 2:
        game_state["current_player"], game_state["target_player"] = game_state["target_player"], game_state["current_player"]
        game_state["current_cards"] = {}
        update_all_clients()

@socketio.on('request_deck')
def handle_request_deck():
    player = game_state["players"].get(request.sid)
    if not player: return
    target_deck = "M" if player["gender"] == "H" else "H"
    
    filtered_deck = {
        "fase1": ORIGINAL_CARDS["fase1"][target_deck],
        "fase2": ORIGINAL_CARDS["fase2"][target_deck],
        "fase3": ORIGINAL_CARDS["fase3"][target_deck]
    }
    emit('load_deck', {
        'deck': filtered_deck, 
        'target_deck_label': "Mulher" if target_deck == "M" else "Homem",
        'dice': DICE_DATA
    })

@socketio.on('add_card')
def handle_add_card(data):
    player = game_state["players"].get(request.sid)
    if not player: return
    target_deck = "M" if player["gender"] == "H" else "H"
    fase = data.get('fase')
    text = data.get('text').strip()
    if fase in ORIGINAL_CARDS and text:
        ORIGINAL_CARDS[fase][target_deck].append(text)
        SESSION_CARDS[fase][target_deck].append(text)
        handle_request_deck()

@socketio.on('delete_card')
def handle_delete_card(data):
    player = game_state["players"].get(request.sid)
    if not player: return
    target_deck = "M" if player["gender"] == "H" else "H"
    fase = data.get('fase')
    idx = data.get('index')
    if fase in ORIGINAL_CARDS:
        try:
            text_to_remove = ORIGINAL_CARDS[fase][target_deck].pop(idx)
            if text_to_remove in SESSION_CARDS[fase][target_deck]:
                SESSION_CARDS[fase][target_deck].remove(text_to_remove)
            handle_request_deck()
        except IndexError: pass

@socketio.on('add_dice_item')
def handle_add_dice(data):
    target_list = data.get('target')
    text = data.get('text').strip()
    if target_list in DICE_DATA and text:
        DICE_DATA[target_list].append(text)
        handle_request_deck()

@socketio.on('delete_dice_item')
def handle_delete_dice(data):
    target_list = data.get('target')
    idx = data.get('index')
    if target_list in DICE_DATA:
        try:
            DICE_DATA[target_list].pop(idx)
            handle_request_deck()
        except IndexError: pass

@socketio.on('disconnect')
def handle_disconnect():
    if request.sid in game_state["players"]:
        del game_state["players"][request.sid]
        game_state["current_cards"] = {}
        game_state["game_started"] = False
        for pid in game_state["players"]:
            game_state["players"][pid]["ready"] = False
        update_all_clients()

def update_all_clients():
    p_ids = list(game_state["players"].keys())
    current_info = game_state["players"].get(game_state["current_player"], {"name": "", "gender": ""})
    target_info = game_state["players"].get(game_state["target_player"], {"name": "", "gender": ""})
    
    players_status = []
    for pid in p_ids:
        p = game_state["players"][pid]
        g_label = "Homem" if p["gender"] == "H" else "Mulher"
        r_label = "Pronto ✓" if p["ready"] else "Aguardando..."
        players_status.append(f"{p['name']} ({g_label}): {r_label}")

    for uid in p_ids:
        emit('game_update', {
            'is_my_turn': (uid == game_state["current_player"]),
            'current_player_name': current_info["name"],
            'target_player_name': target_info["name"],
            'card': game_state["current_cards"],
            'game_started': game_state["game_started"],
            'players_status': players_status,
            'am_i_ready': game_state["players"][uid]["ready"]
        }, room=uid)

if __name__ == '__main__':
    # O Render dita a porta que devemos escutar na variável de ambiente PORT. 
    # Se ela não existir (como localmente), usamos a 5000 por padrão.
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host='0.0.0.0', port=port)
