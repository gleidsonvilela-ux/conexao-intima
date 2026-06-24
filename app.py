<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Conexão Íntima 🔥</title>
    <script src="https://cdn.socket.io/4.7.5/socket.io.min.js"></script>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background-color: #0d0105; color: #fff; text-align: center; padding: 20px; margin: 0;
            -webkit-tap-highlight-color: transparent;
            transition: background-color 0.8s ease;
        }
        .container { max-width: 400px; margin: auto; }
        input, button, select {
            width: 100%; padding: 14px; margin: 10px 0; border-radius: 8px; border: none; font-size: 16px; box-sizing: border-box;
        }
        input, select { background: #20040d; color: white; border: 1px solid #ff2a6d; }
        button { background: #ff2a6d; color: white; font-weight: bold; cursor: pointer; touch-action: manipulation; }
        button:disabled { background: #333; color: #777; border: 1px solid #444; cursor: not-allowed; }
        
        .card-box {
            background: linear-gradient(135deg, #1d020a 0%, #3d0517 100%);
            border: 2px solid #ff2a6d; border-radius: 12px; padding: 25px; margin: 20px 0; min-height: 150px;
            display: flex; flex-direction: column; justify-content: center; box-shadow: 0 0 15px rgba(255, 42, 109, 0.25);
            transition: all 0.5s ease;
        }
        .card-type { font-weight: bold; color: #ff2a6d; letter-spacing: 3px; margin-bottom: 15px; font-size: 20px; }
        .card-text { font-size: 18px; line-height: 1.5; color: #ffe6ee; white-space: pre-line; word-wrap: break-word;}
        .card-text.long { font-size: 15px; }

        .action-grid { display: grid; grid-template-columns: 1fr; gap: 12px; margin-top: 15px; }
        .btn-f1 { background: linear-gradient(90deg, #00c6ff, #0072ff); } 
        .btn-f2 { background: linear-gradient(90deg, #fe8c00, #f83600); } 
        .btn-f3 { background: linear-gradient(90deg, #f857a6, #ff5858); }
        .btn-dice { background: linear-gradient(90deg, #8a2387, #e94057); }
        
        .btn-success { background: linear-gradient(90deg, #27ae60, #2ecc71); font-size: 18px; }
        .btn-danger { background: linear-gradient(90deg, #c0392b, #e74c3c); font-size: 18px; }
        .btn-abort { background: #111; border: 1px solid #ff2a6d; font-size: 14px; margin-top: 25px; color: #ff2a6d; }

        .turn-indicator { font-size: 19px; margin: 15px 0; color: #ffb7b2; font-weight: bold; text-transform: uppercase; background: #1f030e; padding: 10px; border-radius: 8px; border: 1px solid #3d0519; }
        .score-indicator { font-size: 15px; margin: 15px 0; color: #fff; font-weight: bold; background: #260513; padding: 12px; border-radius: 8px; border: 1px solid #ff2a6d; }
        
        .mode-selector, .gender-selector { display: flex; gap: 10px; margin: 10px 0; }
        .selector-btn { background: #222; flex: 1; border: 1px solid #555; color: white; font-weight: normal; }
        .selector-btn.active { background: #ff2a6d; border-color: #ff2a6d; font-weight: bold; }
        .status-box { background: #1c0510; border: 1px dashed #ff2a6d; border-radius: 8px; padding: 15px; text-align: left; margin: 15px 0; font-size: 14px;}
        .status-item { margin: 5px 0; font-weight: bold; }
        
        #timer-container { display: none; margin: 15px 0; background: #1a0209; border-radius: 8px; padding: 10px; border: 1px solid #ff2a6d;}
        #timer-display { font-size: 32px; font-weight: bold; color: #ff2a6d; font-family: monospace; }
        .timer-btn { background: #27ae60; margin-top: 5px; font-size: 14px; padding: 8px; }
        
        /* ⚙️ ESTILO DO EDITOR RECONSTRUÍDO */
        #deck-editor {
            background: #150208; border-top: 2px solid #ff2a6d; padding: 20px;
            margin-top: 30px; text-align: left; border-radius: 12px; display: none;
        }
        .deck-title { font-weight: bold; color: #ffb7b2; border-bottom: 1px solid #3d0b1d; padding-bottom: 5px; margin-top: 15px; text-transform: uppercase; font-size: 13px;}
        .card-item {
            display: flex; justify-content: space-between; align-items: center;
            background: #23040f; padding: 8px 12px; margin: 5px 0; border-radius: 6px; font-size: 13px;
        }
        .del-btn { background: #c0392b; width: auto; padding: 4px 10px; margin: 0; font-size: 12px; border-radius: 4px;}
        .add-box { display: flex; gap: 5px; }
        .add-box input { margin: 0; padding: 10px; }
        .add-box button { margin: 0; width: 60px; padding: 10px; background: #27ae60; }

        #roulette-overlay {
            position: fixed; top:0; left:0; width:100vw; height:100vh;
            background: rgba(13,1,5,0.95); display:flex; flex-direction:column;
            justify-content:center; align-items:center; z-index:9999; display:none;
        }
        .spinner {
            width: 80px; height: 80px; border: 8px solid #222; border-top: 8px solid #ff2a6d; border-radius: 50%;
            animation: spin 1s linear infinite; margin-bottom: 20px;
        }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    </style>
</head>
<body>
    <div id="roulette-overlay">
        <div class="spinner"></div>
        <h2 id="roulette-title" style="color:#ff2a6d; text-align:center; padding: 0 10px;">GIRANDO A GARRAFA...</h2>
        <p id="roulette-subtitle" style="color:#aaa;">Sorteando quem comandará a próxima ação!</p>
    </div>

    <div class="container">
        <h1 style="color: #ff2a6d; text-shadow: 0 0 10px rgba(255,42,109,0.4);">🔥 Conexão Íntima</h1>
        
        <div id="login-screen">
            <p style="margin-bottom:2px;">Como vão jogar hoje?</p>
            <div class="mode-selector">
                <button type="button" class="selector-btn active" id="mode-separated" onclick="setMode('separated')">📱 2 Celulares</button>
                <button type="button" class="selector-btn" id="mode-single" onclick="setMode('single')">📺 1 Celular Só</button>
            </div>

            <p style="margin-top:15px; margin-bottom:2px;">Seu Gênero:</p>
            <div class="gender-selector">
                <button type="button" class="selector-btn" id="btn-H" onclick="setGender('H')">Homem</button>
                <button type="button" class="selector-btn" id="btn-M" onclick="setGender('M')">Mulher</button>
            </div>
            
            <input type="text" id="username" placeholder="Seu nome...">
            <input type="text" id="partnername" placeholder="Nome do seu par..." style="display: none;">
            
            <button onclick="joinGame()" style="margin-top: 20px; background: linear-gradient(90deg, #ff2a6d, #9b00e8)">Entrar na Sala</button>
        </div>

        <div id="lobby-screen" style="display: none;">
            <p style="color: #ffb7b2;">Aguardando os dois confirmarem prontidão:</p>
            <div class="status-box" id="lobby-status-container"></div>
            <button id="ready-btn" onclick="setReady()" style="background: linear-gradient(90deg, #27ae60, #2ecc71)">Marcar como PRONTO ✓</button>
        </div>

        <div id="game-screen" style="display: none;">
            <div class="score-indicator" id="live-score-board">📊 Placar: Carregando pontos...</div>
            <div class="turn-indicator" id="turn-text">Carregando...</div>
            
            <div id="category-selection-screen" style="display: none;">
                <p id="action-instruction" style="color: #ccc; font-size: 16px; margin-top:20px;"></p>
                <div class="action-grid">
                    <button class="btn-f1" onclick="draw('fase1')">🧊 Escolher: Aquecimento</button>
                    <button class="btn-f2" onclick="draw('fase2')">🔥 Escolher: Preliminar</button>
                    <button class="btn-f3" onclick="draw('fase3')">👅 Escolher: O Ato</button>
                    <button class="btn-dice" onclick="rollDice()">🎲 ROLAR DADOS ERÓTICOS</button>
                </div>
                <button class="btn-abort" id="end-game-btn" onclick="endGame()">🏁 FINALIZAR JOGO E VER VENCEDOR</button>
            </div>

            <div id="card-view-screen" style="display: none;">
                <div class="card-box" id="card-display">
                    <div class="card-type" id="card-title">DESAFIO</div>
                    <div class="card-text" id="card-text">Carregando carta...</div>
                </div>

                <div id="timer-container">
                    <div style="font-size:11px; text-transform:uppercase; color:#aaa; letter-spacing:1px; margin-bottom:3px;">⏱️ Tempo Restante</div>
                    <div id="timer-display">00:00</div>
                    <button id="trigger-timer-btn" class="timer-btn" onclick="startCountdownFromServer()">Iniciar Contagem Regressiva ▶</button>
                </div>

                <div id="finish-turn-controls" style="margin-top: 20px;">
                    <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
                        <button class="btn-success" id="btn-exec" onclick="finishTurn(true)">Executada ✓</button>
                        <button class="btn-danger" id="btn-noexec" onclick="finishTurn(false)">Não Executada ✗</button>
                    </div>
                </div>
            </div>

            <!-- ⚙️ BOTÃO E BLOCO DO EDITOR DE CARTAS DE VOLTA -->
            <button onclick="toggleDeckEditor()" style="background: #111; border: 1px dashed #555; margin-top: 40px; font-size: 13px; color: #aaa;">⚙️ Customizar Cartas do Seu Par</button>

            <div id="deck-editor">
                <h3 style="margin-top:0; color:#ff2a6d; font-size: 16px;" id="editor-header">Cartas Secretas</h3>
                <div class="add-box">
                    <select id="new-card-fase" style="width:130px; margin:0; padding:10px; font-size: 12px;">
                        <option value="fase1">Aquecimento</option>
                        <option value="fase2">Preliminar</option>
                        <option value="fase3">O Ato</option>
                    </select>
                    <input type="text" id="new-card-text" placeholder="Escreva o desafio secreto para o par...">
                    <button onclick="addCard()">+</button>
                </div>

                <div class="deck-title">Fase 1: Aquecimento</div><div id="list-fase1"></div>
                <div class="deck-title">Fase 2: Preliminar</div><div id="list-fase2"></div>
                <div class="deck-title">Fase 3: O Ato</div><div id="list-fase3"></div>

                <h3 style="margin-top:30px; color:#ff2a6d; font-size: 16px; border-top:1px solid #444; padding-top:15px;">🎲 Customizar Dados Eróticos</h3>
                <div class="add-box">
                    <select id="new-dice-target" style="width:130px; margin:0; padding:10px; font-size: 12px;">
                        <option value="acoes">Ação</option>
                        <option value="corpo">Parte do Corpo</option>
                    </select>
                    <input type="text" id="new-dice-text" placeholder="Adicionar ao dado...">
                    <button onclick="addDiceItem()">+</button>
                </div>

                <div class="deck-title" style="color: #fe8c00;">Ações do Dado</div><div id="list-dice-acoes"></div>
                <div class="deck-title" style="color: #fe8c00;">Partes do Corpo</div><div id="list-dice-corpo"></div>
            </div>
        </div>
    </div>

    <script>
        const socket = io({
            transports: ['websocket', 'polling'],
            upgrade: true,
            secure: true
        });

        let myName = "";
        let selectedGender = "";
        let selectedMode = "separated"; 
        let countdownInterval = null;
        let currentCardDuration = 0;
        let isAnimating = false;
        let pendingState = null;
        let editorOpen = false;

        function setMode(mode) {
            selectedMode = mode;
            document.getElementById('mode-separated').classList.remove('active');
            document.getElementById('mode-single').classList.remove('active');
            document.getElementById(`mode-${mode}`).classList.add('active');
            document.getElementById('partnername').style.display = (mode === 'single') ? 'block' : 'none';
        }

        function setGender(gender) {
            selectedGender = gender;
            document.getElementById('btn-H').classList.remove('active');
            document.getElementById('btn-M').classList.remove('active');
            document.getElementById(`btn-${gender}`).classList.add('active');
        }

        function joinGame() {
            myName = document.getElementById('username').value.trim();
            let partnerName = document.getElementById('partnername').value.trim();
            if (!myName || !selectedGender) { alert("Escolha o nome e o gênero!"); return; }
            if (selectedMode === 'single' && !partnerName) { alert("Digite o nome do seu par!"); return; }
            socket.emit('join_game', { name: myName, gender: selectedGender, mode: selectedMode, partner_name: partnerName });
            document.getElementById('login-screen').style.display = 'none';
        }

        function setReady() { socket.emit('player_ready'); }
        function draw(fase) { socket.emit('draw_card', { fase: fase }); }
        function rollDice() { socket.emit('roll_dice'); }
        function finishTurn(executed) { socket.emit('next_turn', { executed: executed }); }
        function endGame() { if(confirm("Deseja mesmo finalizar o jogo e coroar o vencedor da noite?")) socket.emit('end_game'); }

        function toggleDeckEditor() {
            editorOpen = !editorOpen;
            document.getElementById('deck-editor').style.display = editorOpen ? 'block' : 'none';
            if(editorOpen) socket.emit('request_deck');
        }

        function addCard() {
            const fase = document.getElementById('new-card-fase').value;
            const text = document.getElementById('new-card-text').value.trim();
            if(!text) return;
            socket.emit('add_card', { fase: fase, text: text });
            document.getElementById('new-card-text').value = "";
        }

        function deleteCard(fase, index) {
            if(confirm("Remover esse desafio?")) socket.emit('delete_card', { fase: fase, index: index });
        }

        function addDiceItem() {
            const target = document.getElementById('new-dice-target').value;
            const text = document.getElementById('new-dice-text').value.trim();
            if(!text) return;
            socket.emit('add_dice_item', { target: target, text: text });
            document.getElementById('new-dice-text').value = "";
        }

        function deleteDiceItem(target, index) {
            if(confirm("Remover item do dado?")) socket.emit('delete_dice_item', { target: target, index: index });
        }

        function startCountdownFromServer() {
            if (currentCardDuration > 0) socket.emit('start_synced_timer', { duration: currentCardDuration });
        }

        socket.on('start_roulette_animation', function(data) {
            isAnimating = true; pendingState = null;
            document.getElementById('lobby-screen').style.display = 'none';
            
            const titleElem = document.getElementById('roulette-title');
            const subElem = document.getElementById('roulette-subtitle');
            
            if (data.is_double) {
                titleElem.innerText = "🚀 BÔNUS: TURNO DUPLO!";
                titleElem.style.color = "#00c6ff";
                subElem.innerText = `${data.winner_name} ganhou o direito de comandar DUAS rodadas seguidas!`;
            } else {
                titleElem.innerText = "GIRANDO A GARRAFA...";
                titleElem.style.color = "#ff2a6d";
                subElem.innerText = `Sorteando quem comandará a próxima rodada!`;
            }

            document.getElementById('roulette-overlay').style.display = 'flex';
            document.getElementById('game-screen').style.display = 'block';
            document.getElementById('category-selection-screen').style.display = 'none';
            document.getElementById('card-view-screen').style.display = 'none';
            document.getElementById('turn-text').innerText = `🔥 GARRAFA GIROU!`;

            setTimeout(() => {
                document.getElementById('roulette-overlay').style.display = 'none';
                isAnimating = false;
                if (pendingState) { renderGameState(pendingState); pendingState = null; }
            }, 3000);
        });

        socket.on('trigger_visual_timer', function(data) {
            clearInterval(countdownInterval);
            document.getElementById('trigger-timer-btn').style.display = 'none';
            let timeLeft = data.duration;
            countdownInterval = setInterval(() => {
                if (timeLeft <= 0) { clearInterval(countdownInterval); document.getElementById('timer-display').innerText = "FIM DO TEMPO! 🔥"; return; }
                timeLeft--;
                let mins = Math.floor(timeLeft / 60); let secs = timeLeft % 60;
                document.getElementById('timer-display').innerText = `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
            }, 1000);
        });

        socket.on('load_deck', function(data) {
            document.getElementById('editor-header').innerText = `✏️ Desafios Secretos que você envia para: ${data.target_label}`;
            ['fase1', 'fase2', 'fase3'].forEach(f => {
                const container = document.getElementById(`list-${f}`);
                container.innerHTML = "";
                data.deck[f].forEach((text, index) => {
                    container.innerHTML += `<div class="card-item"><span>${text}</span><button class="del-btn" onclick="deleteCard('${f}', ${index})">X</button></div>`;
                });
            });
            const contAcoes = document.getElementById('list-dice-acoes');
            contAcoes.innerHTML = "";
            data.dice.acoes.forEach((text, index) => {
                contAcoes.innerHTML += `<div class="card-item"><span>${text}</span><button class="del-btn" onclick="deleteDiceItem('acoes', ${index})">X</button></div>`;
            });
            
            const contCorpo = document.getElementById('list-dice-corpo');
            contCorpo.innerHTML = "";
            data.dice.corpo.A.forEach((text, index) => {
                contCorpo.innerHTML += `<div class="card-item"><span>${text}</span><button class="del-btn" onclick="deleteDiceItem('corpo', ${index})">X</button></div>`;
            });
        });

        socket.on('game_update', function(state) {
            if (isAnimating) { pendingState = state; return; }
            renderGameState(state);
        });

        function renderGameState(state) {
            document.getElementById('live-score-board').innerText = state.score_board;

            const lobbyStatus = document.getElementById('lobby-status-container');
            if (lobbyStatus && state.players_status) {
                lobbyStatus.innerHTML = "";
                state.players_status.forEach(statusText => {
                    lobbyStatus.innerHTML += `<div class='status-item'>${statusText}</div>`;
                });
            }

            const readyBtn = document.getElementById('ready-btn');
            if (readyBtn) {
                if (state.am_i_ready) {
                    readyBtn.disabled = true;
                    readyBtn.innerText = "Aguardando seu par... ✓";
                } else {
                    readyBtn.disabled = false;
                    readyBtn.innerText = "Marcar como PRONTO ✓";
                }
            }

            if (state.game_started) {
                document.getElementById('lobby-screen').style.display = 'none';
                document.getElementById('game-screen').style.display = 'block';

                const body = document.body;
                const box = document.getElementById('card-display');
                
                if (state.card && state.card.fase_key) {
                    let f = state.card.fase_key;
                    if (f === 'fase1') {
                        body.style.backgroundColor = "#120216"; 
                        box.style.background = "linear-gradient(135deg, #1c0224 0%, #3a034a 100%)";
                        box.style.borderColor = "#00c6ff";
                    } else if (f === 'fase2') {
                        body.style.backgroundColor = "#1b0502"; 
                        box.style.background = "linear-gradient(135deg, #2b0803 0%, #5c1105 100%)";
                        box.style.borderColor = "#fe8c00";
                    } else if (f === 'fase3' || f === 'dice') {
                        body.style.backgroundColor = "#1c010a"; 
                        box.style.background = "linear-gradient(135deg, #2d0211 0%, #610324 100%)";
                        box.style.borderColor = "#ff2a6d";
                    } else if (f === 'game_over') {
                        body.style.backgroundColor = "#1a1403"; 
                        box.style.background = "linear-gradient(135deg, #2a1f05 0%, #543f0c 100%)";
                        box.style.borderColor = "#d4af37";
                    }
                } else {
                    body.style.backgroundColor = "#0d0105";
                }

                let sufixo_turno = state.is_double_active ? " [⚡ TURNO DUPLO]" : "";

                if (state.card && state.card.text) {
                    document.getElementById('category-selection-screen').style.display = 'none';
                    document.getElementById('card-view-screen').style.display = 'block';
                    
                    document.getElementById('card-title').innerText = state.card.fase_key === 'game_over' ? state.card.type : `${state.card.type} (+${state.card.points} PTS)`;
                    document.getElementById('card-text').innerText = state.card.text;

                    if (state.card.duration && state.card.duration > 0) {
                        currentCardDuration = state.card.duration;
                        document.getElementById('timer-container').style.display = 'block';
                        let startMins = Math.floor(currentCardDuration / 60); let startSecs = currentCardDuration % 60;
                        document.getElementById('timer-display').innerText = `${startMins.toString().padStart(2, '0')}:${startSecs.toString().padStart(2, '0')}`;
                        document.getElementById('trigger-timer-btn').style.display = (state.mode === 'single' || state.is_my_turn) ? 'inline-block' : 'none';
                    } else {
                        clearInterval(countdownInterval);
                        document.getElementById('timer-container').style.display = 'none';
                        currentCardDuration = 0;
                    }

                    if (state.game_over) {
                        document.getElementById('finish-turn-controls').style.display = 'none';
                        document.getElementById('turn-text').innerText = "🏁 PARTIDA ENCERRADA";
                    } else {
                        document.getElementById('finish-turn-controls').style.display = (state.mode === 'single' || state.is_my_turn) ? 'block' : 'none';
                        if (state.mode === 'separated') {
                            document.getElementById('turn-text').innerText = state.is_my_turn ? `👉 SUA VEZ DE MANDAR!${sufixo_turno}` : `⏳ VEZ DE: ${state.current_player_name}`;
                        } else {
                            document.getElementById('turn-text').innerText = `👉 VEZ DE: ${state.current_player_name}${sufixo_turno}`;
                        }
                    }
                } else {
                    document.getElementById('card-view-screen').style.display = 'none';
                    document.getElementById('category-selection-screen').style.display = 'block';
                    clearInterval(countdownInterval);

                    if (state.mode === 'single') {
                        document.getElementById('turn-text').innerText = `👉 VEZ DE: ${state.current_player_name}${sufixo_turno}`;
                        document.getElementById('action-instruction').innerText = `Passe o celular para ${state.current_player_name} escolher a categoria do desafio:`;
                    } else {
                        if (state.is_my_turn) {
                            document.getElementById('turn-text').innerText = `👉 SUA VEZ DE MANDAR!${sufixo_turno}`;
                            document.getElementById('action-instruction').innerText = `Selecione a categoria para ditar o próximo desafio para seu par:`;
                            document.getElementById('end-game-btn').style.display = 'block';
                        } else {
                            document.getElementById('turn-text').innerText = `⏳ VEZ DE: ${state.current_player_name}`;
                            document.getElementById('action-instruction').innerText = `${state.current_player_name} está escolhendo o seu destino...`;
                            document.getElementById('end-game-btn').style.display = 'none';
                        }
                    }
                }
                if(editorOpen) socket.emit('request_deck');
            } else {
                if (document.getElementById('login-screen').style.display === 'none' && !state.am_i_ready) {
                    document.getElementById('game-screen').style.display = 'none';
                    document.getElementById('lobby-screen').style.display = 'block';
                }
            }
        }
        socket.on('error', function(data) { alert(data.msg); });
    </script>
</body>
</html>
