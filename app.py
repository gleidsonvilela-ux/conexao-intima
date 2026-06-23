import eventlet
eventlet.monkey_patch()

import os
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
import random
import copy
import re

app = Flask(__name__)
app.config['SECRET_KEY'] = 'conexao_intima_secreta_2026_prod'

socketio = SocketIO(
    app, 
    cors_allowed_origins="*", 
    async_mode='eventlet', 
    transports=['websocket', 'polling'],
    ping_timeout=60, 
    ping_interval=25
)

ORIGINAL_CARDS = {
    "fase1": {
        "H": [
            "DE 0 A 10, quão tarado {mandante} está se sentindo agora e o que faria você chegar ao 10?",
            "Qual foi o pensamento mais safado que {mandante} teve com {alvo} hoje enquanto pensava na vida?",
            "Diga para {alvo} o que você prefere: ver ela totalmente nua ou de salto alto e calcinha fio-dental com fenda?",
            "{mandante}, tire a sua camisa de forma bem lenta, fazendo uma pose provocante só para {alvo}.",
            "{mandante}, chupe e morda o lóbulo da orelha de {alvo} enquanto sussurra a coisa mais suja que quer fazer com ela hoje.",
            "{mandante}, venha por trás de {alvo}, puxe o corpo dela contra o seu e aperte os seios dela por cima da roupa com firmeza.",
            "{mandante} deve dar 3 beijos demorados na virilha de {alvo} por cima da calcinha/lingerie.",
            "{mandante}, olhe nos olhos de {alvo} e confesse qual parte do corpo dela te dá mais tesão visualmente."
        ],
        "M": [
            "Diga para {alvo} o que {mandante} faz na cama que te dá tanto tesão a ponto de te fazer perder o controle?",
            "Qual é o seu maior fetiche visual? Diga para {alvo} o que ele veste ou faz que liga o seu modo ninfomaníaca na hora.",
            "Diga para {alvo} se existe algum lugar público ou inusitado onde você ainda tem desejo de transar com ele.",
            "{mandante}, prenda o seu cabelo, olhe para {alvo} com o olhar mais safado que tiver e lamba os seus próprios lábios devagar.",
            "{mandante}, faça um biquinho sexy e passe a mão pelos seus próprios seios olhando fixamente nos olhos de {alvo}.",
            "{mandante}, vá até o guarda-roupa e coloque o seu par de saltos mais altos e sexy, mesmo que esteja de lingerie ou sem nada. Dê uma caminhada lenta pelo quarto e pare na frente de {alvo}.",
            "{mandante}, sente-se na frente de {alvo}, use o seu salto alto para acariciar levemente as pernas e a intimidade dele por cima da calça.",
            "{mandante}, tire um dos saltos e use a planta do seu pé descalço para massagear o membro de {alvo} por cima do tecido da calça/cueca por 1 minuto.",
            "{mandante} deve sentar no colo de {alvo} e dar um beijo de língua ardente sem usar as mãos para se apoiar.",
            "{mandante}, sussurre no ouvido de {alvo} o que você faria se estivessem trancados em um motel agora."
        ],
        "A": [
            "Qual lingerie ou roupa que o outro usou que você nunca esqueceu o tesão que sentiu?",
            "Se você pudesse descrever o outro na cama usando apenas três palavras bem obscenas, quais seriam?",
            "Aproxime-se e dê uma mordida de leve no lábio inferior do outro, puxando antes de soltar com um beijo.",
            "Tire uma peça da sua própria roupa de forma provocante olhando nos olhos do outro.",
            "Chupe um dos dedos da mão do outro como se estivesse saboreando a coisa mais gostosa do mundo.",
            "Quem sorteou deve pegar o óleo corporal, espalhar nas mãos e fazer uma massagem intensamente lenta nas costas e glúteos do outro por 2 minutos.",
            "Fiquem de pé, bem colados, e dancem uma música lenta colando os quadris por 1 minuto.",
            "O jogador do turno deve tirar uma peça de roupa do par usando apenas uma das mãos."
        ]
    },
    "fase2": {
        "H": [
            "{mandante}, use seus dedos e sua boca para excitar intensamente a intimidade de {alvo} por 2 minutos, parando apenas se ela mandar.",
            "Tire a calça e a cueca agora. {mandante} vai jogar o resto desta rodada completamente nu.",
            "{mandante}, vá até a cozinha e traga uma pedra de gelo. Use sua boca para passar esse gelo nos mamilos e na barriga de {alvo} por 1 minuto.",
            "{mandante}, tire a calcinha de {alvo} usando apenas os seus dentes, sem usar as mãos.",
            "{mandante}, sente-se na frente de {alvo} e comece a se masturbar olhando nos olhos dela até ela mandar você parar.",
            "{mandante}, fique de joelhos e lamba as pernas de {alvo} subindo devagar até a borda da calcinha dela por 1 minuto.",
            "{mandante}, pegue o sugador de clitóris (a rosa), coloque na velocidade média e use na intimidade de {alvo} por 2 minutos seguidos. Ela não pode fechar as pernas.",
            "{mandante}, passe um pouco de gel lubrificante ou de aquecimento na intimidade de {alvo} e use o vibrador para massagear toda a região externa por 2 minutos.",
            "{mandante}, sente-se aos pés de {alvo}. Pegue o óleo ou gel, faça uma massagem bem caprichada e firme nos pés dela, subindo os beijos pelas pernas por 2 minutos.",
            "{mandante} deve lamber os seios de {alvo} enquanto ela dita o ritmo puxando seu cabelo por 1 minuto.",
            "{mandante}, deite {alvo} na cama e use sua língua para desenhar um caminho molhado desde os mamilos dela até o umbigo por 1 minuto."
        ],
        "M": [
            "{mandante}, sente no colo de {alvo} de frente para ele, rebole devagar e sussurre no ouvido dele o quão molhada você já está por 1 minuto.",
            "{mandante}, tire o seu sutiã (ou blusa) de forma bem lenta e sensual, deixando seus seios totalmente livres para {alvo}.",
            "{mandante}, tire a sua calcinha discretamente por baixo da roupa e jogue ela no rosto de {alvo}.",
            "{mandante}, abaixe-se e lamba e chupe o membro de {alvo} por cima do tecido da cueca dele por 45 segundos.",
            "{mandante}, coloque a mão por dentro da calça de {alvo} e segure o membro dele para sentir o quanto ele está duro por sua causa por 1 minuto.",
            "{mandante}, sente-se de costas no colo de {alvo}, guie a mão dele para dentro da sua roupa e mostre exatamente onde quer ser toda.",
            "{mandante}, coloque o seu pé direito na boca de {alvo}. Ele vai lamber e chupar os seus dedos e o arco do seu pé por 1 minuto enquanto você assiste.",
            "{mandante}, deite-se na cama usando apenas os saltos altos. Pegue o vibrador, passe gel nele e use na sua intimidade por 1 minuto enquanto {alvo} apenas assiste.",
            "{mandante}, sente-se na frente de {alvo}. Segure o membro ereto dele com uma das mãos e use as unhas da outra mão para contornar e arrastar bem de leve toda a extensão da cabeça do pênis (glande) por 45 segundos.",
            "{mandante}, abra a calça de {alvo} e dê uma lambida provocante por toda a extensão do membro dele, parando antes que ele perca o controle.",
            "{mandante} deve prender as mãos de {alvo} na cabeceira da cama e dar mordidas leves por todo o peitoral dele por 1 minuto."
        ],
        "A": [
            "Use o seu cinto ou uma gravata para amarrar frouxamente as mãos do outro para trás pelas próximas duas rodadas.",
            "Faça uma massagem intensamente sensual na parte interna das coxas do outro por 2 minutos, beijando bem perto da intimidade.",
            "Tire uma peça de roupa do outro usando apenas os seus dentes.",
            "{mandante} deve dar 5 palmadas firmes e estaladas na bunda nua de {alvo}, do jeito que faz o corpo arrepiar.",
            "Deite de costas e deixe o outro usar a língua para traçar uma linha reta desde o seu umbigo até a sua virilha por 1 minuto.",
            "Fiquem nus da cintura para baixo imediatamente para o restante desta fase.",
            "Quem sorteou deve lamber os mamilos do outro alternando com sopros quentes por 1 minuto."
        ]
    },
    "fase3": {
        "H": [
            "POSIÇÃO: {mandante}, pegue {alvo} de surpresa, vire ela de costas na posição de quatro, puxe o cabelo dela com carinho e penetre com força até a próxima carta.",
            "POSIÇÃO: {mandante} deite de costas. {alvo} vai sentar no seu membro na posição de Cowboy Invertido (de costas para você), e você vai guiar o ritmo.",
            "{mandante}, pegue {alvo} no colo, leve até a cama e dê um beijo de tirar o fôlego enquanto prensa ela contra o colchão antes de possuí-la.",
            "{mandante}, deite na cama e feche os olhos. {alvo} vai subir em você e comandar o sexo por 2 minutos; você não pode se mover.",
            "{mandante}, diga com voz firme e dominante exatamente de qual jeito você vai usar o corpo de {alvo} agora.",
            "{mandante}, prenda as duas mãos de {alvo} acima da cabeça dela com apenas uma das suas mãos e penetre-a olhando no fundo dos olhos por 1 minuto.",
            "{mandante}, pegue o plug anal, passe bastante lubrificante e, com muito cuidado, introduza-o em {alvo}. Deixe a pedra à mostra enquanto transam de quatro.",
            "{mandante}, enquanto penetra em {alvo} por trás, segure o vibrador com uma das mãos e use-o para estimulá-la pela frente ao mesmo tempo por 2 minutos.",
            "POSIÇÃO: {mandante}, coloque {alvo} na beirada da cama com as pernas bem abertas e penetre-a em pé, mantendo um ritmo forte por 2 minutos.",
            "{alvo} deite de costas e deixe {mandante} assumir o controle total. Você vai penetrá-la por cima no ritmo que quiser, enquanto ela arrasta as unhas pelas suas costas."
        ],
        "M": [
            "POSIÇÃO: {mandante}, fique de quatro na cama. {alvo} vai subir atrás de você para te pegar no estilo 'estocada profunda', enquanto você olha para trás para ver entrar.",
            "POSIÇÃO: {mandante}, deite na cama com as pernas jogadas por cima dos ombros de {alvo} (Frango Assado) para que ele consiga ir o mais fundo possível.",
            "{alvo}, deite-se de costas imediatamente e deixe {mandante} sentar com tudo no seu rosto. Ela quer sentir a sua língua na intimidade dela trabalhando forte por 1 minuto.",
            "{mandante}, toque-se na frente de {alvo} na cama enquanto ele te penetra. Ele quer ver seus dedos trabalhando junto com o ritmo dele por 2 minutos.",
            "{mandante}, sente-se na ponta da cama e abra bem as pernas, deixando sua intimidade exposta para {alvo} penetrar enquanto você assiste.",
            "{mandante}, abaixe-se e chupe o membro de {alvo} intensamente até ele sentir que vai perder o controle, parando apenas no último segundo.",
            "COWBOY COM SALTO: {mandante}, sente no colo de {alvo} e assuma o controle por cima dele. Detalhe obrigatório: continue usando apenas os saltos altos.",
            "Durante a penetração, {mandante} deve esticar uma das suas pernas e colocar o seu pé no ombro de {alvo}. Veja o tesão dele olhando para o seu salto.",
            "O DILDO DE BORRACHA: {mandante}, fique de quatro na cama. Pegue o dildo de borracha com a sua mão e comece a penetrar a si mesma devagar, mostrando o ritmo para {alvo} por 1 minuto.",
            "Enquanto {alvo} te penetra no ritmo que você escolher, {mandante} deve jogar as mãos para trás, segurar as nádegas dele e cravar as unhas na bunda dele a cada estocada.",
            "POSIÇÃO: {mandante}, sente por cima de {alvo} na posição de Cowboy, mas incline o seu corpo totalmente para frente, colando os seus seios na boca dele enquanto se move.",
            "{alvo} deite de costas e deixe {mandante} assumir o controle total por cima. Você vai sentar com tudo no membro dele e cavalgar ditando a velocidade, enquanto arrasta suas unhas pelo peito dele."
        ],
        "A": [
            "POSIÇÃO: Deitem na posição clássica, mas o homem deve erguer o quadril da mulher com almofadas e dar tapas na bunda dela a cada estocada.",
            "POSIÇÃO (A Colher): Deitem-se de lado, encaixados de costas (estilo conchinha) para uma penetração lenta e profunda com toques nos seios.",
            "Mudem de posição imediatamente para o lugar mais inusitado do quarto (ex: tapete, contra a parede ou cadeira).",
            "Continuem transando na posição atual, mas ambos estão proibidos de se beijar na boca pelos próximos 2 minutos.",
            "O homem deve segurar a mulher contra a parede e penetrá-la dali mesmo, sustentando o peso dela pelas coxas.",
            "DESEJO FINAL: Esqueçam os celulares. Escolham a posição favorita de vocês agora e terminem o que começaram até os dois gozarem."
        ]
    }
}

ORIGINAL_DICE = {
    "acoes": ["Lamber intensamente", "Chupar e morder de leve", "Dar beijos quentes e molhados em", "Soprar suavemente após lamber", "Passar a ponta da língua bem devagar por", "Passar gel / óleo com a boca em", "Dar palmadas em", "Arrastar as unhas bem levemente por", "Estimular com a ponta dos dedos"],
    "corpo": {
        "H": ["a cabeça do pênis (glande)", "o saco escrotal"],
        "M": ["o clitóris e os grandes lábios", "os mamilos"],
        "A": ["o pescoço", "o pé descalço", "os dedos do pé", "as costas", "a nuca", "o abdômen / barriga", "a virilha", "a bunda nua", "a coxa interna"]
    }
}

SESSION_CARDS = copy.deepcopy(ORIGINAL_CARDS)
SESSION_DICE = copy.deepcopy(ORIGINAL_DICE)

game_state = {
    "players": {}, 
    "current_player": None,
    "target_player": None,
