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
        input, button, select, textarea {
            width: 100%; padding: 14px; margin: 10px 0; border-radius: 8px; border: none; font-size: 16px; box-sizing: border-box;
        }
        input, select, textarea { background: #20040d; color: white; border: 1px solid #ff2a6d; }
        textarea { resize: vertical; min-height: 80px; font-family: inherit; }
        button { background: #ff2a6d; color: white; font-weight: bold; cursor: pointer; touch-action: manipulation; }
        button:disabled { background: #222 !important; color: #555 !important; border: 1px solid #333 !important; cursor: not-allowed; opacity: 0.6; }
        
        .dice-panel {
            background: #1a0210; border: 2px dashed #8a2387; border-radius: 12px; padding: 15px; margin-bottom: 20px;
        }
        
        .instruction-box {
            background: #160209; border: 1px solid #ff2a6d; border-radius: 12px; padding: 20px; text-align: left; margin: 20px 0;
        }
        .instruction-box h3 { color: #ff2a6d; margin-top: 0; font-size: 18px; text-transform: uppercase; border-bottom: 1px solid #3d0519; padding-bottom: 8px;}
        .instruction-box ul { padding-left: 20px; margin: 10px 0; color: #ffe6ee; font-size: 15px; line-height: 1.6; }
        
        .card-box {
            background: linear-gradient(135deg, #1d020a 0%, #3d0517 100%);
            border: 2px solid #ff2a6d; border-radius: 12px; padding: 25px; margin: 20px 0; min-height: 150px;
            display: flex; flex-direction: column; justify-content: center; box-shadow: 0 0 15px rgba(255, 42, 109, 0.25);
            transition: all 0.5s ease;
        }
        .card-type { font-weight: bold; color: #ff2a6d; letter-spacing: 2px; margin-bottom: 15px; font-size: 18px; text-transform: uppercase;}
        .card-text { font-size: 18px; line-height: 1.5; color: #ffe6ee; white-space: pre-line; word-wrap: break-word;}

        .phase-block {
            background: #160209; border: 1px solid #3d0519; border-radius: 10px; padding: 12px; margin: 15px 0; text-align: left;
        }
        .phase-title { font-weight: bold; color: #ffb7b2; font-size: 14px; margin-bottom: 8px; display: flex; justify-content: space-between; }
        
        .vod-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
        .btn-v { background: linear-gradient(90deg, #2c3e50, #3498db); font-size: 14px; padding: 10px; margin: 0;}
        .btn-d { background: linear-gradient(90deg, #d35400, #e67e22); font-size: 14px; padding: 10px; margin: 0;}
        
        .btn-dice { background: linear-gradient(90deg, #8a2387, #e94057); margin: 0;}
        .btn-success { background: linear-gradient(90deg, #27ae60, #2ecc71); font-size: 18px; }
        .btn-danger { background: linear-gradient(90deg, #c0392b, #e74c3c); font-size: 18px; }
        .btn-abort { background: #111; border: 1px solid #ff2a6d; font-size: 14px; margin-top: 25px; color: #ff2a6d; }
        .btn-edit { background: #1f030e; border: 1px solid #ff2a6d; color: #ff2a6d; font-size: 14px; padding: 12px; margin-top: 15px; border-radius: 8px;}

        .editor-container {
            background: #130107; border: 2px solid #9b00e8; border-radius: 12px; padding: 20px; text-align: left; margin: 20px 0;
        }
        .editor-header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #3d0519; padding-bottom: 10px; margin-bottom: 15px; }
        .editor-title { font-weight: bold; color: #9b00e8; text-transform: uppercase; font-size: 16px; margin: 0;}
        .card-list-item { background: #20040d; padding: 10px; border-radius: 6px; margin: 8px 0; font-size: 13px; display: flex; flex-direction: column; gap: 8px; border-left: 3px solid #ff2a6d; }
        .card-list-meta { display: flex; justify-content: space-between; align-items: center; font-size: 11px; width: 100%; border-top: 1px solid #3d0519; padding-top: 5px; margin-top: 2px;}
        .tag-gender { font-weight: bold; padding: 2px 6px; border-radius: 4px; }
        .tag-H { background: #2c3e50; color: #3498db; }
        .tag-M { background: #3d0517; color: #ff2a6d; }
        .tag-A { background: #1a1a1a; color: #aaa; }
        .btn-delete-card { background: #c0392b; color: white; width: auto; padding: 4px 8px; margin: 0; font-size: 11px; border-radius: 4px; }

        .turn-indicator { font-size: 18px; margin: 15px 0; color: #ffb7b2; font-weight: bold; text-transform: uppercase; background: #1f030e; padding: 10px; border-radius: 8px; border: 1px solid #3d0519; }
        .score-indicator { font-size: 14px; margin: 15px 0; color: #fff; font-weight: bold; background: #260513; padding: 10px; border-radius: 8px; border: 1px solid #ff2a6d; }
        
        .mode-selector, .gender-selector { display: flex; gap: 10px; margin: 10px 0; }
        .selector-btn { background: #222; flex: 1; border: 1px solid #555; color: white; font-weight: normal; cursor: pointer; }
        .selector-btn.active { background: #ff2a6d; border-color: #ff2a6d; font-weight: bold; }
        .status-box { background: #1c0510; border: 1px dashed #ff2a6d; border-radius: 8px; padding: 15px; text-align: left; margin: 15px 0; font-size: 14px;}
        
        #timer-container { display: none; margin: 15px 0; background: #1a0209; border-radius: 8px; padding: 10px; border: 1px solid #ff2a6d;}
        #timer-display { font-size: 32px; font-weight: bold; color: #ff2a6d; font-family: monospace; }
        .timer-btn { background: #27ae60; margin-top: 5px; font-size: 14px; padding: 8px; }
        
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
        <h2 id="roulette-title" style="color:#ff2a6d;">GIRANDO A GARRAFA...</h2>
        <p id="roulette-subtitle" style="color:#aaa;">Sorteando o comandante do turno!</p>
    </div>

    <div class="container">
        <h1 style="color: #ff2a6d; text-shadow: 0 0 10px rgba(255,42,109,0.4);">🔥 Conexão Íntima</h1>
        
        <div id="login-screen">
            <div class="mode-selector">
                <button type="button" class="selector-btn active" id="mode-separated" onclick="setMode('separated')">📱 2 Celulares</button>
                <button type="button" class="selector-btn" id="mode-single" onclick="setMode('single')">📺 1 Celular Só</button>
            </div>
            <div class="gender-selector">
                <button type="button" class="selector-btn" id="btn-H" onclick="setGender('H')">Homem</button>
                <button type="button" class="selector-btn" id="btn-M" onclick="setGender('M')">Mulher</button>
            </div>
            
            <input type="text" id="username" placeholder="">
            <input type="text" id="partnername" placeholder="" style="display: none;">

            <label style="font-size: 11px; color:#aaa; display:block; text-align:left; margin: 15px 0 2px 0; text-transform: uppercase; font-weight: bold;">Selecione o Jogo da Noite:</label>
            <select id="game-type" onchange="toggleGameSetup()">
                <option value="cards">📄 Baralho de Cartas (Verdade/Desafio)</option>
                <option value="dice">🎲 Dados Eróticos</option>
                <option value="time">⏱️ Contra o Relógio (Resistência)</option>
                <option value="never">🥂 Eu Nunca Picante (Bebidas)</option>
            </select>

            <div id="dice-category-setup" style="display: none;">
                <label style="font-size: 11px; color:#aaa; display:block; text-align:left; margin: 10px 0 2px 0; text-transform: uppercase; font-weight: bold;">Categoria do Dado:</label>
                <select id="dice-category">
                    <option value="all">🔀 Misturar Todos (Aleatório)</option>
                    <option value="acao_corpo">🎯 Ação & Corpo</option>
                    <option value="posicao_local">📍 Posição & Local</option>
                    <option value="brinquedos_acessorios">🧸 Brinquedos & Acessórios</option>
                    <option value="clima_intensidade">⚠️ Clima & Restrições</option>
                </select>
            </div>

            <button onclick="showInstructions()" style="margin-top: 20px; background: linear-gradient(90deg, #ff2a6d, #9b00e8)">Avançar ➡️</button>
        </div>

        <div id="instruction-screen" style="display: none;">
            <div class="instruction-box">
                <h3>🎒 PREPARAÇÃO DO AMBIENTE</h3>
                <ul>
                    <li>Deixe o <strong>vinho 🍷 ou bebida forte 🥃</strong> servida.</li>
                    <li>Coloque o estoque de <strong>brinquedos e géis/óleos 🧴</strong> ao alcance das mãos.</li>
                    <li>Deixe o quarto com uma iluminação bem baixa e aconchegante. 💡</li>
                </ul>

                <h3>👙 REGRAS DE VESTUÁRIO</h3>
                <ul>
                    <li><strong>Se vistam um para o outro:</strong> Escolham uma produção do jeito que acham que o parceiro gostaria de ver. ✨</li>
                    <li><strong>Liberdade total:</strong> O estilo é livre, mas se quiserem abusar de peças provocantes e ousar no visual, está liberado! 😈🔞</li>
                </ul>

                <h3>🎲 DINÂMICA DO JOGO</h3>
                <ul>
                    <li>O jogo é em turnos. No modo cartas, cada fase exige no mínimo <strong>5 rodadas cumpridas</strong> para liberar a próxima.</li>
                    <li>Se "Pular" uma rodada, um <strong>Castigo 🛑</strong> aleatório será aplicado!</li>
                </ul>
            </div>
            <button onclick="joinGame()" style="background: linear-gradient(90deg, #27ae60, #2ecc71); font-weight: bold; font-size: 18px;">TUDO PRONTO, ENTRAR! 🚀</button>
        </div>

        <div id="lobby-screen" style="display: none;">
            <p style="color: #ffb7b2;">Aguardando prontidão do casal:</p>
            <div class="status-box" id="lobby-status-container"></div>
            <button id="ready-btn" onclick="setReady()" style="background: linear-gradient(90deg, #27ae60, #2ecc71)">Estou Pronto ✓</button>
        </div>

        <div id="game-screen" style="display: none;">
            <div class="score-indicator" id="live-score-board">📊 Carregando placar...</div>
            <div class="turn-indicator" id="turn-text">Carregando...</div>

            <div id="category-selection-screen" style="display: none;">
                <p id="action-instruction" style="color: #ccc; font-size: 15px;"></p>
                
                <div id="deck-selectors-panel">
                    <div class="phase-block">
                        <div class="phase-title">
                            <span>🧊 FASE 1: AQUECIMENTO</span>
                            <span id="label-f1-count">Seu progresso: 0/5</span>
                        </div>
                        <div class="vod-grid">
                            <button class="btn-v" id="btn-f1-v" onclick="draw('fase1', 'verdade')">🤔 Verdade</button>
                            <button class="btn-d" id="btn-f1-d" onclick="draw('fase1', 'desafio')">😈 Desafio</button>
                        </div>
                    </div>

                    <div class="phase-block">
                        <div class="phase-title">
                            <span>🔥 FASE 2: PRELIMINAR</span>
                            <span id="label-f2-count">Bloqueado</span>
                        </div>
                        <div class="vod-grid">
                            <button class="btn-v" id="btn-f2-v" onclick="draw('fase2', 'verdade')" disabled>🤔 Verdade</button>
                            <button class="btn-d" id="btn-f2-d" onclick="draw('fase2', 'desafio')" disabled>😈 Desafio</button>
                        </div>
                    </div>

                    <div class="phase-block">
                        <div class="phase-title">
                            <span>👅 FASE 3: O ATO</span>
                            <span id="label-f3-count">Bloqueado</span>
                        </div>
                        <div class="vod-grid">
                            <button class="btn-v" id="btn-f3-v" onclick="draw('fase3', 'verdade')" disabled>🤔 Verdade</button>
                            <button class="btn-d" id="btn-f3-d" onclick="draw('fase3', 'desafio')" disabled>😈 Desafio</button>
                        </div>
                    </div>
                </div>

                <div id="controls-dice" style="display: none; margin: 20px 0;">
                    <button class="btn-dice" onclick="rollDice()" style="padding: 18px; font-size: 18px;">🎲 ROLAR DADOS ERÓTICOS</button>
                </div>
                <div id="controls-time" style="display: none; margin: 20px 0;">
                    <button class="btn-dice" onclick="drawTime()" style="background: linear-gradient(90deg, #d35400, #e67e22); padding: 18px; font-size: 18px;">⏱️ SORTEAR DESAFIO DE RESISTÊNCIA</button>
                </div>
                <div id="controls-never" style="display: none; margin: 20px 0;">
                    <button class="btn-dice" onclick="drawNever()" style="background: linear-gradient(90deg, #2c3e50, #3498db); padding: 18px; font-size: 18px;">🥂 SORTEAR "EU NUNCA" PICANTE</button>
                </div>

                <button class="btn-edit" id="btn-open-editor" onclick="openCardEditor()">📝 GERENCIAR BARALHO / CARTAS</button>
                <button class="btn-abort" id="end-game-btn" onclick="endGame()">🏁 FINALIZAR PARTIDA</button>
            </div>

            <div id="card-editor-screen" class="editor-container" style="display: none;">
                <div class="editor-header">
                    <h4 class="editor-title">🛠️ Editor de Baralho</h4>
                    <button onclick="closeCardEditor()" style="width:auto; padding:5px 10px; margin:0; background:#333; font-size:12px;">Voltar ↩</button>
                </div>
                <div id="editor-identity-panel" style="margin-bottom:15px; display:none;">
                    <label style="font-size:11px; color:#aaa; display:block; margin-bottom:5px;">Quem está inserindo cartas agora?</label>
                    <div style="display:flex; gap:10px;">
                        <button type="button" class="selector-btn" id="editor-user-H" onclick="changeSingleEditorView('H')">Homem 🧠</button>
                        <button type="button" class="selector-btn" id="editor-user-M" onclick="changeSingleEditorView('M')">Mulher 👑</button>
                    </div>
                </div>
                <label style="font-size:11px; color:#aaa;">Filtro de Visualização:</label>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:5px; margin-bottom:12px;">
                    <select id="editor-phase" onchange="refreshEditorList()">
                        <option value="fase1">Fase 1 (Aquecimento)</option>
                        <option value="fase2">Fase 2 (Preliminar)</option>
                        <option value="fase3">Fase 3 (O Ato)</option>
                    </select>
                    <select id="editor-type" onchange="refreshEditorList()">
                        <option value="verdade">Verdades</option>
                        <option value="desafio">Desafios</option>
                    </select>
                </div>
                <div style="background:#1a0209; padding:12px; border-radius:6px; margin-bottom:15px; border:1px dashed #ff2a6d;">
                    <div style="font-size:12px; font-weight:bold; color:#ff2a6d; margin-bottom:5px;">+ ADICIONAR NOVA CARTA:</div>
                    <label style="font-size:11px; color:#bbb;">Quem deve executar esse desafio/responder?</label>
                    <select id="new-card-executor" style="padding: 10px; margin: 5px 0 10px 0;"></select>
                    <textarea id="new-card-text" placeholder=""></textarea>
                    <button onclick="addNewCardToArray()" style="background:linear-gradient(90deg, #9b00e8, #ff2a6d); margin-top:5px; padding:10px;">Salvar Carta</button>
                </div>
                <div style="font-size:12px; font-weight:bold; color:#aaa; margin-bottom:5px;">Cartas Visíveis:</div>
                <div id="editor-cards-list" style="max-height:220px; overflow-y:auto; border:1px solid #3d0519; padding:5px; background:#0d0105; border-radius:6px;"></div>
            </div>

            <div id="card-view-screen" style="display: none;">
                <div class="card-box" id="card-display">
                    <div class="card-type" id="card-title">DESAFIO</div>
                    <div class="card-text" id="card-text">Carregando...</div>
                </div>
                <div id="timer-container">
                    <div id="timer-display">00:00</div>
                    <button id="trigger-timer-btn" class="timer-btn" onclick="startCountdownFromServer()">Iniciar Cronômetro ▶</button>
                </div>
                <div id="finish-turn-controls" style="margin-top: 20px;">
                    <div id="control-buttons-layout">
                        <button class="btn-success" id="btn-exec" onclick="finishTurn(true)">Cumprido ✓</button>
                        <button class="btn-danger" id="btn-noexec" onclick="triggerPunishment()">Pular Rodada (Castigo 🛑)</button>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const socket = io({ transports: ['websocket', 'polling'], upgrade: true, secure: true });

        let myName = "", selectedGender = "", selectedMode = "separated"; 
        let countdownInterval = null, currentCardDuration = 0, isAnimating = false, pendingState = null;
        let serverCardsBackup = {}; 
        let currentSingleEditorActive = "H"; 

        function setMode(mode) {
            selectedMode = mode;
            document.getElementById('mode-separated').classList.remove('active');
            document.getElementById('mode-single').classList.remove('active');
            document.getElementById(`mode-${mode}`).classList.add('active');
            
            const pField = document.getElementById('partnername');
            if(pField) {
                pField.style.display = (mode === 'single') ? 'block' : 'none';
            }
        }

        function setGender(gender) {
            selectedGender = gender;
            document.getElementById('btn-H').classList.remove('active');
            document.getElementById('btn-M').classList.remove('active');
            const targetBtn = document.getElementById(`btn-${gender}`);
            if(targetBtn) {
                targetBtn.classList.add('active');
            }
        }

        function toggleGameSetup() {
            const type = document.getElementById("game-type").value;
            const setupBox = document.getElementById("dice-category-setup");
            if(setupBox) {
                setupBox.style.display = (type === "dice") ? "block" : "none";
            }
        }

        // 🔥 CORREÇÃO CRÍTICA: Removido os riscos de erro com campos vazios e reativado o clique do botão avançar!
        function showInstructions() {
            const uField = document.getElementById('username');
            myName = uField && uField.value ? uField.value.trim() : "";
            
            if (!myName) { alert("Por favor, digite o seu nome!"); return; }
            if (!selectedGender) { alert("Por favor, selecione nos botões acima se você é Homem ou Mulher!"); return; }
            
            document.getElementById('login-screen').style.display = 'none';
            document.getElementById('instruction-screen').style.display = 'block';
        }

        function joinGame() {
            const pField = document.getElementById('partnername');
            let partnerName = pField && pField.value ? pField.value.trim() : "";
            let gameType = document.getElementById('game-type').value;
            let diceCategory = document.getElementById('dice-category').value;
            
            document.getElementById('instruction-screen').style.display = 'none';
            
            socket.emit('join_game', { 
                name: myName, 
                gender: selectedGender, 
                mode: selectedMode, 
                partner_name: partnerName,
                game_type: gameType,
                dice_category: diceCategory
            });
        }

        function setReady() { socket.emit('player_ready'); }
        function draw(fase, tipo) { socket.emit('draw_card', { fase: fase, type: tipo }); }
        function rollDice() { socket.emit('roll_dice'); }
        function drawTime() { socket.emit('draw_time_challenge'); }
        function drawNever() { socket.emit('draw_never_question'); }
        function triggerPunishment() { socket.emit('trigger_punishment'); }
        function finishTurn(executed) { socket.emit('next_turn', { executed: executed }); }
        function endGame() { if(confirm("Deseja ver o resultado do jogo?")) socket.emit('end_game'); }

        function openCardEditor() {
            document.getElementById('category-selection-screen').style.display = 'none';
            document.getElementById('card-editor-screen').style.display = 'block';
            
            let dropdown = document.getElementById('new-card-executor');
            if (selectedMode === "single") {
                document.getElementById('editor-identity-panel').style.display = "block";
                changeSingleEditorView(currentSingleEditorActive);
            } else {
                document.getElementById('editor-identity-panel').style.display = "none";
                if (selectedGender === "H") {
                    dropdown.innerHTML = `
                        <option value="M">A Mulher executa</option>
                        <option value="A">Ambos podem executar</option>
                    `;
                } else {
                    dropdown.innerHTML = `
                        <option value="H">O Homem executa</option>
                        <option value="A">Ambos podem executar</option>
                    `;
                }
            }
            socket.emit('request_cards_dataset'); 
        }

        function changeSingleEditorView(gender) {
            currentSingleEditorActive = gender;
            document.getElementById('editor-user-H').classList.remove('active');
            document.getElementById('editor-user-M').classList.remove('active');
            document.getElementById(`editor-user-${gender}`).classList.add('active');

            let dropdown = document.getElementById('new-card-executor');
            if(gender === "H") {
                dropdown.innerHTML = `
                    <option value="M">A Mulher executa</option>
                    <option value="A">Ambos podem executar</option>
                `;
            } else {
                dropdown.innerHTML = `
                    <option value="H">O Homem executa</option>
                    <option value="A">Ambos podem executar</option>
                `;
            }
            refreshEditorList();
        }

        function closeCardEditor() {
            document.getElementById('card-editor-screen').style.display = 'none';
            document.getElementById('category-selection-screen').style.display = 'block';
        }

        socket.on('receive_cards_dataset', function(data) {
            serverCardsBackup = data.deck;
            refreshEditorList();
        });

        function refreshEditorList() {
            let phase = document.getElementById('editor-phase').value;
            let type = document.getElementById('editor-type').value;
            let listContainer = document.getElementById('editor-cards-list');
            listContainer.innerHTML = "";

            if (serverCardsBackup && serverCardsBackup[phase] && serverCardsBackup[phase][type]) {
                let poolH = serverCardsBackup[phase][type]["H"] || [];
                let poolM = serverCardsBackup[phase][type]["M"] || [];
                let poolA = serverCardsBackup[phase][type]["A"] || [];

                let viewerGender = (selectedMode === "single") ? currentSingleEditorActive : selectedGender;

                if (viewerGender === "H") {
                    poolM.forEach((txt, idx) => renderItemMarkup(listContainer, txt, "M", phase, type, idx));
                    poolA.forEach((txt, idx) => renderItemMarkup(listContainer, txt, "A", phase, type, idx));
                } else {
                    poolH.forEach((txt, idx) => renderItemMarkup(listContainer, txt, "H", phase, type, idx));
                    poolA.forEach((txt, idx) => renderItemMarkup(listContainer, txt, "A", phase, type, idx));
                }

                if(listContainer.innerHTML === "") {
                    listContainer.innerHTML = `<div style='color:#666; font-size:12px; padding:10px;'>Nenhuma carta cadastrada neste filtro.</div>`;
                }
            }
        }

        function renderItemMarkup(container, text, origin, phase, type, idx) {
            let label = origin === "H" ? "HOMEM" : (origin === "M" ? "MULHER" : "AMBOS");
            container.innerHTML += `
                <div class="card-list-item">
                    <span style="text-align:left; line-height:1.4;">${text}</span>
                    <div class="card-list-meta">
                        <span class="tag-gender tag-${origin}">[${label}]</span>
                        <button class="btn-delete-card" onclick="deleteCardFromServer('${phase}', '${type}', '${origin}', ${idx})">Excluir</button>
                    </div>
                </div>
            `;
        }

        function addNewCardToArray() {
            let txt = document.getElementById('new-card-text').value.trim();
            if(!txt) { alert("Escreva o texto!"); return; }
            let phase = document.getElementById('editor-phase').value;
            let type = document.getElementById('editor-type').value;
            let exec = document.getElementById('new-card-executor').value; 
            
            socket.emit('add_custom_card', { phase: phase, type: type, executor: exec, text: txt });
            document.getElementById('new-card-text').value = "";
        }

        function deleteCardFromServer(phase, type, origin, index) {
            if(confirm("Tem certeza que deseja apagar?")) {
                socket.emit('delete_custom_card', { phase: phase, type: type, origin: origin, index: index });
            }
        }

        function startCountdownFromServer() {
            if (currentCardDuration > 0) socket.emit('start_synced_timer', { duration: currentCardDuration });
        }

        socket.on('start_roulette_animation', function(data) {
            isAnimating = true; pendingState = null;
            document.getElementById('roulette-title').innerText = data.is_double ? "🚀 TURNO DUPLO!" : "GIRANDO A GARRAFA...";
            document.getElementById('roulette-overlay').style.display = 'flex';
            document.getElementById('category-selection-screen').style.display = 'none';
            document.getElementById('card-view-screen').style.display = 'none';

            setTimeout(() => {
                document.getElementById('roulette-overlay').style.display = 'none';
                isAnimating = false;
                if (pendingState) { renderGameState(pendingState); pendingState = null; }
            }, 2500);
        });

        socket.on('trigger_visual_timer', function(data) {
            clearInterval(countdownInterval);
            document.getElementById('trigger-timer-btn').style.display = 'none';
            let timeLeft = data.duration;
            const display = document.getElementById('timer-display');
            document.getElementById('timer-container').style.display = 'block';
            
            countdownInterval = setInterval(() => {
                if (timeLeft <= 0) { clearInterval(countdownInterval); display.innerText = "FIM DA RODADA! 🔥"; return; }
                timeLeft--;
                let mins = Math.floor(timeLeft / 60); let secs = timeLeft % 60;
                display.innerText = `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
            }, 1000);
        });

        socket.on('game_update', function(state) {
            if (isAnimating) { pendingState = state; return; }
            renderGameState(state);
        });

        function renderGameState(state) {
            document.getElementById('live-score-board').innerText = state.score_board;

            if (state.game_started) {
                document.getElementById('lobby-screen').style.display = 'none';
                document.getElementById('game-screen').style.display = 'block';

                let rounds = state.rounds_played;
                let activeGender = (state.mode === 'single') ? (state.current_player_name === state.score_board.split('|')[0].replace('📊','').split(':')[0].trim() ? 'H' : 'M') : selectedGender;
                
                let f1 = 0, f2 = 0;
                if(rounds){
                    let pKeys = Object.keys(rounds);
                    pKeys.forEach(k => {
                        if(state.mode === 'single'){
                           f1 = rounds[activeGender]["fase1"];
                           f2 = rounds[activeGender]["fase2"];
                        } else {
                           if(state.is_my_turn) {
                               f1 = rounds[k]["fase1"];
                               f2 = rounds[k]["fase2"];
                           }
                        }
                    });
                }

                document.getElementById('label-f1-count').innerText = `Seu progresso: ${f1}/5 cumpridas`;
                
                if(f1 >= 5) {
                    document.getElementById('label-f2-count').innerText = `Liberado ✓`;
                    document.getElementById('btn-f2-v').disabled = false;
                    document.getElementById('btn-f2-d').disabled = false;
                } else {
                    document.getElementById('label-f2-count').innerText = `Bloqueado (Falta ${5-f1} na F1)`;
                    document.getElementById('btn-f2-v').disabled = true;
                    document.getElementById('btn-f2-d').disabled = true;
                }

                if(f2 >= 5 && f1 >= 5) {
                    document.getElementById('label-f3-count').innerText = `Liberado ✓`;
                    document.getElementById('btn-f3-v').disabled = false;
                    document.getElementById('btn-f3-d').disabled = false;
                } else {
                    document.getElementById('label-f3-count').innerText = f1 < 5 ? `Bloqueado` : `Bloqueado (Falta ${5-f2} na F2)`;
                    document.getElementById('btn-f3-v').disabled = true;
                    document.getElementById('btn-f3-d').disabled = true;
                }

                document.getElementById("deck-selectors-panel").style.display = (state.game_type === "cards") ? "block" : "none";
                document.getElementById("controls-dice").style.display = (state.game_type === "dice") ? "block" : "none";
                document.getElementById("controls-time").style.display = (state.game_type === "time") ? "block" : "none";
                document.getElementById("controls-never").style.display = (state.game_type === "never") ? "block" : "none";
                
                document.getElementById("btn-open-editor").style.display = (state.game_type === "cards") ? "block" : "none";

                if (state.card && state.card.text) {
                    document.getElementById('category-selection-screen').style.display = 'none';
                    document.getElementById('card-editor-screen').style.display = 'none';
                    document.getElementById('card-view-screen').style.display = 'block';
                    
                    document.getElementById('card-title').innerText = state.card.type;
                    document.getElementById('card-text').innerText = state.card.text;

                    let layout = document.getElementById('control-buttons-layout');
                    if (state.card.fase_key === 'punishment') {
                        layout.innerHTML = `<button class="btn-danger" style="background: linear-gradient(90deg, #d35400, #e67e22);" onclick="finishTurn(false)">Castigo Pago ✓</button>`;
                    } else {
                        layout.innerHTML = `
                            <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
                                <button class="btn-success" id="btn-exec" onclick="finishTurn(true)">Cumprido ✓</button>
                                <button class="btn-danger" id="btn-noexec" onclick="triggerPunishment()">Pular Rodada (Castigo 🛑)</button>
                            </div>
                        `;
                    }

                    if (state.card.duration && state.card.duration > 0 && state.card.fase_key !== 'dice' && state.card.fase_key !== 'punishment') {
                        currentCardDuration = state.card.duration;
                        document.getElementById('timer-container').style.display = 'block';
                        document.getElementById('trigger-timer-btn').style.display = (state.mode === 'single' || state.is_my_turn) ? 'inline-block' : 'none';
                        let m = Math.floor(currentCardDuration / 60); let s = currentCardDuration % 60;
                        document.getElementById('timer-display').innerText = `${m.toString().padStart(2,'0')}:${s.toString().padStart(2,'0')}`;
                    } else {
                        clearInterval(countdownInterval);
                        document.getElementById('timer-container').style.display = 'none';
                    }

                    document.getElementById('finish-turn-controls').style.display = (state.mode === 'single' || state.is_my_turn) ? 'block' : 'none';
                    document.getElementById('turn-text').innerText = `👉 VEZ DE: ${state.current_player_name.toUpperCase()}`;
                } else {
                    if(document.getElementById('card-editor-screen').style.display !== 'block') {
                        document.getElementById('category-selection-screen').style.display = 'block';
                    }
                    document.getElementById('card-view-screen').style.display = 'none';
                    clearInterval(countdownInterval);

                    document.getElementById('turn-text').innerText = `👉 VEZ DE: ${state.current_player_name.toUpperCase()}`;
                    
                    if (state.is_my_turn || state.mode === 'single') {
                        document.getElementById('action-instruction').innerText = `Escolha sua dinâmica na fase liberada desejada:`;
                        document.getElementById('end-game-btn').style.display = 'block';
                    } else {
                        document.getElementById('action-instruction').innerText = `${state.current_player_name} está decidindo seu destino...`;
                        document.getElementById('end-game-btn').style.display = 'none';
                    }
                }
            } else {
                if (document.getElementById('login-screen').style.display === 'none' && document.getElementById('instruction-screen').style.display === 'none') {
                    document.getElementById('game-screen').style.display = 'none';
                    document.getElementById('lobby-screen').style.display = 'block';
                    
                    let container = document.getElementById('lobby-status-container');
                    if(container && state.players_status){
                        container.innerHTML = "";
                        state.players_status.forEach(t => container.innerHTML += `<div>${t}</div>`);
                    }
                    
                    let btn = document.getElementById('ready-btn');
                    if(state.am_i_ready) { btn.disabled = true; btn.innerText = "Aguardando par... ✓"; }
                }
            }
        }
        socket.on('error', function(data) { alert(data.msg); });
    </script>
</body>
</html>
