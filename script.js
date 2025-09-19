class DebugNatorWeb {
    constructor() {
        this.gameState = {
            score: 0,
            timeLeft: 60,
            hintsUsed: 0,
            maxHints: 3,
            glitches: [],
            selectedLanguage: null,
            playerName: '',
            gameRunning: false,
            gameTimer: null,
            moveCounter: 0
        };

        this.userSystem = {
            currentUser: null,
            users: this.loadUsers()
        };

        this.skins = {
            dev: ['🧑‍💻', '👨‍💻', '👩‍💻', '🤖', '👾'],
            glitch: ['🐛', '🦠', '💀', '👹', '🔥'],
            current: { dev: '🧑‍💻', glitch: '🐛' }
        };

        this.achievements = {
            'first_bug': { name: '🐛 Primeiro Bug', desc: 'Elimine seu primeiro bug', reward: 20, unlocked: false },
            'speed_demon': { name: '⚡ Demônio da Velocidade', desc: 'Elimine 5 bugs em menos de 30 segundos', reward: 50, unlocked: false },
            'hint_master': { name: '💡 Mestre das Dicas', desc: 'Complete um jogo sem usar dicas', reward: 30, unlocked: false },
            'multi_language': { name: '🌐 Poliglota', desc: 'Elimine bugs em todas as linguagens', reward: 100, unlocked: false },
            'coin_collector': { name: '💰 Colecionador', desc: 'Acumule 500 moedas', reward: 0, unlocked: false },
            'skin_collector': { name: '🎨 Fashionista', desc: 'Compre 5 skins diferentes', reward: 75, unlocked: false }
        };

        this.statistics = {
            totalBugsFixed: 0,
            totalGamesPlayed: 0,
            totalTimeSpent: 0,
            languageStats: { c: 0, python: 0, html: 0 },
            averageTime: 0,
            bestScore: 0,
            hintsUsed: 0
        };

        this.challenges = {
            'c': [
                {
                    wrong: 'printf("Hello World")',
                    correct: 'printf("Hello World");',
                    error: 'Falta ponto e vírgula',
                    explanation: 'Em C, toda instrução deve terminar com ponto e vírgula (;)',
                    hint: 'Toda linha de comando em C precisa de um caractere especial no final...'
                },
                {
                    wrong: 'if (x = 5)',
                    correct: 'if (x == 5)',
                    error: 'Usar == para comparação',
                    explanation: 'Em C, = é atribuição e == é comparação. Para condições, use sempre ==',
                    hint: 'Para comparar valores, você precisa de dois sinais de igual...'
                },
                {
                    wrong: 'for(i=0; i<10; i++)',
                    correct: 'for(int i=0; i<10; i++)',
                    error: 'Declarar variável i',
                    explanation: 'Em C, variáveis devem ser declaradas com seu tipo antes de serem usadas',
                    hint: 'A variável i precisa ser declarada com seu tipo...'
                },
                {
                    wrong: 'printf("Número: %d" x);',
                    correct: 'printf("Número: %d", x);',
                    error: 'Falta vírgula',
                    explanation: 'Printf precisa de vírgula entre formato e variável',
                    hint: 'Printf precisa separar seus argumentos...'
                }
            ],
            'python': [
                {
                    wrong: 'Print("Hello")',
                    correct: 'print("Hello")',
                    error: 'print com p minúsculo',
                    explanation: 'Python é case-sensitive. A função print() deve ser escrita em minúsculas',
                    hint: 'Python diferencia maiúsculas de minúsculas...'
                },
                {
                    wrong: 'if x = 5:',
                    correct: 'if x == 5:',
                    error: 'Usar == para comparação',
                    explanation: 'Em Python, = é atribuição e == é comparação',
                    hint: 'Para comparar valores em condições, use dois sinais de igual...'
                },
                {
                    wrong: 'for i in range(10)\n    print(i)',
                    correct: 'for i in range(10):\n    print(i)',
                    error: 'Falta dois pontos',
                    explanation: 'Estruturas de controle Python devem terminar com dois pontos (:)',
                    hint: 'Loops Python precisam de um caractere especial no final...'
                },
                {
                    wrong: 'lista.Append(4)',
                    correct: 'lista.append(4)',
                    error: 'append() com a minúsculo',
                    explanation: 'Métodos Python são case-sensitive, append() é minúsculo',
                    hint: 'Métodos de lista são minúsculos...'
                }
            ],
            'html': [
                {
                    wrong: '<h1>Título<h1>',
                    correct: '<h1>Título</h1>',
                    error: 'Tag de fechamento incorreta',
                    explanation: 'Tags HTML de fechamento devem ter uma barra (/) antes do nome da tag',
                    hint: 'Tags de fechamento precisam de uma barra antes do nome...'
                },
                {
                    wrong: '<img src="foto.jpg">',
                    correct: '<img src="foto.jpg" alt="descrição">',
                    error: 'Falta atributo alt',
                    explanation: 'Imagens devem ter o atributo alt para acessibilidade',
                    hint: 'Imagens precisam de um atributo para descrever seu conteúdo...'
                },
                {
                    wrong: '<div><p>Texto</div></p>',
                    correct: '<div><p>Texto</p></div>',
                    error: 'Tags aninhadas incorretamente',
                    explanation: 'Tags HTML devem ser fechadas na ordem inversa de abertura (LIFO)',
                    hint: 'A última tag aberta deve ser a primeira a ser fechada...'
                },
                {
                    wrong: '<div class=container>',
                    correct: '<div class="container">',
                    error: 'Aspas nos atributos',
                    explanation: 'Valores de atributos devem estar entre aspas',
                    hint: 'Valores de atributos precisam de aspas...'
                }
            ]
        };

        this.init();
    }

    loadUsers() {
        const stored = localStorage.getItem('debugnator-users');
        return stored ? JSON.parse(stored) : {};
    }

    saveUsers() {
        localStorage.setItem('debugnator-users', JSON.stringify(this.userSystem.users));
    }

    createUser(username, password) {
        if (this.userSystem.users[username]) {
            return { success: false, message: 'Usuário já existe!' };
        }
        
        this.userSystem.users[username] = {
            password: password,
            coins: 100, // Moedas iniciais
            totalScore: 0,
            gamesPlayed: 0,
            skins: { dev: [0], glitch: [0] }, // Skins desbloqueadas (índices)
            currentSkins: { dev: 0, glitch: 0 }
        };
        
        this.saveUsers();
        return { success: true, message: 'Usuário criado com sucesso!' };
    }

    loginUser(username, password) {
        const user = this.userSystem.users[username];
        if (!user || user.password !== password) {
            return { success: false, message: 'Usuário ou senha incorretos!' };
        }
        
        this.userSystem.currentUser = username;
        this.updateSkinsFromUser();
        return { success: true, message: 'Login realizado com sucesso!' };
    }

    updateSkinsFromUser() {
        if (!this.userSystem.currentUser) return;
        
        const user = this.userSystem.users[this.userSystem.currentUser];
        this.skins.current.dev = this.skins.dev[user.currentSkins.dev];
        this.skins.current.glitch = this.skins.glitch[user.currentSkins.glitch];
    }

    addCoins(amount) {
        if (!this.userSystem.currentUser) return;
        
        const user = this.userSystem.users[this.userSystem.currentUser];
        user.coins += amount;
        user.totalScore += this.gameState.score;
        user.gamesPlayed++;
        this.saveUsers();
    }

    buySkin(type, index) {
        if (!this.userSystem.currentUser) return { success: false, message: 'Faça login primeiro!' };
        
        const user = this.userSystem.users[this.userSystem.currentUser];
        const price = this.skinPrices[type][index];
        
        if (user.skins[type].includes(index)) {
            return { success: false, message: 'Skin já possui!' };
        }
        
        if (user.coins < price) {
            return { success: false, message: 'Moedas insuficientes!' };
        }
        
        user.coins -= price;
        user.skins[type].push(index);
        this.saveUsers();
        
        return { success: true, message: 'Skin comprada com sucesso!' };
    }

    setSkin(type, index) {
        if (!this.userSystem.currentUser) return;
        
        const user = this.userSystem.users[this.userSystem.currentUser];
        if (user.skins[type].includes(index)) {
            user.currentSkins[type] = index;
            this.skins.current[type] = this.skins[type][index];
            this.saveUsers();
        }
    }

    init() {
        this.setupEventListeners();
        this.loadLeaderboard();
        this.showScreen('login-screen');
    }

    setupEventListeners() {
        // Login e registro
        document.getElementById('login-btn').addEventListener('click', () => this.handleLogin());
        document.getElementById('register-btn').addEventListener('click', () => this.handleRegister());
        document.getElementById('guest-btn').addEventListener('click', () => this.playAsGuest());
        
        // Loja
        document.getElementById('shop-btn').addEventListener('click', () => this.showShop());
        document.getElementById('back-to-menu-shop').addEventListener('click', () => this.showScreen('start-screen'));
        document.getElementById('logout-btn').addEventListener('click', () => this.logout());

        // Seleção de linguagem
        document.querySelectorAll('.lang-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.selectLanguage(e.target.closest('.lang-btn')));
        });

        // Input do nome do jogador
        document.getElementById('player-name').addEventListener('input', (e) => {
            this.gameState.playerName = e.target.value.trim();
            document.getElementById('start-game').disabled = !this.gameState.playerName || !this.gameState.selectedLanguage;
        });

        // Botão iniciar jogo
        document.getElementById('start-game').addEventListener('click', () => this.startGame());

        // Controles do jogo
        document.getElementById('submit-code').addEventListener('click', () => this.submitCode());
        document.getElementById('code-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.submitCode();
        });
        document.getElementById('hint-btn').addEventListener('click', () => this.showHint());
        document.getElementById('skip-btn').addEventListener('click', () => this.skipGlitch());
        document.getElementById('quit-btn').addEventListener('click', () => this.endGame());

        // Botões de reinício
        document.getElementById('play-again').addEventListener('click', () => this.restartGame());
        document.getElementById('back-to-menu').addEventListener('click', () => this.backToMenu());
    }

    handleLogin() {
        const username = document.getElementById('login-username').value.trim();
        const password = document.getElementById('login-password').value.trim();
        
        if (!username || !password) {
            this.showMessage('❌ Preencha todos os campos!', 'error');
            return;
        }
        
        const result = this.loginUser(username, password);
        this.showMessage(result.message, result.success ? 'success' : 'error');
        
        if (result.success) {
            this.updateUserDisplay();
            this.showScreen('start-screen');
        }
    }

    handleRegister() {
        const username = document.getElementById('register-username').value.trim();
        const password = document.getElementById('register-password').value.trim();
        
        if (!username || !password) {
            this.showMessage('❌ Preencha todos os campos!', 'error');
            return;
        }
        
        if (username.length < 3) {
            this.showMessage('❌ Nome de usuário deve ter pelo menos 3 caracteres!', 'error');
            return;
        }
        
        const result = this.createUser(username, password);
        this.showMessage(result.message, result.success ? 'success' : 'error');
        
        if (result.success) {
            // Auto-login após registro
            this.loginUser(username, password);
            this.updateUserDisplay();
            this.showScreen('start-screen');
        }
    }

    playAsGuest() {
        this.userSystem.currentUser = null;
        this.updateUserDisplay();
        this.showScreen('start-screen');
    }

    updateUserDisplay() {
        const userDisplay = document.getElementById('user-display');
        const coinsDisplay = document.getElementById('coins-display');
        
        if (this.userSystem.currentUser) {
            const user = this.userSystem.users[this.userSystem.currentUser];
            userDisplay.textContent = `👤 ${this.userSystem.currentUser}`;
            coinsDisplay.textContent = `💰 ${user.coins}`;
            document.getElementById('shop-coins').textContent = `💰 ${user.coins} moedas`;
        } else {
            userDisplay.textContent = '🎮 Convidado';
            coinsDisplay.textContent = '💰 0';
        }
    }

    showShop() {
        if (!this.userSystem.currentUser) {
            this.showMessage('❌ Faça login para acessar a loja!', 'error');
            return;
        }
        
        this.updateUserDisplay();
        this.loadShopSkins();
        this.showScreen('shop-screen');
    }

    loadShopSkins() {
        const user = this.userSystem.users[this.userSystem.currentUser];
        
        // Carregar skins do dev
        const devSkinsContainer = document.getElementById('dev-skins');
        devSkinsContainer.innerHTML = '';
        
        this.skins.dev.forEach((emoji, index) => {
            const owned = user.skins.dev.includes(index);
            const selected = user.currentSkins.dev === index;
            const price = this.skinPrices.dev[index];
            
            const skinItem = document.createElement('div');
            skinItem.className = `skin-item ${owned ? 'owned' : ''} ${selected ? 'selected' : ''}`;
            skinItem.innerHTML = `
                <div class="skin-emoji">${emoji}</div>
                <div class="skin-price">${price === 0 ? 'Grátis' : price + ' moedas'}</div>
                <div class="skin-status">${selected ? 'Equipado' : owned ? 'Possuído' : 'Comprar'}</div>
            `;
            
            skinItem.addEventListener('click', () => this.handleSkinClick('dev', index));
            devSkinsContainer.appendChild(skinItem);
        });
        
        // Carregar skins dos glitches
        const glitchSkinsContainer = document.getElementById('glitch-skins');
        glitchSkinsContainer.innerHTML = '';
        
        this.skins.glitch.forEach((emoji, index) => {
            const owned = user.skins.glitch.includes(index);
            const selected = user.currentSkins.glitch === index;
            const price = this.skinPrices.glitch[index];
            
            const skinItem = document.createElement('div');
            skinItem.className = `skin-item ${owned ? 'owned' : ''} ${selected ? 'selected' : ''}`;
            skinItem.innerHTML = `
                <div class="skin-emoji">${emoji}</div>
                <div class="skin-price">${price === 0 ? 'Grátis' : price + ' moedas'}</div>
                <div class="skin-status">${selected ? 'Equipado' : owned ? 'Possuído' : 'Comprar'}</div>
            `;
            
            skinItem.addEventListener('click', () => this.handleSkinClick('glitch', index));
            glitchSkinsContainer.appendChild(skinItem);
        });
    }

    handleSkinClick(type, index) {
        const user = this.userSystem.users[this.userSystem.currentUser];
        
        if (user.skins[type].includes(index)) {
            // Equipar skin
            this.setSkin(type, index);
            this.showMessage(`✅ Skin ${this.skins[type][index]} equipada!`, 'success');
            this.loadShopSkins();
            this.updateUserDisplay();
        } else {
            // Comprar skin
            const result = this.buySkin(type, index);
            this.showMessage(result.message, result.success ? 'success' : 'error');
            if (result.success) {
                this.loadShopSkins();
                this.updateUserDisplay();
            }
        }
    }

    logout() {
        this.userSystem.currentUser = null;
        this.skins.current = { dev: '🧑‍💻', glitch: '🐛' };
        this.showScreen('login-screen');
        
        // Limpar campos de login
        document.getElementById('login-username').value = '';
        document.getElementById('login-password').value = '';
        document.getElementById('register-username').value = '';
        document.getElementById('register-password').value = '';
    }

    selectLanguage(btn) {
        document.querySelectorAll('.lang-btn').forEach(b => b.classList.remove('selected'));
        btn.classList.add('selected');
        this.gameState.selectedLanguage = btn.dataset.lang;
        document.getElementById('start-game').disabled = !this.gameState.playerName || !this.gameState.selectedLanguage;
    }

    startGame() {
        this.gameState.score = 0;
        this.gameState.timeLeft = 60;
        this.gameState.hintsUsed = 0;
        this.gameState.glitches = [];
        this.gameState.gameRunning = true;
        this.gameState.moveCounter = 0;

        this.showScreen('game-screen');
        this.updateGameDisplay();
        this.startTimer();
        this.spawnGlitch();

        document.getElementById('language-mode').textContent = `🔧 Modo: ${this.getLanguageDisplayName()}`;
    }

    getLanguageDisplayName() {
        const names = {
            'c': 'C System',
            'python': 'Python Script',
            'html': 'HTML Web',
            'mixed': 'Multi-Language'
        };
        return names[this.gameState.selectedLanguage] || 'Unknown';
    }

    startTimer() {
        this.gameState.moveCounter = 0; // Contador para controlar movimento dos glitches
        this.gameState.gameTimer = setInterval(() => {
            this.gameState.timeLeft -= 0.1;
            this.gameState.moveCounter++;
            
            if (this.gameState.timeLeft <= 0) {
                this.gameState.timeLeft = 0;
                this.endGame();
            }
            this.updateGameDisplay();
        }, 100);
    }

    spawnGlitch() {
        if (!this.gameState.gameRunning) return;

        // Só spawna se não houver glitches vivos
        const aliveGlitches = this.gameState.glitches.filter(g => g.alive);
        if (aliveGlitches.length > 0) {
            // Reagenda para tentar novamente em 1 segundo
            setTimeout(() => this.spawnGlitch(), 1000);
            return;
        }

        let language;
        if (this.gameState.selectedLanguage === 'mixed') {
            language = ['c', 'python', 'html'][Math.floor(Math.random() * 3)];
        } else {
            language = this.gameState.selectedLanguage;
        }

        const challenges = this.challenges[language];
        const challenge = challenges[Math.floor(Math.random() * challenges.length)];

        const glitch = {
            id: Date.now(),
            pos: 20,
            language: language,
            challenge: challenge,
            alive: true
        };

        this.gameState.glitches.push(glitch);
        this.updateGameDisplay();

        // Não agenda próximo glitch automaticamente - só quando este for destruído
    }

    updateGameDisplay() {
        // Atualizar informações do jogo
        document.getElementById('score').textContent = `Score: ${this.gameState.score}`;
        document.getElementById('timer').textContent = `⏰ ${this.gameState.timeLeft.toFixed(1)}s`;
        document.getElementById('hints').textContent = `💡 Dicas: ${this.gameState.maxHints - this.gameState.hintsUsed}`;

        // Atualizar campo de jogo
        this.updateGameField();

        // Atualizar informações dos glitches
        this.updateGlitchInfo();

        // Atualizar controles
        const hasAliveGlitches = this.gameState.glitches.some(g => g.alive);
        document.getElementById('code-input').disabled = !hasAliveGlitches;
        document.getElementById('submit-code').disabled = !hasAliveGlitches;
        document.getElementById('hint-btn').disabled = this.gameState.hintsUsed >= this.gameState.maxHints || !hasAliveGlitches;
        document.getElementById('skip-btn').disabled = !hasAliveGlitches;
    }

    updateGameField() {
        const track = document.getElementById('track');
        let trackContent = '';

        // Criar array de 21 posições
        const positions = new Array(21).fill(' ');

        // Colocar glitches nas posições usando skin atual
        this.gameState.glitches.forEach(glitch => {
            if (glitch.alive && glitch.pos >= 0 && glitch.pos < 21) {
                positions[glitch.pos] = this.skins.current.glitch;
            }
        });

        track.innerHTML = positions.map(pos => `<span>${pos}</span>`).join('');

        // Atualizar dev position com skin atual
        document.querySelector('.dev-position').textContent = this.skins.current.dev;

        // Mover glitches apenas a cada 12 updates (1.2 segundos)
        if (this.gameState.moveCounter % 12 === 0) {
            this.gameState.glitches.forEach(glitch => {
                if (glitch.alive) {
                    glitch.pos--;
                    if (glitch.pos <= 0) {
                        this.showMessage(`${this.skins.current.glitch} Glitch chegou ao sistema! ${glitch.challenge.explanation}`, 'error');
                        this.endGame();
                    }
                }
            });
        }

        // Remover glitches mortos ou fora do campo
        this.gameState.glitches = this.gameState.glitches.filter(g => g.alive || g.pos > -5);
    }

    updateGlitchInfo() {
        const glitchInfo = document.getElementById('glitch-info');
        const aliveGlitches = this.gameState.glitches.filter(g => g.alive);

        if (aliveGlitches.length === 0) {
            glitchInfo.innerHTML = '<div class="no-glitches">Sistema estável... aguardando próximo glitch 🔍</div>';
            return;
        }

        let html = '';
        aliveGlitches.forEach((glitch, index) => {
            const languageNames = {
                'c': 'C SYSTEM',
                'python': 'PYTHON SCRIPT', 
                'html': 'HTML WEB'
            };
            
            // Escapar HTML para exibir corretamente
            const wrongCode = glitch.challenge.wrong.replace(/</g, '&lt;').replace(/>/g, '&gt;');
            
            html += `
                <div class="glitch-card">
                    <h4>🐛 Glitch Detectado - Linguagem: ${languageNames[glitch.language]}</h4>
                    <div class="glitch-code">
                        ❌ Código Corrompido:
                        <code id="buggy-code">${wrongCode}</code>
                        <button class="copy-btn" onclick="debugnatorGame.copyBuggyCode()">📋 Copiar Código</button>
                    </div>
                    <div class="glitch-problem">🔍 Problema: ${glitch.challenge.error}</div>
                </div>
            `;
        });

        glitchInfo.innerHTML = html;
    }

    copyBuggyCode() {
        const aliveGlitches = this.gameState.glitches.filter(g => g.alive);
        if (aliveGlitches.length > 0) {
            const code = aliveGlitches[0].challenge.wrong;
            document.getElementById('code-input').value = code;
            this.showMessage('📋 Código copiado para o campo de entrada!', 'success');
        }
    }

    submitCode() {
        const input = document.getElementById('code-input');
        const code = input.value.trim();

        if (!code) return;

        // Comando especial para sair
        if (code === 'sair135') {
            this.showMessage('🚪 Comando de saída executado! Encerrando sistema...', 'warning');
            setTimeout(() => this.endGame(), 1000);
            input.value = '';
            return;
        }

        const aliveGlitches = this.gameState.glitches.filter(g => g.alive);
        let found = false;

        for (let glitch of aliveGlitches) {
            if (code === glitch.challenge.correct) {
                glitch.alive = false;
                this.gameState.score += 10;
                
                // Adicionar moedas se usuário logado
                if (this.userSystem.currentUser) {
                    const user = this.userSystem.users[this.userSystem.currentUser];
                    user.coins += 5; // 5 moedas por bug eliminado
                    this.saveUsers();
                    this.showMessage(`✅ Bug eliminado! +10 pontos, +5 moedas! 💰`, 'success');
                } else {
                    this.showMessage('✅ Bug eliminado! Sistema estabilizado! (+10 pontos)', 'success');
                }
                
                found = true;
                
                // Spawnar novo glitch após 2 segundos
                setTimeout(() => this.spawnGlitch(), 2000);
                break;
            }
        }

        if (!found) {
            this.showMessage('❌ Código ainda bugado! Tente novamente.', 'error');
        }

        input.value = '';
        this.updateGameDisplay();
    }

    showHint() {
        if (this.gameState.hintsUsed >= this.gameState.maxHints) return;

        const aliveGlitches = this.gameState.glitches.filter(g => g.alive);
        if (aliveGlitches.length === 0) return;

        const glitch = aliveGlitches[0];
        this.gameState.hintsUsed++;
        this.showMessage(`💡 DICA: ${glitch.challenge.hint}`, 'hint');
        this.updateGameDisplay();
    }

    skipGlitch() {
        const aliveGlitches = this.gameState.glitches.filter(g => g.alive);
        if (aliveGlitches.length === 0) return;

        const glitch = aliveGlitches[0];
        glitch.alive = false;
        this.gameState.timeLeft -= 5;

        this.showMessage(`⏭️ Glitch ignorado! Sistema instável: -5 segundos\\n📚 ${glitch.challenge.explanation}\\n✅ Correção: ${glitch.challenge.correct}`, 'warning');
        
        // Spawnar novo glitch após 2 segundos
        setTimeout(() => this.spawnGlitch(), 2000);
        
        this.updateGameDisplay();
    }

    showMessage(message, type) {
        // Criar elemento de mensagem temporária
        const msgDiv = document.createElement('div');
        msgDiv.className = `message message-${type}`;
        msgDiv.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: ${type === 'success' ? 'rgba(0,255,0,0.9)' : type === 'error' ? 'rgba(255,0,0,0.9)' : 'rgba(255,255,0,0.9)'};
            color: ${type === 'success' ? '#000' : '#fff'};
            padding: 15px;
            border-radius: 5px;
            z-index: 1000;
            max-width: 300px;
            white-space: pre-line;
        `;
        msgDiv.textContent = message;

        document.body.appendChild(msgDiv);

        setTimeout(() => {
            if (msgDiv.parentNode) {
                msgDiv.parentNode.removeChild(msgDiv);
            }
        }, 3000);
    }

    endGame() {
        this.gameState.gameRunning = false;
        if (this.gameState.gameTimer) {
            clearInterval(this.gameState.gameTimer);
        }

        // Salvar score
        this.saveScore();

        // Mostrar tela de game over
        this.showGameOverScreen();
    }

    showGameOverScreen() {
        document.getElementById('final-player').textContent = this.gameState.playerName;
        document.getElementById('final-bugs').textContent = Math.floor(this.gameState.score / 10);
        document.getElementById('final-score').textContent = this.gameState.score;
        document.getElementById('final-hints').textContent = `${this.gameState.hintsUsed}/${this.gameState.maxHints}`;

        this.displayLeaderboard();
        this.showScreen('gameover-screen');
    }

    saveScore() {
        const scores = this.loadLeaderboard();
        scores.push({
            name: this.gameState.playerName,
            score: this.gameState.score,
            date: new Date().toLocaleString('pt-BR')
        });

        scores.sort((a, b) => b.score - a.score);
        const topScores = scores.slice(0, 10);

        localStorage.setItem('debugnator-scores', JSON.stringify(topScores));
    }

    loadLeaderboard() {
        const stored = localStorage.getItem('debugnator-scores');
        return stored ? JSON.parse(stored) : [];
    }

    displayLeaderboard() {
        const scores = this.loadLeaderboard();
        const list = document.getElementById('leaderboard-list');

        if (scores.length === 0) {
            list.innerHTML = '<div class="no-scores">Nenhum score registrado ainda!</div>';
            return;
        }

        let html = '';
        scores.forEach((score, index) => {
            html += `
                <div class="leaderboard-entry">
                    <span>${index + 1}. ${score.name}</span>
                    <span>${score.score} pts (${score.date})</span>
                </div>
            `;
        });

        list.innerHTML = html;
    }

    restartGame() {
        this.startGame();
    }

    backToMenu() {
        this.showScreen('start-screen');
        // Reset form
        document.getElementById('player-name').value = '';
        document.querySelectorAll('.lang-btn').forEach(btn => btn.classList.remove('selected'));
        this.gameState.selectedLanguage = null;
        this.gameState.playerName = '';
        document.getElementById('start-game').disabled = true;
    }

    showScreen(screenId) {
        document.querySelectorAll('.screen').forEach(screen => {
            screen.classList.remove('active');
        });
        document.getElementById(screenId).classList.add('active');
    }
}

// Variável global para acesso aos métodos
let debugnatorGame;

// Inicializar o jogo quando a página carregar
document.addEventListener('DOMContentLoaded', () => {
    debugnatorGame = new DebugNatorWeb();
});
