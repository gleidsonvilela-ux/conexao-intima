import eventlet
eventlet.monkey_patch()

import os
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit, join_room
import random
import copy
import re
import string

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
        "verdade": {
            "H": [
                "Se você pudesse ver {alvo} usando qualquer lingerie ou fantasia nova hoje, qual seria?",
                "Diga para {alvo} o que você prefere: ver ela totalmente nua ou de salto alto e calcinha fio-dental com fenda?",
                "Se você pudesse escolher apenas um lugar do corpo de {alvo} para beijar o resto da noite, qual seria?",
                "Qual é a primeira coisa que você repara no visual de {alvo} quando ela se arruma para uma noite especial?",
                "REVELAÇÃO DE DETALHES: {mandante}, olhe bem para o visual que {alvo} escolheu para hoje e diga quais são os 3 detalhes (na roupa, no cabelo, nos acessórios ou no perfume) que você achou mais fascinantes e atraentes nela."
            ],
            "M": [
                "Se você pudesse mandar {alvo} usar apenas uma peça de roupa específica agora, o que seria?",
                "Qual carinho ou toque sutil que eu te faço no dia a dia que mais te deixa com segundas intenções?",
                "Se eu te desse o controle para escolher a lingerie da nossa próxima noite, qual modelo ou cor você pediria?",
                "PERGUNTA DE CONEXÃO: {mandante} deve perguntar para {alvo}: 'Se pudéssemos largar tudo e fazer uma viagem surpresa de 3 dias para qualquer lugar do mundo na próxima semana, para onde você me levaria e por quê?'."
            ],
            "A": [
                "Qual música ou ritmo combina perfeitamente com o clima que vocês querem criar na Fase 3 hoje?",
                "Qual foi o momento de hoje que você mais pensou em mim?",
                "Um lugar onde você sempre quis me beijar e ainda não beijou?",
                "O que em mim te atrai até hoje?",
                "Qual foi nosso beijo mais marcante?",
                "Se a gente pudesse fugir agora, pra onde você me levaria?"
            ]
        },
        "desafio": {
            "H": [
                "{mandante}, tire a sua camisa de forma bem lenta, fazendo uma pose provocante só para {alvo}.",
                "{mandante}, puxe {alvo} delicadamente pelo quadril, olhe bem fundo nos olhos dela e sussurre qual lingerie você quer ver ela usando mais tarde.",
                "{mandante} deve dar uma sequência de beijos lentos e molhados descendo pelo pescoço de {alvo} até a linha da clavícula, parando bem na borda do decote.",
                "{mandante}, observe bem a lingerie e o salto que {alvo} está usando agora e descreva em 3 frases bem safadas o que você quer fazer com ela quando a fase 3 chegar.",
                "{mandante}, olhe bem no fundo dos olhos de {alvo} por 45 segundos sem desviar o olhar. Logo em seguida, beije as mãos dela e diga em voz alta as 3 coisas que você mais acha irresistíveis no corpo e no rosto dela.",
                "OLHAR DE CUMPLICIDADE: {mandante}, sente-se de frente para {alvo} e segure as mãos dela. Vocês devem fique 1 minuto olhando fixamente nos olhos um do outro sem falar absolutamente nenhuma palavra e sem rir. Quem quebrar o silêncio primeiro paga prenda decidida pelo par.",
                "VALE-MASSAGEM NO PÉ: {mandante} deve tirar 2 minutos agora para fazer uma massagem relaxante e caprichada nos pés de {alvo} usando um hidratante. Capriche nos movimentos para ela relaxar e entrar no clima.",
                "MOMENTO DJ da NOITE: {mandante} ganhou o direito de escolher a próxima música que vai tocar no quarto. Escolha aquela que você sente que combina perfeitamente com a energia e o romance de vocês dois agora.",
                "O GUARDIÃO DOS PLANOS: {mandante} deve fechar os olhos e listar 3 coisas ou passeios que {alvo} comentou recentemente que gostaria de fazer ou comprar. Se você acertar pelo menos duas, ganha um beijo caprichado; se errar, está devendo um café na cama nesta semana.",
                "MASSAGEM INTEGRAL: {mandante} deve fazer uma massagem relaxante no couro cabeludo de {alvo} por 2 minutos enquanto ela deita a cabeça no seu colo. Faça movimentos lentos para aliviar toda a correria da semana.",
                "ADMIRAÇÃO SINCERA: {mandante}, olhe bem nos olhos de {alvo} e diga qual a maior qualidade ou força que você enxerga nela como parceira e companheira de vida, destacando o quanto isso te faz bem.",
                "LEITURA DE MÃOS: {mandante} deve pegar as mãos de {alvo}, massagear os dedos e a palma com carinho por 1 minuto e inventar uma 'previsão do futuro' totalmente engraçada ou romântica sobre os próximos dias de vocês.",
                "Me pegue no colo e me beije por 10 segundos",
                "Me olhe nos olhos e me diga uma coisa que você ama em mim, bem perto",
                "Me dê um beijo demorado no pescoço e na orelha"
            ],
            "M": [
                "{mandante}, prenda o seu cabelo, olhe para {alvo} com o olhar mais safado que tiver e lamba os seus próprios lábios devagar.",
                "{mandante}, vá até o guarda-roupa e coloque o seu par de saltos mais altos e sexy, mesmo que esteja de lingerie ou sem nada. Dê uma caminhada lenta pelo quarto e pare na frente de {alvo}.",
                "{mandante}, tire um dos saltos e use a planta do seu pé descalço para massagear o membro de {alvo} por cima do tecido da calça/cueca por 1 minuto.",
                "{mandante}, ande lentamente de salto alto pelo quarto, pare na frente de {alvo}, puxe levemente a borda da sua lingerie e morda os lábios olhando fixamente para ele por 30 segundos.",
                "{mandante}, sussurre no ouvido de {alvo} o que você faria se estivessem trancados em um motel agora.",
                "{mandante}, sente-se de frente para {alvo}, morda levemente o seu próprio lábio inferior e use o seu olhar mais dominante para mandar ele tirar a camisa.",
                "{mandante} deve passar as unhas suavemente pelos braços e peito de {alvo}, subindo os beijos até a nuca dele.",
                "{mandante}, sente-se de lado no colo de {alvo} e use os seus lábios para contornar a orelha dele sem morder, apenas soprando de leve.",
                "SEGREDO NO OUVIDO: {mandante} deve se aproximar de {alvo} e sussurrar no ouvido dele um elogio sincero e marcante sobre algo que ele fez recentemente e que te deu muito orgulho ou admiração. Termine com um abraço apertado.",
                "MASSAGEM EXPRESS: {mandante}, peça para {alvo} relaxar os ombros. Faça uma massagem relaxante nos ombros, costas e glúteos dele por 2 minutos.",
                "LINHA DO TEMPO: {mandante} deve olhar para {alvo} e contar qual foi a primeira impressão real que teve dele no primeiríssimo encontro de vocês, destacando o que fez você querer continuar conversando com ele.",
                "ADIVINHAÇÃO TÁTIL: {mandante} deve pedir para {alvo} fechar os olhos. Use a ponta dos seus dedos para desenhar uma palavra simples ou um formato de coração nas costas ou na palma da mão dele. Ele tem duas chances para adivinhar o que você escreveu.",
                "SINTONIA MUSICAL: {mandante} deve cantarolar baixinho no ouvido de {alvo} os primeiros segundos de uma música que lembre o relacionamento de vocês ou um momento marcante que viveram juntos. Ele deve adivinhar que música é.",
                "ALÍVIO DE TENSÃO: {mandante}, peça para {alvo} esticar as mãos e faça uma massagem relaxante apertando as palmas e os punhos dele por 1 minuto e meio, ajudando a descarregar o cansaço do trabalho.",
                "Rebole pra mim por 20 segundos, devagar, olhando nos meus olhos",
                "Faça uma dancinha sensual só pra mim, sem tirar a roupa ainda",
                "Sussurre no meu ouvido o que você está com vontade de fazer hoje"
            ],
            "A": [
                "Aproxime-se e dê uma mordida de leve no lábio inferior do outro, puxando antes de soltar com um beijo.",
                "Tire uma peça da sua própria roupa de forma provocante olhando nos olhos do outro.",
                "Fiquem de pé, bem colados, e dancem uma música lenta colando os quadris por 1 minuto.",
                "O jogador do turno deve tirar uma peça de roupa do par usando apenas uma das mãos.",
                "Beijo de 30 segundos sem usar as mãos",
                "Olhar nos meus olhos por 1 minuto sem rir, bem pertinho",
                "Sussurrar no meu ouvido uma coisa que você quer fazer mais tarde",
                "Dançar colado comigo por uma música, sem falar nada",
                "Me dar um beijo no pescoço bem devagar, contando até 15"
            ]
        }
    },
    "fase2": {
        "verdade": {
            "H": [
                "Se você pudesse me ver fazendo um strip-tease completo agora, qual música deveria tocar?",
                "Qual toque meu na fase preliminar te faz arrepiar de um jeito que você perde a concentração?",
                "Qual das cartas focadas em me dar prazer você está mais ansioso para cumprir hoje?",
                "Confesse: qual a maior loucura erótica que você já teve vontade de fazer com {alvo} usando um de nossos brinquedos?",
                "O que dá mais tesão na hora das preliminares: ouvir meus gemidos baixos ou ver a minha expressão facial?",
                "Se eu deixasse você passar óleo ou gel em absolutamente qualquer parte do meu corpo agora, onde você começaria?",
                "Olhando para mim de calcinha/lingerie e salto alto, qual a primeira coisa proibida que passa na sua mente?",
                "DE 0 A 10, quão tarado {mandante} está se sentindo agora e o que faria você chegar ao 10?",
                "Qual foi o pensamento mais safado que {mandante} teve com {alvo} hoje enquanto pensava na vida?",
                "Olhe nos olhos de {alvo} e confesse qual parte do corpo dela te dá mais tesão visualmente.",
                "Qual foi a última fantasia que passou pela sua cabeça enquanto me via trocando de roupa?",
                "Qual o elogio mais safado que você queria me fazer hoje, mas estava guardando para a hora do jogo?",
                "Se voltássemos no tempo, qual foi o momento exato em que você sentiu o maior tesão inicial por {alvo}?"
            ],
            "M": [
                "Qual foi a última vez que você se masturbou pensando em mim e qual foi a cena exata que imaginou?",
                "Olhando para mim agora, qual o nível de desejo que você está sentindo de me ver totalmente nu?",
                "Se eu te prometesse realizar qualquer desejo seu na cama hoje após o vinho, qual você escolheria?",
                "Qual é a sensação de usar os seus saltos e lingerie sabendo o efeito e o controle que isso exerce sobre mim?",
                "Existe alguma parte do seu corpo que você sente que eu estimulo pouco e que te faria arrepiar se eu focasse mais hoje?",
                "Quando eu uso a boca ou os dedos nas suas preliminares, qual a velocidade ou ritmo que te faz chegar mais perto do limite?",
                "Qual o maior tesão de me ver de joelhos ou focado inteiramente em adorar o seu corpo?",
                "Diga para {alvo} o que {mandante} faz na cama que te dá tanto tesão a ponto de te fazer perder o controle?",
                "Qual é o seu maior fetiche visual? Diga para {alvo} o que ele veste ou faz que liga o seu modo ninfomaníaca na hora.",
                "Diga para {alvo} se existe algum lugar público ou inusitado onde você ainda tem desejo de transar com ele.",
                "Se você pudesse fazer um pedido proibido para {alvo} agora, sem julgamentos, qual seria?",
                "Qual brinquedo erótico nosso você tem mais desejo de usar de uma forma totalmente nova?",
                "Qual das roupas ou estilos de {alvo} deixa você com mais pensamentos pecaminosos quando o olha?"
            ],
            "A": [
                "Qual é a parte oculta do corpo do outro que você sente um tesão secreto em olhar ou tocar?",
                "Se vocês tivessem que escolher um brinquedo erótico do estoque para usar obrigatoriamente até o fim da noite, qual seria?",
                "Qual de vocês fica mais ousado e sem limites quando o clima das preliminares começa a esquentar de verdade?",
                "Vocês preferem o toque suave com as pontas dos dedos ou uma pegada muito mais firme e dominante nessa fase?",
                "Qual lingerie ou roupa que o outro usou que você nunca esqueceu o tesão que sentiu?",
                "Se você pudesse descrever o outro na cama usando apenas três palavras bem obscenas, quais seriam?",
                "Qual foi o sonho erótico mais marcante ou bizarro que você já teve envolvendo o outro?",
                "Diga uma coisa que o outro faz com os lábios ou com a língua que te desmonta por inteiro.",
                "O que você mais gosta que eu faça com a boca?",
                "Uma fantasia que você nunca me contou?",
                "Qual parte do corpo você mais gosta de tocar em mim?",
                "O que te deixa louco(a) só de eu falar?",
                "Um lugar inusitado onde você toparia transar comigo?"
            ]
        },
        "desafio": {
            "H": [
                "{mandante}, use seus dedos e sua boca para excitar intensamente a intimidade de {alvo} por 2 minutos, parando apenas se ela mandar.",
                "Tire a calça e a cueca agora. {mandante} vai jogar o resto desta rodada completamente nu.",
                "{mandante}, vá até a cozinha e traga uma pedra de gelo. Use sua boca para passar esse gelo nos mamilos e na barriga de {alvo} por 1 minuto.",
                "{mandante}, tire a calcinha de {alvo} usando apenas os seus dentes, sem usar as mãos.",
                "{mandante}, sente-se na frente de {alvo} e comece a se masturbar olhando nos olhos dela até ela mandar você parar.",
                "{mandante}, fique de joelhos e lamba as pernas de {alvo} subindo devagar até a borda da calcinha dela por 1 minuto.",
                "{mandante}, pegue o sugador de clitóris (a rosa), velocidade média e use na intimidade de {alvo} por 2 minutos seguidos.",
                "{mandante}, passe um pouco de gel lubrificante ou de aquecimento na intimidade de {alvo} e use o vibrador para massagear toda a região externa por 2 minutos.",
                "{mandante}, sente-se aos pés de {alvo}. Pegue o óleo ou gel, faça uma massagem bem caprichada e firme nos pés dela, subindo os beijos pelas pernas por 2 minutos.",
                "{mandante} deve lamber os seios de {alvo} enquanto ela dita o ritmo puxando seu cabelo por 1 minuto.",
                "{mandante}, deite {alvo} na cama e use sua língua para desenhar um caminho molhado desde os mamilos dela até o umbigo por 1 minuto.",
                "{mandante}, use a ponta da sua língua para contornar os mamilos de {alvo} por cima do tecido do sutiã ou blusa por 45 segundos, até deixar marcado.",
                "{mandante} deve deitar {alvo} de costas, levantar as pernas dela e dar uma sequência de beijos provocantes na virilha, na borda da calcinha.",
                "{mandante}, puxe {alvo} para o seu colo de frente para você. Coloque as mãos por dentro da calcinha dela e faça uma massagem firme na bunda nua.",
                "{mandante}, ajoelhe-se na frente de {alvo} enquanto ela continua de salto alto. Use suas mãos e sua boca para beijar e contornar os saltos e as pernas dela subindo até a lingerie.",
                "{mandante} deve deitar-se de costas. {alvo} vai usar **a sola dos pés** por dentro da sua cueca para massagear e provocar o seu membro por 1 minuto enquanto você apenas assiste.",
                "PRELIMINAR SAGRADA: {mandante} deve deitar {alvo} confortavelmente de costas. Use sua língua de forma extremamente lenta e dedicada para chupar os mamilos dela enquanto usa uma das mãos para acariciar a virilha dela por fora da calcinha por 2 minutos.",
                "A HORA DA ROSA: {mandante}, pegue o sugador de clitóris (a rosa), deite {alvo} na cama e use o brinquedo na intimidade dela. Comece na velocidade mais baixa e vá subindo conforme ela for suspirando. Mantenha por 2 minutos seguidos.",
                "RITMO DELA: {mandante} deve abrir as pernas de {alvo}, espalhar gel lubrificante nos dedos e começar a estimulá-la com os dedos (por dentro e por fora). Regra: você deve seguir exatamente o ritmo que ela comandar.",
                "{mandante}, deite-se de costas na cama e feche os olhos. Ordene que {alvo} use apenas a ponta das unhas dela para arrastar e desenhar caminhos pelo seu peitoral, abdômen e coxas por 1 minuto. Você está proibido de se mexer, apenas sinta o arrepio.",
                "{mandante}, fique de joelhos na beira da cama enquanto {alvo} continua deitada de costas. Puxe as pernas dela para os seus ombros, segure firme nas coxas dela e use sua boca para traçar uma linha de beijos molhados e mordidinhas da panturrilha até a virilha.",
                "{mandante}, deite-se confortavelmente. {alvo} vai usar a planta e os dedos dos pés descalços para fazer carícias lentas pelo seu peito e pescoço. O seu desafio é segurar o pé dela com as mãos e dar beijos provocantes no arco e nos dedos do pé dela.",
                "{mandante}, deite {alvo} de costas na cama e segure os pulsos dela acima da cabeça com uma das mãos. Use a outra mão para acariciar o corpo dela seguindo rigorosamente os comandos que ela te der: mude o lugar, a velocidade ou a força do toque apenas quando ela mandar.",
                "{mandante}, mude de posição com {alvo} e deitem-se de lado na cama, colados na posição de conchinha (você atrás dela). Encaixe o seu corpo perfeitamente nas costas dela, abrace-a firme e comece uma masturbação lenta na intimidade dela acompanhando o ritmo da respiração.",
                "{mandante}, sente-se e traga {alvo} para o meio das suas pernas, ambos nus e com as costas dela coladas no seu peito. Comece a acariciar e masturbar a intimidade dela por trás, mas o ritmo é todo dela: pare, diminua ou acelere o toque seguindo os comandos dos gemidos e a intensidade dos beijos de língua profundos que ela vai te dar ao virar o rosto para trás.",
                "{mandante}, chupe e morda o lóbulo da orelha de {alvo} enquanto sussurra a coisa mais suja que quer fazer com ela hoje.",
                "{mandante}, venha por trás de {alvo}, puxe o corpo dela contra o seu e aperte os seios dela por cima da roupa com firmeza.",
                "{mandante} deve dar 3 beijos demorados na virilha de {alvo} por cima da calcinha/lingerie.",
                "{mandante}, use a ponta dos seus dedos para fazer um carinho leve na parte interna das coxas de {alvo} por cima da roupa por 1 minuto.",
                "ADORADOR DE LINGERIE: {mandante} deve fazer {alvo} dar uma volta lenta na sua frente mostrando o visual. Em seguida, dê um beijo cinematográfico nela, aperte a bunda dela com vontade por cima da lingerie e diga o quanto ela está gostosa.",
                "MASSAGEM DE AQUECIMENTO: {alvo} deite de bruços. {mandante} deve usar um hidratante ou óleo para fazer uma massagem relaxante nos ombros, costas e glúteos dela por 2 minutos.",
                "Me prenda contra a parede ou na cama e me beije com vontade por 1 minuto",
                "Tire minha blusa ou vestido devagar, beijando cada parte que revelar",
                "Faça uma massagem nos meus pés e pernas, subindo devagar",
                "Me carregue até a cama ou sofá e me deite com cuidado",
                "{mandante}, faça um strip-tease completo para {alvo}, tirando peça por peça bem devagar, olhando nos olhos dela o tempo todo.",
                "{mandante} deve dar início a um **Conto Erótico**: comece a inventar uma história curta e safada envolvendo vocês dois em um lugar público. Fale por 1 minuto e pare para ela continuar na vez dela."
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
                "{mandante} deve prender as mãos de {alvo} na cabeceira da cama e dar mordidas leves por todo o peitoral dele por 1 minuto.",
                "{mandante}, use as unhas com cuidado para arrastar e fazer cócegas eróticas na virilha de {alvo} por cima da cueca, subindo até o abdômen.",
                "{mandante} deve abrir a calça de {alvo} e usar um creme ou hidratante corporal para fazer uma massagem intensamente lenta na base do membro dele.",
                "{mandante}, fique de pé na frente de {alvo}, tire uma peça da sua própria roupa de forma provocante e jogue em cima dele.",
                "{mandante}, deite {alvo} no chão ou na cama. Fique por cima dele usando apenas os seus saltos altos e sua lingerie, e use **a sola do seu pé** para acariciar o membro dele por cima da cueca com movimentos lentos.",
                "CONTINUAÇÃO DO CONTO: {mandante} deve sussurrar no ouvido de {alvo} a continuação da história erótica que começaram, descrevendo exatamente como você quer ser despida por ele agora.",
                "{mandante} deve assumir o controle total das mãos de {alvo}. Segure os pulsos dele e guie as mãos dele pelo seu próprio corpo (seios, cintura e intimidade), forçando-o a fazer exatamente os movimentos e a velocidade que você quer sentir na hora.",
                "{mandante}, fique de pé na frente de {alvo} enquanto ele está sentado ou deitado. Use a ponta das suas unhas para arrastar com firmeza pelas costas e ombros dele, descendo até o quadril de forma lenta e provocante para deixar marcas leves na pele.",
                "{mandante}, sente-se de frente para {alvo} na cama. Estique suas pernas e use a sola dos seus pés descalços para acariciar e pressionar levemente o peitoral e o abdômen dele, subindo os pés até o pescoço dele enquanto mantém um contato visual fixo.",
                "{mandante} deve guiar o ritmo da noite agora: deite {alvo} de costas e fique por cima dele (posição de quatro sobre o corpo dele). Comece um beijo de língua profundo e movimente o seu quadril contra o dele acompanhando o ritmo dos seus próprios gemidos.",
                "{mandante}, deite-se de bruços na cama. Deixe {alvo} espalhar um pouco de óleo ou gel e fazer uma massagem firme na sua bunda e coxas por trás, mas você comanda tudo: dite o ritmo do toque dele virando o rosto para trás para pedir beijos molhados.",
                "{mandante}, posicione-se atrás de {alvo} com ambos totalmente nus, colando o seu peito direto nas costas dele. Passe as suas mãos para a intimidade dele para o masturbar por trás, mas assuma o controle total do ritmo: dite a velocidade através dos seus gemidos e faça ele virar o rosto para trás para comandar os momentos de beijos intensos e mordidos.",
                "{mandante}, faça um biquinho sexy e passe a mão pelos seus próprios seios olhando fixamente nos olhos de {alvo}.",
                "{mandante}, coloque a mão por dentro da calça de {alvo} e segure o membro dele para sentir o quanto ele está duro por sua causa por 1 minuto.",
                "{mandante} deve sentar no colo de {alvo} e dar um beijo de língua ardente sem usar as mãos para se apoiar.",
                "Tire uma peça de roupa bem devagar, fazendo charme pra mim",
                "Sente no meu colo de frente e me beije por 1 minuto",
                "Faça uma massagem sensual em mim com óleo, por 2 minutos",
                "Dance só de lingerie por 30 segundos, só pra mim",
                "{mandante}, faça um strip-tease completo para {alvo} ao som de uma música que você escolher, tirando peça por peça bem devagar, olhando nos olhos dele o tempo todo.",
                "{mandante} deve dar início a um **Conto Erótico**: descreva em voz alta uma fantasia secreta que você tem com {alvo} usando a sua lingerie favorita, detalhando o que você quer que ele faça."
            ],
            "A": [
                "Use o seu cinto ou uma gravata para amarrar frouxamente as mãos do outro para trás pelas próximas duas rodadas.",
                "Faça uma massagem intensamente sensual na parte interna das coxas do outro por 2 minutos, beijando bem perto da intimidade.",
                "Tire uma peça de roupa do outro usando apenas os seus dentes.",
                "{mandante} deve dar 5 palmadas firmes e estaladas na bunda nua de {alvo}, do jeito que faz o corpo arrepiar.",
                "Deite de costas e deixe o outro usar a língua para traçar uma linha reta desde o seu umbigo até a sua virilha por 1 minuto.",
                "Fiquem nus da cintura para baixo imediatamente para o restante desta fase.",
                "Quem sorteou deve lamber os mamilos do outro alternando com os sopros quentes por 1 minuto.",
                "Chupe um dos dedos da mão do outro como se estivesse saboreando a coisa mais gostosa do mundo.",
                "Vendar meus olhos e me beijar onde você quiser por 1 minuto",
                "Massagem nas costas por 2 minutos, só com as pontas dos dedos",
                "Tirar uma peça de roupa minha usando só a boca",
                "Me deixar te beijar onde eu quiser, sem reclamar",
                "Passar um cubo de gelo no meu pescoço e no peito, bem devagar",
                "Façam um strip-tease um para o outro, revezando: cada um tira uma peça por vez, bem devagar, até ficarem como quiserem."
            ]
        }
    },
    "fase3": {
        "verdade": {
            "H": [
                "De todas as posições que já fizemos, qual é a que você sente que consegue ir mais fundo e te dá mais prazer?",
                "Se eu mandasse você gozar agora, você conseguiria apenas com o equilíbrio mental ou precisaria dos brinquedos?",
                "O que passa na sua cabeça quando você está cavalgando em mim e me vê olhando fixo para você?",
                "Qual a maior fantasia de dominação ou submissão que você quer realizar comigo exatamente nesta posição?",
                "Se você tivesse que escolher entre eu gozar na sua boca, nos seus seios ou na sua bunda hoje, o que você escolhe?",
                "O quão excitante é para você sentir o meu corpo totalmente sem fôlego e entregue ao seu ritmo?",
                "Você prefere quando eu penetro de forma lenta e profunda até o fim ou estocadas rápidas e firmes?"
            ],
            "M": [
                "Qual palavra ou sussurro dominante meu na hora do sexo desarmaria você totalmente hoje?",
                "Se você pudesse congelar o tempo em uma posição exata para durar uma hora, qual seria?",
                "Quão intenso está o desejo de gozar hoje comparado com outras noites?",
                "Qual a sensação na sua intimidade quando mudo o ângulo da penetração e foco inteiramente no seu clitóris?",
                "Continuar de salto alto durante a penetração real aumenta o seu nível de excitação corporal?",
                "Você prefere chegar ao orgasmo antes com os brinquedos/preliminares ou quer tentar gozar junto comigo na penetração?",
                "Se eu segurar seus pulsos ou puxar levemente o seu cabelo agora, isso acelera o seu clímax?"
            ],
            "A": [
                "Qual é a sensação física ou fetiche do sexo que te faz perder completamente a cabeça?",
                "Diga, sem rodeios: qual posição do kama sutra deixa os dois mais conectados visualmente e fisicamente?",
                "Qual foi a noite mais inesquecível e exaustiva de sexo que vocês já tiveram e o que a tornou tão perfeita?",
                "Se a noite terminasse agora com um desejo totalmente livre e sem regras, o que vocês fariam na cama?",
                "Qual a sua posição favorita comigo, e por quê?",
                "O que você quer que eu faça em você agora?",
                "O que você mais gosta de ouvir eu falar na hora?",
                "Uma coisa que você quer tentar comigo e ainda não tentou?",
                "Como você quer que a gente termine hoje?"
            ]
        },
        "desafio": {
            "H": [
                "POSIÇÃO: {mandante}, pegue {alvo} de surpresa, vire ela de costas na posição de quatro, puxe o cabelo dela com carinho e penetre com força até a próxima carta.",
                "POSIÇÃO: {mandante} deite de costas. {alvo} vai jogar no seu membro na posição de Cowboy Invertido (de costas para você), e você vai guiar o ritmo.",
                "{mandante}, pegue {alvo} no colo, leve até a cama e dê um beijo de tirar o fôlego enquanto prensa ela contra o colchão antes de possuí-la.",
                "{mandante}, deite na cama e feche os olhos. {alvo} vai subir em você e comandar o sexo por 2 minutos; você não pode se mover.",
                "{mandante}, diga com voz firme e dominante exatamente de qual jeito você vai usar o corpo de {alvo} agora.",
                "{mandante}, prenda as duas mãos de {alvo} acima da cabeça dela com apenas uma das suas mãos e penetre-a olhando no fundo dos olhos por 1 minuto.",
                "CONVENÇÃO: {mandante}, pegue o plug anal, passe bastante lubrificante e, com muito cuidado, introduza-o em {alvo}. Deixe a pedra à mostra enquanto transam de quatro.",
                "{mandante}, enquanto penetra em {alvo} por trás, segure o vibrador com uma das mãos e use-o para estimulá-la pela frente ao mesmo tempo por 2 minutos.",
                "POSIÇÃO: {mandante}, coloque {alvo} na beirada da cama com as pernas bem abertas e penetre-a em pé, mantendo um ritmo forte por 2 minutos.",
                "{alvo} deite de costas e deixe {mandante} assumir o controle total. Você vai penetrá-la por cima no ritmo que quiser, enquanto ela arrasta as unhas pelas suas costas.",
                "POSIÇÃO (O Trigo): {mandante}, deite {alvo} na cama com uma das pernas dobrada para cima. Penetre-a de lado de forma lenta e profunda, mudando o ritmo como ela pedir.",
                "{mandante} deve erguer o quadril de {alvo} usando almofadas e assumir o controle total na posição de missionário, mantendo contato visual fixo a cada estocada.",
                "POSIÇÃO COM SALTO: {mandante}, coloque {alvo} deitada de costas na beira da cama, erga as pernas dela até os ombros dela. Detalhe: ela deve continuar de salto alto enquanto você a penetra com força.",
                "DESFECHO DO CONTO: Enquanto penetra {alvo}, {mandante} deve narrar no ouvido dela o final do conto erótico de vocês, dizendo exatamente o quão gostoso está sendo possuíla.",
                "ESTÍMULO DUPLO (Foco Nela): Na posição de missionário ou de lado, enquanto penetra {alvo}, {mandante} deve usar os dedos ou o sugador/vibrador diretamente no clitóris dela durante todo o ato pelas próximas duas rodadas para garantir que ela atinja o ápice.",
                "MÁXIMO PRAZER DELA: {mandante}, coloque {alvo} deitada de costas na beira da cama e apoie as pernas dela nos seus ombros. Penetre-a de forma profunda e contínua, mantendo contato visual fixo e dizendo o quanto ama ver a carinha de prazer que ela faz.",
                "Me penetre devagar, olhando nos meus olhos, sem pressa",
                "Me posicione como você quiser e me faça gozar",
                "Faça amor comigo por trás, segurando minha cintura",
                "Me faça gozar só com a boca, sem pressa"
            ],
            "M": [
                "POSIÇÃO: {mandante}, fique de quatro na cama. {alvo} vai subir atrás de você para te pegar no estilo 'estocada profunda', enquanto você olha para trás para ver entrar.",
                "POSIÇÃO: {mandante}, deite na cama com as pernas jogadas por cima dos ombros de {alvo} (Frango Assado) para que ele consiga ir o mais fundo possível.",
                "{alvo}, deite-se de costas imediatamente e deixe {mandante} sentar com tudo no seu rosto. Ela quer sentir a sua língua na intimidade dela trabalhando forte por 1 minuto.",
                "{mandante}, toque-se na frente de {alvo} na cama enquanto ele te penetra. Ele quer ver seus dedos trabalhando junto com o ritmo dele por 2 minutos.",
                "{mandante}, sente-se na ponta da cama e abra bem as pernas, deixando sua intimidade exposta para {alvo} penetrar enquanto você assiste.",
                "{mandante}, abaixe-se e chupe o membro de {alvo} intensamente até ele sentir que vai receber o controle, parando apenas no último segundo.",
                "COWBOY COM SALTO: {mandante}, sente no colo de {alvo} e assuma o controle por cima dele. Detalhe obrigatório: continue usando apenas os saltos altos.",
                "Durante a penetração, {mandante} deve esticar uma das suas pernas e colocar o seu pé no ombro de {alvo}. Veja o tesão dele olhando para o seu salto.",
                "O DILDO DE BORRACHA: {mandante}, fique de quatro na cama. Pegue o dildo de borracha com a sua mão e comece a penetrar a si mesma devagar, mostrando o ritmo para {alvo} por 1 minuto.",
                "Enquanto {alvo} te penetra no ritmo que você escolher, {mandante} deve jogar as mãos para trás, segurar as nádegas dele e cravar as unhas na bunda dele a cada estocada.",
                "POSIÇÃO: {mandante}, sente por cima de {alvo} na posição de Cowboy, mas incline o seu corpo totalmente para frente, colando os seus seios na boca dele enquanto se move.",
                "{alvo} deite de costas e deixe {mandante} assumir o controle total por cima. Você vai sentar com tudo no membro dele e cavalgar ditando a velocidade, enquanto arrasta suas unhas pelo peito dele.",
                "POSIÇÃO (Cowboy Invertido): {mandante}, sente por cima de {alvo} de costas para o rosto dele. Segure o quadril dele para ditar a profundidade e rebole devagar.",
                "{mandante} deve prender os braços de {alvo} contra o colchão e ditar um ritmo acelerado e profundo por 1 minuto, sentando até o fim.",
                "**MASTURBAÇÃO COM OS PÉS**: {alvo} deite de costas. {mandante} deve passar bastante gel ou óleo lubrificante nas **solas dos seus pés** e usá-los para envolver e masturbar o membro ereto dele por 2 minutos. Detalhe: você dita o ritmo usando apenas os pés.",
                "COWBOY DOMINANTE: {mandante}, sente por cima de {alvo} usando sua lingerie mais sexy e seus saltos. Prenda as mãos dele no colchão e cavalgue com força, assumindo o controle total do prazer dele.",
                "Rebole em mim por 1 minuto, no seu ritmo",
                "Sente em mim e comande o ritmo por 2 minutos",
                "Me provoque só com a boca por 2 minutos, sem deixar terminar",
                "Escolha uma posição onde você fica por cima e me guie nela"
            ],
            "A": [
                "POSIÇÃO: Deitem na posição clássica, mas o homem deve erguer o quadril da mulher com almofadas e dar tapas na bunda dela a cada estocada.",
                "POSIÇÃO (A Colher): Deitem-se de lado, encaixados de costas (estilo conchinha) para uma penetração lenta e profunda com toques nos seios.",
                "Mudem de posição imediatamente para o lugar mais inusitado do quarto (ex: tapete, contra a parede ou cadeira).",
                "Continuem transando na posição atual, mas ambos estão proibidos de se beijar na boca pelos próximos 2 minutos.",
                "O homem deve segurar a mulher contra a parede e penetrá-la dali mesmo, sustentando o peso dela pelas coxas.",
                "DESEJO FINAL: Esqueçam os celulares. Escolham a posição favorita de vocês agora e terminem o que começaram até os dois gozarem.",
                "Escolha a próxima posição e me guie nela",
                "Me provoque só com a boca por 2 minutos, sem ir até o final",
                "Fazer amor olhando nos meus olhos o tempo todo",
                "Trocar de posição quando eu disser, sem parar",
                "Terminar do jeito que você mais gosta, e me contar depois o que sentiu"
            ]
        }
    }
}

ORIGINAL_VALES = {
    "H": [
        "PEGADA DE IMPACTO: {mandante} deve enviar uma mensagem de voz (áudio) no meio da semana com o tom de voz bem grave e sussurrado, descrevendo exatamente como vai puxar o cabelo, segurar os braços e dominar o corpo de {alvo} no próximo final de semana. 🎙️🔥",
        "SURPRESA NO BANHO: Em um dia da semana à noite, {mandante} deve enviar uma foto saindo do banho, com a toalha amarrada na cintura e o corpo ainda molhado, atiçando {alvo} e dizendo qual a primeira coisa ousada que vai fazer quando a encontrar. 🚿😏",
        "ÁUDIO PROIBIDO: {mandante} deve mandar um áudio de madrugada no meio da semana contando qual fetiche ou posição do jogo de hoje ficou gravado na mente dele e que ele não está conseguindo parar de pensar. 🌌👅"
    ],
    "M": [
        "VALE-REBOLE: {mandante} está devendo um vídeo curto (de até 15 segundos) rebolando de costas com uma roupa provocante para {alvo}. O vídeo deve ser enviado do nada no meio da semana e apagado logo em seguida para manter o clima de arquivo secreto. 🍑🎬",
        "SPOILER NA ROTINA: {mandante} ganhou a missão de tirar uma foto bem provocante e surpresa do seu próprio corpo (focando no decote, na lingerie ou no salto) e enviar para {alvo} no meio de um dia comum da semana para incendiar a rotina dele. 🤫🔥",
        "CONVITE EM DETALHES: {mandante} deve mandar uma foto de uma lingerie nova ou de um salto no meio da semana com a seguinte mensagem para {alvo}: 'Quero usar isso com você na nossa próxima noite, se comporte para merecer'. 👠🔞",
        "O DESEJO DA SEMANA: {mandante} ganhou o direito de estipular um 'Vale-Desejo' para a semana. Pode ser uma janta especial, um filme que você quer muito assistir junta, ou um passeio. {alvo} deve concordar e planejar isso com você."
    ],
    "A": [
        "DIRETOR DE CINEMA: {mandante} ganhou o direito de escolher um momento das próximas fases de hoje para pegar o celular e filmar {alvo} cumprindo um desafio por 15 segundos. O vídeo ficará guardado como um troféu para ser assistido na semana. 🎥👅",
        "CONEXÃO PROIBIDA: Durante a próxima semana, quando estiverem longe um do outro, {mandante} deve iniciar uma ligação de vídeo intensamente ousada com {alvo}. Regra: o início da chamada deve ser na sala e terminar no quarto de forma explícita. 📹🌶️",
        "FLAGRANTE PROVOCANTE: Durante o jogo de hoje, quando {alvo} estiver distraído, {mandante} deve tirar uma foto surpresa do par (focando no visual ou nos lábios) e guardar para enviar na semana com a legenda: 'Lembrando de como você estava gostosa(o)'. 📸🍷",
        "SESSÃO DE FOTOS PRIVADA: O casal deve parar o jogo por 2 minutos agora. {mandante} vai virar o fotógrafo e tirar 3 fotos extremamente sensuais e bem anguladas de {alvo} na cama. Estas fotos pertencem a vocês e servem para atiçar a semana. 🖼️🔥",
        "CRONÔMETRO REVERSO: {mandante} deve estipular agora um dia e horário da semana que vem para que os dois parem tudo o que estiverem fazendo por 5 minutos para mandar mensagens safadas e explícitas um para o outro. ⏰✉️",
        "VALE-MASSAGEM: guarde para usar quando quiser, vale uma massagem sensual de 5 minutos",
        "VALE-ESCOLHA: guarde para escolher a próxima posição quando quiser",
        "VALE-BEIJO: guarde para um beijo demorado quando quiser",
        "VALE-TIRA UMA PEÇA: guarde para mandar o outro tirar uma peça quando quiser"
    ]
}

ORIGINAL_DICE = {
    "acao_corpo": {
        "acoes": [
            "Lamber intensamente", "Chupar e morder de leve", "Dar beijos quentes e molhados em",
            "Respirar quente e devagar sobre", "Passar a ponta da lingua bem devagar por",
            "Deslizar a sola do pe devagar por", "Dar palmadas em", "Arrastar as unhas bem levemente por",
            "Estimular com a ponta dos dedos", "Massagear de forma firme e sensual",
            "Dar mordidas leves e puxadinhas em", "Apertar e soltar com as maos em ritmo lento"
        ],
        "corpo": {
            "H": ["a cabeca do penis (glande)", "o saco escrotal", "a base do membro", "o perineo", "o tronco do membro", "a virilha"],
            "M": ["o clitoris e os grandes labios", "os mamilos", "a entrada vaginal", "o ponto G", "os seios", "a virilha"],
            "A": ["o pescoco", "a sola do pe", "os dedos do pe", "as costas", "a nuca", "o abdomen / barriga", "a virilha", "a bunda nua", "a coxa interna", "as orelhas"]
        }
    },
    "posicao_local": {
        "locais": ["na cama principal", "no tapete do quarto", "no chuveiro com agua morna", "contra a parede", "na cadeira ou poltrona", "no sofa da sala"],
        "posicoes_por_local": {
            "na cama principal": [
                "Deitados na transversal da cama", "Missionario classico (olhos nos olhos)",
                "Cowboy / Cavalgada de frente", "Cowboy Invertido (de costas para o par)",
                "Frango Assado (pernas elevadas nos ombros)", "De lado (posicao de conchinha)"
            ],
            "no tapete do quarto": [
                "De quatro (com pegada firme nas coxas)", "De brucos, com o par por cima controlando o ritmo",
                "Sentada de frente, pernas entrelacadas", "De joelhos, de frente um para o outro"
            ],
            "no chuveiro com agua morna": [
                "De pe (homem penetra ou estimula por tras)", "Apoiados contra o azulejo do box",
                "De pe com uma das pernas erguida e apoiada", "Abraco colado recebendo as caricias"
            ],
            "contra a parede": [
                "O homem deve segurar a mulher pelas coxas no ar", "Mulher de costas encostada na parede",
                "Homem encostado e mulher controlando pela frente", "Prensa erotica com os corpos colados"
            ],
            "na cadeira ou poltrona": [
                "Homem sentado e mulher cavalgando por cima", "Mulher sentada de costas e homem dominando por tras",
                "Sentados de frente se beijando intensamente", "Encaixe perfeito usando o encosto de apoio"
            ],
            "no sofa da sala": [
                "Sentados de lado, pernas entrelacadas no sofa", "Um deitado no sofa e o outro por cima, de frente",
                "De joelhos no chao, com o par sentado na beira do sofa", "Deitados no sofa, corpos colados de lado"
            ]
        }
    },
    "brinquedos_acessorios": {
        "acoes": [
            "Usar o sugador de clitoris (a rosa) na velocidade progressiva em (se nao tiver, use a boca e os dedos em ritmo progressivo)",
            "Usar o vibrador classico com bastante gel lubrificante em (se nao tiver, use os dedos com bastante gel)",
            "Passar oleo de massagem morno e espalhar usando o proprio peito em",
            "Usar uma gravata, cinto ou venda para limitar os movimentos e focar em",
            "Usar uma lingerie ou salto alto especifico e focar o estimulo em",
            "Passar um cubo de gelo de forma lenta e arrepiante por",
            "Usar so as maos com oleo ou gel, em movimentos lentos e circulares, em",
            "Massagear com os pes descalcos, bem devagar, em"
        ],
        "foco": {
            "H": ["o membro erete", "a base do tronco e abdomen", "o perineo", "os mamilos"],
            "M": ["o clitoris", "os mamilos", "os seios", "a entrada vaginal"],
            "A": ["o pescoco", "a barriga", "a parte interna das coxas", "a bunda nua", "as costas"]
        }
    },
    "clima_intensidade": {
        "estilos": [
            "Pegada firme, sussurrada e extremamente dominante",
            "Toque extremamente lento, suave e carinhoso",
            "Provocacao total: estimule o par por 1 minuto, mas pare antes que ele chegue ao limite",
            "Fazer o estimulo de olhos vendados, guiando-se apenas pelo som dos gemidos",
            "Movimentos rapidos e profundos, focando na intensidade"
        ],
        "restricoes": [
            "sem poder emitir absolutamente nenhum gemido alto (apenas sussurros)",
            "mantendo contato visual ininterrupto nos olhos do outro",
            "com as maos do parceiro presas ou seguras para tras",
            "enquanto fala palavras sujas e confissões safadas no ouvido",
            "mantendo o corpo completamente colado ao do parceiro"
        ]
    }
}

ORIGINAL_CHALLENGES_TIME = [
    # v5: 7 -> 12 desafios, com tipos variados e pronomes neutros (funcionam
    # nos dois sentidos — antes 3 desafios assumiam que quem recebia era
    # mulher: "masturbá-la", "se ela gemer", "tocá-la"). Tipos: 4 de toque,
    # 3 de fala/provocação, 3 de olhos vendados/resistência, 2 de
    # posição/movimento. Durações 30/45/60s (discover_time lê "N segundos").
    # Toque:
    "{mandante} deve chupar e massagear o mamilo de {alvo} de forma ininterrupta por 60 segundos. Se {alvo} gemer alto antes do tempo acabar, {mandante} ganha 1 ponto!",
    "{mandante} deve usar a sola dos pés para massagear e provocar a intimidade de {alvo} por 60 segundos sem rir. Quem recebe deve manter contato visual.",
    "{mandante} deve acariciar lentamente a intimidade de {alvo} usando apenas a ponta das unhas por cima do tecido por 60 segundos. Não vale tirar a roupa!",
    "{mandante} deve ficar por cima de {alvo} em conchinha e estimular a intimidade de {alvo} de forma firme por 60 segundos. {alvo} deve ditar o ritmo puxando os braços de {mandante}.",
    # Fala / provocação:
    "{mandante} deve sussurrar e descrever a coisa mais proibida que quer fazer com {alvo} na Fase 3, mantendo a boca colada no ouvido de {alvo} por 45 segundos.",
    "{mandante} deve olhar nos olhos de {alvo} e descrever em 30 segundos, sem tocar, exatamente o que vai fazer com {alvo} quando o tempo acabar.",
    "{mandante} deve confessar em voz alta, por 45 segundos, três coisas que já imaginou fazendo com {alvo} em lugares diferentes — sem repetir nenhuma.",
    # Olhos vendados / adivinhação / resistência:
    "{mandante} deve ficar de olhos vendados. {alvo} usará uma parte secreta do corpo para tocar {mandante} e {mandante} deve adivinhar qual é em 45 segundos.",
    "{mandante} deve prender as mãos de {alvo} acima da cabeça e cobrir o peito e o abdômen de {alvo} com beijos e mordidinhas sem parar por 45 segundos.",
    "{mandante} deve ficar de olhos vendados por 60 segundos enquanto {alvo} provoca com beijos leves onde quiser — {mandante} não pode tocar {alvo} de volta até o tempo acabar.",
    # Posição / movimento:
    "{mandante} e {alvo} devem trocar de posição três vezes em 45 segundos, sem parar de se beijar nenhuma vez.",
    "{mandante} deve segurar {alvo} contra a parede (ou a cama) e beijar o pescoço de {alvo} por 30 segundos sem usar as mãos."
]

ORIGINAL_NEVER_CARDS = [
    # v5: 7 -> 15 cartas, leves e quentes misturadas (sem fase nova).
    # Removidas 3 que repetiam temas do baralho principal: comprar brinquedo
    # com vergonha, fantasia de saltos altos/lingerie não contada, e se
    # masturbar pensando na última noite. Mantidas 4 das originais e
    # criadas 11 novas (lugares, mensagens, sonhos, ciúme, ousadia).
    "Eu nunca tive um pensamento extremamente safado com o meu par no meio de uma festa ou evento familiar.",
    "Eu nunca mandei uma mensagem safada para o meu par no meio do trabalho e fiquei esperando a reação o dia todo.",
    "Eu nunca reparei na roupa de academia ou de trabalho do meu par com segundas intenções exageradas.",
    "Eu nunca sonhei com o meu par e acordei com vontade de continuar o sonho na vida real.",
    "Eu nunca fingi que estava dormindo ou cansado só para ver se o meu par vinha me provocar ou iniciar as carícias.",
    "Eu nunca fiquei com ciúme de alguém olhando para o meu par e gostei de sentir isso.",
    "Eu nunca quis mandar o meu par tirar a roupa imediatamente de forma autoritária ou dominante.",
    "Eu nunca pensei em transar em um lugar totalmente novo, como um carro, uma praia vazia ou um elevador.",
    "Eu nunca provoquei o meu par de propósito só para ver até onde o meu par aguentava sem me puxar para o quarto.",
    "Eu nunca quis acordar o meu par no meio da noite só para transar e voltar a dormir.",
    "Eu nunca deixei uma peça íntima minha (ou do meu par) esquecida de propósito em um lugar visível.",
    "Eu nunca fiquei com tesão só de lembrar de uma conversa safada que tivemos por mensagem.",
    "Eu nunca quis experimentar uma noite em que um manda e o outro só obedece, sem discutir nada antes.",
    "Eu nunca gravei (ou quis gravar) um vídeo nosso só para assistir depois, a sós.",
    "Eu nunca desejei que o nosso banho juntos durasse mais do que o normal, só para continuar as carícias."
]

ORIGINAL_PUNISHMENTS = [
    "Tomar um gole do vinho ou bebida mais forte de joelhos na frente de {alvo}.",
    "{mandante} deve levar 3 palmadas estaladas na bunda dadas por {alvo} agora mesmo.",
    "Ficar sem falar absolutamente nenhuma palavra até a sua próxima rodada acabar.",
    "Deixar {alvo} morder levemente o seu mamilo esquerdo ou pescoço como punição.",
    "Tirar mais uma peça de roupa imediatamente.",
    "Fazer uma massagem rápida de 1 minuto nos pés de {alvo} sem reclamar.",
    "Lamber lentamente o pescoço de {alvo} de baixo para cima como um pedido de desculpas."
]

ACTIVE_ROOMS = {}

GAME_LABELS = {
    "cards": "Baralho de Cartas",
    "dice": "Dados Eróticos",
    "time": "Contra o Relógio",
    "never": "Eu Nunca Picante"
}

def generate_room_id():
    while True:
        room_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
        if room_id not in ACTIVE_ROOMS:
            return room_id

def get_initial_room_state():
    return {
        "state": {
            "players": {},
            "current_player": None,
            "target_player": None,
            "current_cards": {},
            "game_started": False,
            "play_mode": "separated",
            "game_type": "cards",
            "dice_category": "all",
            "single_player_names": {"H": "Homem", "M": "Mulher"},
            "single_turn_gender": "H",
            "scores": {},
            "has_double_turn": False,
            "game_over": False,
            "rounds_played": {},
            "last_chosen_by": "",
            "creator_name": "",
            "creator_gender": ""
        },
        "session_cards": copy.deepcopy(ORIGINAL_CARDS),
        "session_vales": copy.deepcopy(ORIGINAL_VALES),
        "session_dice": copy.deepcopy(ORIGINAL_DICE),
        "session_never": list(ORIGINAL_NEVER_CARDS),
        "session_time": list(ORIGINAL_CHALLENGES_TIME),
        "session_punishments": copy.deepcopy(ORIGINAL_PUNISHMENTS),
        "dice_pool_shuffle": []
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

@socketio.on('create_room')
def handle_create_room():
    room_id = generate_room_id()
    ACTIVE_ROOMS[room_id] = get_initial_room_state()
    emit('room_created', {'room_id': room_id, 'game_type': 'cards'})

@socketio.on('check_room_status')
def handle_check_room(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id in ACTIVE_ROOMS:
        players = ACTIVE_ROOMS[room_id]["state"]["players"]
        emit('room_status_checked', {
            'valid': True,
            'game_type': ACTIVE_ROOMS[room_id]["state"]["game_type"],
            'creator_name': ACTIVE_ROOMS[room_id]["state"]["creator_name"],
            'creator_gender': ACTIVE_ROOMS[room_id]["state"]["creator_gender"],
            'players': [{"name": p["name"], "gender": p["gender"]} for p in players.values()]
        })
    else:
        emit('room_status_checked', {'valid': False})

@socketio.on('join_game')
def handle_join(data):
    room_id = data.get('room_id', '').strip().upper()
    player_name = data.get('name', 'Anonimo').strip()
    gender = data.get('gender')
    mode = data.get('mode', 'separated')
    partner_name = data.get('partner_name', '').strip()
    game_type = data.get('game_type', 'cards')
    dice_category = data.get('dice_category', 'all')

    # v3: retomar. O sid muda a cada reload, então SINGLE_<sid> novo criava
    # uma sala zerada e perdia placar/progresso/turno (bug do reteste).
    # Reusa a sala salva; o snapshot só é usado para restaurar se o
    # servidor estiver zerado (sala recriada após restart do Render).
    resume = bool(data.get('resume', False))
    saved_room_id = str(data.get('saved_room_id') or '').strip().upper()
    snapshot = data.get('snapshot') or {}
    if not isinstance(snapshot, dict):
        snapshot = {}

    if mode == "single":
        if saved_room_id and saved_room_id in ACTIVE_ROOMS:
            room_id = saved_room_id
        elif room_id.startswith("SINGLE_") and room_id in ACTIVE_ROOMS:
            room_id = room_id
        else:
            room_id = f"SINGLE_{request.sid[:6].upper()}"
        if room_id not in ACTIVE_ROOMS:
            ACTIVE_ROOMS[room_id] = get_initial_room_state()

    if room_id not in ACTIVE_ROOMS:
        emit('error', {'msg': 'Código de sala inválido!'})
        return

    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    join_room(room_id)

    if len(game_state["players"]) == 0 and mode == "separated":
        game_state["game_type"] = game_type
        game_state["dice_category"] = dice_category
        game_state["creator_name"] = player_name
        game_state["creator_gender"] = gender
        game_state["last_chosen_by"] = f"{player_name} definiu: {GAME_LABELS.get(game_type, game_type)}"

    game_state["play_mode"] = mode

    if mode == "single":
        snap_rounds = snapshot.get("rounds_played") or {}
        snap_scores = snapshot.get("scores") or {}
        snap_total = 0
        if isinstance(snap_rounds, dict):
            for _r in snap_rounds.values():
                if isinstance(_r, dict):
                    snap_total += sum(int(v) for v in _r.values())
        srv_total = 0
        for _r in (game_state.get("rounds_played") or {}).values():
            if isinstance(_r, dict):
                srv_total += sum(int(v) for v in _r.values())
        if resume and snap_total > 0:
            # Retomar: nunca zera. Se a sala ainda existe com placar, mantém
            # tudo (placar, progresso, turno, carta atual) e não sorteia de novo.
            # Se a sala se perdeu no servidor, recria o jogo a partir do snapshot.
            if not game_state.get("game_started") or srv_total == 0:
                snap_names = snapshot.get("single_player_names") or {}
                game_state["game_type"] = game_type
                game_state["dice_category"] = dice_category
                game_state["single_player_names"] = {
                    "H": snap_names.get("H") or (player_name if player_name else "Homem"),
                    "M": snap_names.get("M") or (partner_name if partner_name else "Mulher")
                }
                game_state["scores"] = {"H": int(snap_scores.get("H", 0)), "M": int(snap_scores.get("M", 0))}
                game_state["rounds_played"] = {
                    # v5: trava cada fase em 5/5 também ao restaurar o
                    # snapshot (um snapshot da versão com o bug podia trazer 8).
                    g: {"fase1": min(5, int((snap_rounds.get(g) or {}).get("fase1", 0))),
                        "fase2": min(5, int((snap_rounds.get(g) or {}).get("fase2", 0))),
                        "fase3": min(5, int((snap_rounds.get(g) or {}).get("fase3", 0)))}
                    for g in ("H", "M")
                }
                if snapshot.get("single_turn_gender") in ("H", "M"):
                    game_state["single_turn_gender"] = snapshot["single_turn_gender"]
                game_state["game_started"] = True
                game_state["game_over"] = False
                game_state["has_double_turn"] = False
            emit('single_room_ready', {'room_id': room_id})
            update_all_clients(room_id)
            return
        if resume and game_state.get("game_started") and not game_state.get("game_over"):
            emit('single_room_ready', {'room_id': room_id})
            update_all_clients(room_id)
            return
        game_state["game_type"] = game_type
        game_state["dice_category"] = dice_category
        game_state["game_started"] = True
        game_state["game_over"] = False
        game_state["single_player_names"] = {
            "H": player_name if player_name else "Homem",
            "M": partner_name if partner_name else "Mulher"
        }
        game_state["single_turn_gender"] = "H"
        game_state["current_cards"] = {}
        game_state["scores"] = {"H": 0, "M": 0}

        game_state["rounds_played"] = {
            "H": {"fase1": 0, "fase2": 0, "fase3": 0},
            "M": {"fase1": 0, "fase2": 0, "fase3": 0}
        }
        game_state["has_double_turn"] = False

        emit('single_room_ready', {'room_id': room_id})

        emit('start_roulette_animation', {
            'winner_id': request.sid,
            'winner_name': game_state["single_player_names"]["H"],
            'is_double': False
        })
        update_all_clients(room_id)
    else:
        existing_pid = None
        for pid, p in game_state["players"].items():
            if p["name"] == player_name:
                existing_pid = pid
                break

        if existing_pid:
            game_state["players"][request.sid] = game_state["players"].pop(existing_pid)
            if game_state["current_player"] == existing_pid: game_state["current_player"] = request.sid
            if game_state["target_player"] == existing_pid: game_state["target_player"] = request.sid
            if existing_pid in game_state["scores"]:
                game_state["scores"][request.sid] = game_state["scores"].pop(existing_pid)
            if existing_pid in game_state["rounds_played"]:
                game_state["rounds_played"][request.sid] = game_state["rounds_played"].pop(existing_pid)
            update_all_clients(room_id)
        else:
            if len(game_state["players"]) < 2:
                game_state["players"][request.sid] = {"name": player_name, "gender": gender, "ready": False, "score_key": gender}
                game_state["scores"][gender] = 0
                game_state["rounds_played"][gender] = {"fase1": 0, "fase2": 0, "fase3": 0}
                update_all_clients(room_id)
            else:
                emit('error', {'msg': 'O casal já está na sala!'})

@socketio.on('player_ready')
def handle_ready(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if game_state["play_mode"] == "single": return

    # v3: se o jogo já começou, "Estou Pronto" de novo (ex: após reload)
    # não pode reiniciar nada — senão o all-ready abaixo zeraria placar
    # e baralho. Só reenvia o estado atual.
    if game_state.get("game_started") and not game_state.get("game_over"):
        update_all_clients(room_id)
        return

    if request.sid in game_state["players"]:
        game_state["players"][request.sid]["ready"] = True
        p_ids = list(game_state["players"].keys())

        if len(p_ids) == 2 and all(game_state["players"][uid]["ready"] for uid in p_ids):
            game_state["game_started"] = True
            game_state["game_over"] = False

            room["session_cards"] = copy.deepcopy(ORIGINAL_CARDS)
            room["session_vales"] = copy.deepcopy(ORIGINAL_VALES)
            room["session_dice"] = copy.deepcopy(ORIGINAL_DICE)
            room["session_never"] = list(ORIGINAL_NEVER_CARDS)
            room["session_time"] = list(ORIGINAL_CHALLENGES_TIME)
            game_state["current_cards"] = {}
            game_state["has_double_turn"] = False

            game_state["scores"] = {"H": 0, "M": 0}
            game_state["rounds_played"] = {
                "H": {"fase1": 0, "fase2": 0, "fase3": 0},
                "M": {"fase1": 0, "fase2": 0, "fase3": 0}
            }

            random.shuffle(p_ids)
            game_state["current_player"] = p_ids[0]
            game_state["target_player"] = p_ids[1]

            is_double = random.random() < 0.15
            game_state["has_double_turn"] = is_double

            socketio.emit('start_roulette_animation', {
                'winner_id': game_state["current_player"],
                'winner_name': game_state["players"][game_state["current_player"]]["name"],
                'is_double': is_double
            }, to=room_id)
            update_all_clients(room_id)
            return

        update_all_clients(room_id)

@socketio.on('draw_card')
def handle_draw(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"] or game_state["game_over"]: return
    fase = data.get('fase')
    tipo = data.get('type')

    if game_state["game_type"] != "cards": return

    if game_state["play_mode"] == "single":
        genero_mandante = game_state["single_turn_gender"]
        genero_alvo = "M" if genero_mandante == "H" else "H"
        mandante_nome = game_state["single_player_names"][genero_mandante]
        alvo_nome = game_state["single_player_names"][genero_alvo]
    else:
        if request.sid != game_state["current_player"]: return
        mandante_nome = game_state["players"][request.sid]["name"]
        alvo_nome = game_state["players"][game_state["target_player"]]["name"]
        genero_mandante = game_state["players"][request.sid]["gender"]

    session_cards = room["session_cards"]
    if fase in session_cards and tipo in session_cards[fase]:
        available_pools = [k for k in ["A", genero_mandante] if session_cards[fase][tipo][k]]

        if not available_pools:
            session_cards[fase][tipo] = copy.deepcopy(ORIGINAL_CARDS[fase][tipo])
            available_pools = [k for k in ["A", genero_mandante] if session_cards[fase][tipo][k]]

        chosen_pool = random.choice(available_pools)
        text = session_cards[fase][tipo][chosen_pool].pop(random.randint(0, len(session_cards[fase][tipo][chosen_pool]) - 1))

        text_formatado = text.replace("{mandante}", mandante_nome).replace("{MANDANTE}", mandante_nome.upper())
        text_formatado = text_formatado.replace("{alvo}", alvo_nome).replace("{ALVO}", alvo_nome.upper())

        pontos_fase = {"fase1": 1, "fase2": 2, "fase3": 4}[fase]
        fase_labels = {"fase1": "AQUECIMENTO", "fase2": "PRELIMINAR", "fase3": "O ATO"}
        tipo_label = "VERDADE" if tipo == "verdade" else "DESAFIO"

        game_state["current_cards"] = {
            "fase_key": f"cards_{fase}_{tipo}",
            "real_fase": fase,
            "type": f"{fase_labels[fase]} - {tipo_label}",
            "text": text_formatado,
            "duration": discover_time(text),
            "points": pontos_fase
        }
        update_all_clients(room_id)

@socketio.on('draw_vale')
def handle_draw_vale(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"] or game_state["game_over"]: return

    if game_state["game_type"] != "cards": return

    if game_state["play_mode"] == "single":
        genero_mandante = game_state["single_turn_gender"]
        genero_alvo = "M" if genero_mandante == "H" else "H"
        mandante_nome = game_state["single_player_names"][genero_mandante]
        alvo_nome = game_state["single_player_names"][genero_alvo]
    else:
        if request.sid != game_state["current_player"]: return
        mandante_nome = game_state["players"][request.sid]["name"]
        alvo_nome = game_state["players"][game_state["target_player"]]["name"]
        genero_mandante = game_state["players"][request.sid]["gender"]

    session_vales = room.get("session_vales")
    if session_vales is None:
        session_vales = copy.deepcopy(ORIGINAL_VALES)
        room["session_vales"] = session_vales

    available_pools = [k for k in ["A", genero_mandante] if session_vales[k]]

    if not available_pools:
        room["session_vales"] = copy.deepcopy(ORIGINAL_VALES)
        session_vales = room["session_vales"]
        available_pools = [k for k in ["A", genero_mandante] if session_vales[k]]

    chosen_pool = random.choice(available_pools)
    text = session_vales[chosen_pool].pop(random.randint(0, len(session_vales[chosen_pool]) - 1))

    text_formatado = text.replace("{mandante}", mandante_nome).replace("{MANDANTE}", mandante_nome.upper())
    text_formatado = text_formatado.replace("{alvo}", alvo_nome).replace("{ALVO}", alvo_nome.upper())

    game_state["current_cards"] = {
        "fase_key": "vale",
        "real_fase": "fase1",
        "type": "🎫 VALE",
        "text": text_formatado,
        "duration": 0,
        "points": 0
    }
    update_all_clients(room_id)

@socketio.on('roll_dice')
def handle_roll_dice(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"] or game_state["game_over"]: return

    if game_state["play_mode"] == "single":
        genero_mandante = game_state["single_turn_gender"]
        genero_alvo = "M" if genero_mandante == "H" else "H"
        nome_mandante = game_state["single_player_names"][genero_mandante]
        nome_alvo = game_state["single_player_names"][genero_alvo]
    else:
        if request.sid != game_state["current_player"]: return
        genero_alvo = game_state["players"][game_state["target_player"]]["gender"]
        nome_mandante = game_state["players"][request.sid]["name"]
        nome_alvo = game_state["players"][game_state["target_player"]]["name"]

    chosen_cat = game_state["dice_category"]

    if chosen_cat == "all":
        if not room.get("dice_pool_shuffle"):
            room["dice_pool_shuffle"] = ["acao_corpo", "posicao_local", "brinquedos_acessorios", "clima_intensidade"]
            random.shuffle(room["dice_pool_shuffle"])
        chosen_cat = room["dice_pool_shuffle"].pop(0)

    resultado = ""
    if chosen_cat == "acao_corpo":
        acao = random.choice(ORIGINAL_DICE["acao_corpo"]["acoes"])
        opcoes_validas = ORIGINAL_DICE["acao_corpo"]["corpo"]["A"] + ORIGINAL_DICE["acao_corpo"]["corpo"][genero_alvo]
        corpo = random.choice(opcoes_validas)
        resultado = f"🎲 [AÇÃO & CORPO]\n\n👉 {nome_mandante} deve: {acao.upper()} ➡️ {corpo.upper()} de {nome_alvo} por 45 segundos!"

    elif chosen_cat == "posicao_local":
        loc = random.choice(ORIGINAL_DICE["posicao_local"]["locais"])
        pos = random.choice(ORIGINAL_DICE["posicao_local"]["posicoes_por_local"][loc])
        resultado = f"🎲 [POSIÇÃO & LOCAL]\n\n👉 O casal deve iniciar ou simular a posição:\n⚡ {pos.upper()}\n📍 Local: {loc.upper()}!"

    elif chosen_cat == "brinquedos_acessorios":
        acao = random.choice(ORIGINAL_DICE["brinquedos_acessorios"]["acoes"])
        opcoes_validas = ORIGINAL_DICE["brinquedos_acessorios"]["foco"]["A"] + ORIGINAL_DICE["brinquedos_acessorios"]["foco"][genero_alvo]
        foco = random.choice(opcoes_validas)
        resultado = f"🎲 [BRINQUEDOS & ACESSÓRIOS]\n\n👉 {nome_mandante} deve:\n⚡ {acao.upper()} ➡️ {foco.upper()} de {nome_alvo}."

    elif chosen_cat == "clima_intensidade":
        estilo = random.choice(ORIGINAL_DICE["clima_intensidade"]["estilos"])
        restricao = random.choice(ORIGINAL_DICE["clima_intensidade"]["restricoes"])
        resultado = f"🎲 [CLIMA & RESTRIÇÃO]\n\n👉 Realizem as carícias da rodada com o clima:\n🔥 {estilo.upper()}\n⚠️ Regra: {restricao.upper()}!"

    game_state["current_cards"] = {
        "fase_key": "dice",
        "real_fase": "fase2",
        "type": "🎲 DADOS ERÓTICOS",
        "text": resultado,
        "duration": 45 if chosen_cat == "acao_corpo" else 0,
        "points": 2
    }
    update_all_clients(room_id)

@socketio.on('draw_time_challenge')
def handle_draw_time(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"] or game_state["game_over"]: return

    if not room["session_time"]:
        room["session_time"] = list(ORIGINAL_CHALLENGES_TIME)

    if game_state["play_mode"] == "single":
        genero_mandante = game_state["single_turn_gender"]
        genero_alvo = "M" if genero_mandante == "H" else "H"
        mandante_nome = game_state["single_player_names"][genero_mandante]
        alvo_nome = game_state["single_player_names"][genero_alvo]
    else:
        if request.sid != game_state["current_player"]: return
        mandante_nome = game_state["players"][request.sid]["name"]
        alvo_nome = game_state["players"][game_state["target_player"]]["name"]

    text = room["session_time"].pop(random.randint(0, len(room["session_time"]) - 1))
    text_formatado = text.replace("{mandante}", mandante_nome).replace("{alvo}", alvo_nome)

    game_state["current_cards"] = {
        "fase_key": "time",
        "real_fase": "fase2",
        "type": "⏱️ DESAFIO CONTRA O RELÓGIO",
        "text": text_formatado,
        "duration": discover_time(text),
        "points": 3
    }
    update_all_clients(room_id)

@socketio.on('draw_never_question')
def handle_draw_never(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"] or game_state["game_over"]: return

    if not room["session_never"]:
        room["session_never"] = list(ORIGINAL_NEVER_CARDS)

    text = room["session_never"].pop(random.randint(0, len(room["session_never"]) - 1))

    game_state["current_cards"] = {
        "fase_key": "never",
        "real_fase": "fase1",
        "type": "🥂 EU NUNCA PICANTE",
        "text": f"{text}\n\n👉 Se você já fez isso, DÊ UM GOLE NA BEBIDA E CONFESSE!",
        "duration": 0,
        "points": 1
    }
    update_all_clients(room_id)

@socketio.on('trigger_punishment')
def handle_punishment(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"] or game_state["game_over"]: return

    if not room["session_punishments"]:
        room["session_punishments"] = copy.deepcopy(ORIGINAL_PUNISHMENTS)

    if game_state["play_mode"] == "single":
        genero_mandante = game_state["single_turn_gender"]
        genero_alvo = "M" if genero_mandante == "H" else "H"
        mandante_nome = game_state["single_player_names"][genero_mandante]
        alvo_nome = game_state["single_player_names"][genero_alvo]
    else:
        mandante_nome = game_state["players"][request.sid]["name"]
        alvo_nome = game_state["players"][game_state["target_player"]]["name"]

    punish_text = room["session_punishments"].pop(random.randint(0, len(room["session_punishments"]) - 1))
    formatted_punish = punish_text.replace("{mandante}", mandante_nome).replace("{alvo}", alvo_nome)

    game_state["current_cards"] = {
        "fase_key": "punishment",
        "real_fase": "fase1",
        "type": "🛑 CASTIGO COMPULSÓRIO",
        "text": f"Você pulou a rodada!\nCumpra o seguinte castigo:\n\n{formatted_punish}",
        "duration": 0,
        "points": 0
    }
    update_all_clients(room_id)

@socketio.on('request_cards_dataset')
def handle_request_dataset(data):
    room_id = data.get('room_id', '').strip().upper()
    update_all_clients(room_id)
    # Devolve o baralho DA SESSÃO (com as cartas personalizadas da sala),
    # não o ORIGINAL_CARDS global — senão o editor não mostra o que foi
    # adicionado e não reflete o que já foi sorteado/removido na sessão.
    deck = ORIGINAL_CARDS
    if room_id in ACTIVE_ROOMS:
        deck = ACTIVE_ROOMS[room_id].get("session_cards", ORIGINAL_CARDS)
    emit('receive_cards_dataset', {'deck': deck})

@socketio.on('add_custom_card')
def handle_add_custom(data):
    fase = data.get('phase')
    tipo = data.get('type')
    executor = data.get('executor')
    text = data.get('text', '').strip()
    room_id = data.get('room_id', '').strip().upper()

    if room_id not in ACTIVE_ROOMS:
        return
    if fase in ORIGINAL_CARDS and tipo in ORIGINAL_CARDS[fase] and executor in ['H', 'M', 'A'] and text:
        ACTIVE_ROOMS[room_id]["session_cards"][fase][tipo][executor].append(text)
        handle_request_dataset({'room_id': room_id})

@socketio.on('delete_custom_card')
def handle_delete_custom(data):
    fase = data.get('phase')
    tipo = data.get('type')
    origin = data.get('origin')
    idx = data.get('index')
    text = (data.get('text') or '').strip()
    room_id = data.get('room_id', '').strip().upper()

    if room_id not in ACTIVE_ROOMS:
        emit('card_delete_result', {'ok': False, 'msg': 'Sala não encontrada.'})
        return
    if fase not in ORIGINAL_CARDS or tipo not in ORIGINAL_CARDS[fase] or origin not in ['H', 'M', 'A']:
        emit('card_delete_result', {'ok': False, 'msg': 'Carta inválida.'})
        return
    # v3: o índice vem do pool filtrado do editor e pode estar defasado
    # (cartas já sorteadas saem do baralho da sessão). Tenta pelo índice
    # e, se não bater, remove pelo texto exato. Nunca toca ORIGINAL_CARDS.
    pool = ACTIVE_ROOMS[room_id]["session_cards"][fase][tipo][origin]
    removed = None
    if isinstance(idx, int) and 0 <= idx < len(pool):
        removed = pool.pop(idx)
    elif text and text in pool:
        pool.remove(text)
        removed = text
    if removed is None:
        emit('card_delete_result', {'ok': False, 'msg': 'Não foi possível excluir: carta não encontrada na sessão.'})
        return
    handle_request_dataset({'room_id': room_id})
    emit('card_delete_result', {'ok': True, 'msg': 'Carta excluída ✓'})

@socketio.on('end_game')
def handle_end_game(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"]: return
    game_state["game_over"] = True

    if game_state["play_mode"] == "single":
        p1_name = game_state["single_player_names"]["H"]
        p2_name = game_state["single_player_names"]["M"]
        p1_pts = game_state["scores"]["H"]
        p2_pts = game_state["scores"]["M"]
    else:
        p_ids = list(game_state["players"].keys())
        p1_name = game_state["players"][p_ids[0]]["name"]
        p2_name = game_state["players"][p_ids[1]]["name"] if len(p_ids) > 1 else "Parceiro"
        p1_pts = game_state["scores"].get("H", 0)
        p2_pts = game_state["scores"].get("M", 0)

    if p1_pts > p2_pts:
        vencedor = f"🏆 {p1_name.upper()} MANDOU NA NOITE!"
        sub = f"Com {p1_pts} pontos contra {p2_pts} de {p2_name}. Chegou a hora de cobrar o seu desejo ou aplicar o castigo final! 🔥"
    elif p2_pts > p1_pts:
        vencedor = f"🏆 {p2_name.upper()} MANDOU NA NOITE!"
        sub = f"Com {p2_pts} pontos contra {p1_pts} de {p1_name}. Chegou a hora de cobrar o seu desejo ou aplicar o castigo final! 🔥"
    else:
        vencedor = "⚖️ EMPATE ARDENTE!"
        sub = f"Ambos terminaram com {p1_pts} pontos! Empate no prazer... Resolvam na cama quem vai pagar o desejo agora! 😉👅"

    socketio.emit('game_update', {
        'is_my_turn': False,
        'card': {
            "fase_key": "game_over",
            "real_fase": "fase3",
            "type": "🏁 FIM DE JOGO",
            "text": f"{vencedor}\n\n{sub}",
            "duration": 0,
            "points": 0
        },
        'game_started': True,
        'game_over': True,
        'score_board': "Partida Encerrada!",
        'rounds_played': game_state["rounds_played"],
        'active_gender': "H"
    }, to=room_id)

@socketio.on('restart_game')
def handle_restart_game(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    game_state["scores"] = {"H": 0, "M": 0}
    game_state["rounds_played"] = {
        "H": {"fase1": 0, "fase2": 0, "fase3": 0},
        "M": {"fase1": 0, "fase2": 0, "fase3": 0}
    }
    room["session_cards"] = copy.deepcopy(ORIGINAL_CARDS)
    room["session_vales"] = copy.deepcopy(ORIGINAL_VALES)
    room["session_dice"] = copy.deepcopy(ORIGINAL_DICE)
    room["session_never"] = list(ORIGINAL_NEVER_CARDS)
    room["session_time"] = list(ORIGINAL_CHALLENGES_TIME)
    room["session_punishments"] = copy.deepcopy(ORIGINAL_PUNISHMENTS)
    room["dice_pool_shuffle"] = []
    game_state["current_cards"] = {}
    game_state["game_over"] = False
    game_state["game_started"] = False
    game_state["has_double_turn"] = False
    for p in game_state["players"].values():
        p["ready"] = False
    if game_state["play_mode"] == "single":
        # v3: no modo 1 celular não há lobby nem "Estou Pronto" (handle_ready
        # retorna cedo) — voltar para a prontidão deixava o jogo travado.
        # Reinicia direto no jogo, com a roleta de quem começa.
        game_state["game_started"] = True
        game_state["single_turn_gender"] = "H"
        socketio.emit('start_roulette_animation', {
            'winner_id': request.sid,
            'winner_name': game_state["single_player_names"]["H"],
            'is_double': False
        }, to=room_id)
        update_all_clients(room_id)
        return
    update_all_clients(room_id)

@socketio.on('change_category')
def handle_change_category(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"]: return
    if game_state["play_mode"] != "single" and request.sid != game_state["current_player"]: return
    game_state["current_cards"] = {}
    update_all_clients(room_id)

@socketio.on('start_synced_timer')
def handle_start_timer(data):
    room_id = data.get('room_id', '').strip().upper()
    socketio.emit('trigger_visual_timer', {'duration': data.get('duration')}, to=room_id)

@socketio.on('next_turn')
def handle_next_turn(data):
    room_id = data.get('room_id', '').strip().upper()
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if not game_state["game_started"] or game_state["game_over"]: return
    executed = data.get('executed', False)
    points_to_add = game_state["current_cards"].get('points', 0) if executed else 0
    fase_atual = game_state["current_cards"].get('real_fase', 'fase1')
    # v5 (bug 4): só carta de fase do baralho conta no progresso do casal.
    # Antes, VALE (real_fase fase1, 0 pts), castigo (real_fase fase1, 0 pts),
    # dados (fase2) e Eu Nunca (fase1) também somavam — por isso a F1 foi
    # para 8/5 no teste 7AHB: Cumprido em vale/castigo inflava a F1. E cada
    # fase trava em 5/5: não soma mais depois de atingir o teto.
    _fase_key = game_state["current_cards"].get('fase_key', '')
    _is_phase_card = _fase_key.startswith('cards_')
    def _count_phase(gender_key):
        if executed and _is_phase_card and fase_atual in ["fase1", "fase2", "fase3"]:
            if game_state["rounds_played"][gender_key][fase_atual] < 5:
                game_state["rounds_played"][gender_key][fase_atual] += 1

    gender_key = data.get('my_gender', 'H')

    if game_state["play_mode"] == "single":
        gen_m = game_state["single_turn_gender"]
        game_state["scores"][gen_m] += points_to_add
        _count_phase(gen_m)
        if game_state["has_double_turn"]:
            game_state["has_double_turn"] = False
        else:
            game_state["single_turn_gender"] = "M" if gen_m == "H" else "H"
        game_state["has_double_turn"] = random.random() < 0.15
        game_state["current_cards"] = {}
        update_all_clients(room_id)
    else:
        game_state["scores"][gender_key] += points_to_add
        _count_phase(gender_key)

        if game_state["has_double_turn"]:
            game_state["has_double_turn"] = False
            game_state["current_cards"] = {}
        else:
            p_ids = list(game_state["players"].keys())
            game_state["current_player"], game_state["target_player"] = game_state["target_player"], game_state["current_player"]
            game_state["current_cards"] = {}
            game_state["has_double_turn"] = random.random() < 0.15

        update_all_clients(room_id)

def update_all_clients(room_id):
    if room_id not in ACTIVE_ROOMS: return
    room = ACTIVE_ROOMS[room_id]
    game_state = room["state"]

    if game_state["play_mode"] == "single":
        turn_name = game_state["single_player_names"][game_state["single_turn_gender"]]
        score_text = f"📊 {game_state['single_player_names']['H']}: {game_state['scores']['H']} pts | {game_state['single_player_names']['M']}: {game_state['scores']['M']} pts"

        socketio.emit('game_update', {
            'is_my_turn': True,
            'mode': 'single',
            'room_id': room_id,
            'game_type': game_state["game_type"],
            'dice_category': game_state["dice_category"],
            'current_player_name': turn_name,
            'card': game_state["current_cards"],
            'game_started': game_state["game_started"],
            'game_over': game_state["game_over"],
            'score_board': score_text,
            'scores': dict(game_state['scores']),
            'rounds_played': game_state["rounds_played"],
            'is_double_active': game_state["has_double_turn"],
            'last_chosen_by': game_state["last_chosen_by"],
            'active_gender': game_state["single_turn_gender"]
        }, to=room_id)
    else:
        p_ids = list(game_state["players"].keys())

        p_h_name = "Homem"
        p_m_name = "Mulher"
        for pid in p_ids:
            if game_state["players"][pid]["gender"] == "H": p_h_name = game_state["players"][pid]["name"]
            if game_state["players"][pid]["gender"] == "M": p_m_name = game_state["players"][pid]["name"]

        score_text = f"📊 {p_h_name}: {game_state['scores'].get('H', 0)} pts | {p_m_name}: {game_state['scores'].get('M', 0)} pts"

        current_player_id = game_state["current_player"]
        current_name = game_state["players"][current_player_id]["name"] if current_player_id in game_state["players"] else "..."
        active_turn_gender = game_state["players"][current_player_id]["gender"] if current_player_id in game_state["players"] else "H"

        players_status = []
        for pid in p_ids:
            p = game_state["players"][pid]
            r_label = "Pronto" if p["ready"] else "Aguardando..."
            players_status.append(f"{p['name']}: {r_label}")

        for uid in p_ids:
            my_gender = game_state["players"][uid]["gender"]
            socketio.emit('game_update', {
                'is_my_turn': (uid == game_state["current_player"]),
                'mode': 'separated',
                'room_id': room_id,
                'game_type': game_state["game_type"],
                'dice_category': game_state["dice_category"],
                'current_player_name': current_name,
                'card': game_state["current_cards"],
                'game_started': game_state["game_started"],
                'game_over': game_state["game_over"],
                'score_board': score_text,
                'scores': {"H": game_state['scores'].get('H', 0), "M": game_state['scores'].get('M', 0)},
                'rounds_played': game_state["rounds_played"],
                'players_status': players_status,
                'am_i_ready': game_state["players"][uid]["ready"],
                'is_double_active': game_state["has_double_turn"],
                'last_chosen_by': game_state["last_chosen_by"],
                'active_gender': my_gender,
                'turn_gender': active_turn_gender
            }, room=uid)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host='0.0.0.0', port=port)
