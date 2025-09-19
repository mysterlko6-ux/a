import random
import time
import os
import json
from datetime import datetime

class Debugnator:
    def __init__(self):
        self.player_pos = 0
        self.glitches = []
        self.score = 0
        self.game_running = True
        self.hints_used = 0
        self.max_hints = 3
        self.game_time = 60
        self.start_time = None
        self.leaderboard_file = "debugnator_leaderboard.json"
        
        # Banco de dados expandido de desafios
        self.challenges = {
            'c': [
                # Sintaxe básica
                {'wrong': 'printf("Hello World")', 'correct': 'printf("Hello World");', 'error': 'Falta ponto e vírgula', 'explanation': 'Em C, toda instrução deve terminar com ponto e vírgula (;)', 'hint': 'Toda linha de comando em C precisa de um caractere especial no final...'},
                {'wrong': 'int x = 5\nprintf("%d", x)', 'correct': 'int x = 5;\nprintf("%d", x);', 'error': 'Falta ponto e vírgula', 'explanation': 'Cada declaração e chamada de função em C deve terminar com ponto e vírgula', 'hint': 'Verifique se todas as linhas terminam corretamente...'},
                {'wrong': 'printf("Número: %d" x);', 'correct': 'printf("Número: %d", x);', 'error': 'Falta vírgula', 'explanation': 'Printf precisa de vírgula entre formato e variável', 'hint': 'Printf precisa separar seus argumentos...'},
                
                # Operadores
                {'wrong': 'if (x = 5)', 'correct': 'if (x == 5)', 'error': 'Usar == para comparação', 'explanation': 'Em C, = é atribuição e == é comparação. Para condições, use sempre ==', 'hint': 'Para comparar valores, você precisa de dois sinais de igual...'},
                {'wrong': 'if (x = 10 && y = 20)', 'correct': 'if (x == 10 && y == 20)', 'error': 'Usar == para comparação', 'explanation': 'Operadores lógicos precisam de comparações, não atribuições', 'hint': 'Condições compostas precisam de comparações corretas...'},
                
                # Declarações
                {'wrong': 'for(i=0; i<10; i++)', 'correct': 'for(int i=0; i<10; i++)', 'error': 'Declarar variável i', 'explanation': 'Em C, variáveis devem ser declaradas com seu tipo antes de serem usadas', 'hint': 'A variável i precisa ser declarada com seu tipo...'},
                {'wrong': 'x = 10;', 'correct': 'int x = 10;', 'error': 'Declarar tipo da variável', 'explanation': 'Variáveis em C devem ser declaradas com tipo antes do uso', 'hint': 'Variáveis precisam de um tipo definido...'},
                
                # Strings e caracteres
                {'wrong': 'char nome = "João";', 'correct': 'char nome[] = "João";', 'error': 'Array para string', 'explanation': 'Strings em C são arrays de char, não char simples', 'hint': 'Strings precisam de espaço para múltiplos caracteres...'},
                {'wrong': 'printf("Olá mundo")', 'correct': 'printf("Olá mundo\\n");', 'error': 'Quebra de linha', 'explanation': 'Use \\n para quebra de linha em C', 'hint': 'Para pular linha, use uma sequência especial...'},
                
                # Estruturas
                {'wrong': 'while (x < 10)\nprintf("%d", x);', 'correct': 'while (x < 10) {\n    printf("%d", x);\n    x++;\n}', 'error': 'Falta chaves e incremento', 'explanation': 'Loops precisam de chaves e condição de parada', 'hint': 'Loops precisam delimitar o bloco e evitar infinito...'},
                {'wrong': 'switch(x)\ncase 1: printf("Um");', 'correct': 'switch(x) {\n    case 1: printf("Um"); break;\n}', 'error': 'Falta chaves e break', 'explanation': 'Switch precisa de chaves e break para evitar fall-through', 'hint': 'Switch precisa delimitar casos e evitar execução contínua...'},
            ],
            
            'python': [
                # Case sensitivity
                {'wrong': 'Print("Hello")', 'correct': 'print("Hello")', 'error': 'print com p minúsculo', 'explanation': 'Python é case-sensitive. A função print() deve ser escrita em minúsculas', 'hint': 'Python diferencia maiúsculas de minúsculas...'},
                {'wrong': 'IF x == 5:', 'correct': 'if x == 5:', 'error': 'if com i minúsculo', 'explanation': 'Palavras-chave Python são sempre minúsculas', 'hint': 'Comandos Python são sempre em minúsculas...'},
                {'wrong': 'For i in range(10):', 'correct': 'for i in range(10):', 'error': 'for com f minúsculo', 'explanation': 'Estruturas de controle Python são minúsculas', 'hint': 'Loops Python começam com letra minúscula...'},
                
                # Dois pontos
                {'wrong': 'if x == 5', 'correct': 'if x == 5:', 'error': 'Falta dois pontos', 'explanation': 'Estruturas de controle Python devem terminar com dois pontos (:)', 'hint': 'Condições Python precisam de um caractere especial no final...'},
                {'wrong': 'for i in range(10)\n    print(i)', 'correct': 'for i in range(10):\n    print(i)', 'error': 'Falta dois pontos', 'explanation': 'Loops Python devem terminar com dois pontos (:)', 'hint': 'Loops Python precisam de um caractere especial no final...'},
                {'wrong': 'def funcao()\n    return 5', 'correct': 'def funcao():\n    return 5', 'error': 'Falta dois pontos', 'explanation': 'Definições de função Python precisam de dois pontos (:)', 'hint': 'Funções Python precisam de dois pontos após os parênteses...'},
                {'wrong': 'while x < 10\n    x += 1', 'correct': 'while x < 10:\n    x += 1', 'error': 'Falta dois pontos', 'explanation': 'Loops while Python precisam de dois pontos (:)', 'hint': 'Loops while precisam de dois pontos...'},
                
                # Indentação
                {'wrong': 'if x == 5:\nprint("Cinco")', 'correct': 'if x == 5:\n    print("Cinco")', 'error': 'Falta indentação', 'explanation': 'Python usa indentação para delimitar blocos de código', 'hint': 'Código dentro de blocos precisa estar indentado...'},
                {'wrong': 'def soma(a, b):\nreturn a + b', 'correct': 'def soma(a, b):\n    return a + b', 'error': 'Falta indentação', 'explanation': 'Corpo de funções Python deve estar indentado', 'hint': 'Conteúdo de funções deve estar indentado...'},
                
                # Operadores
                {'wrong': 'if x = 5:', 'correct': 'if x == 5:', 'error': 'Usar == para comparação', 'explanation': 'Em Python, = é atribuição e == é comparação', 'hint': 'Para comparar valores em condições, use dois sinais de igual...'},
                {'wrong': 'x = input("Digite:")\nif x = "sim":', 'correct': 'x = input("Digite:")\nif x == "sim":', 'error': 'Usar == para comparação', 'explanation': 'Comparações de strings usam ==, não =', 'hint': 'Para comparar texto, use dois sinais de igual...'},
                
                # Strings e métodos
                {'wrong': 'nome = "joão"\nprint(nome.Upper())', 'correct': 'nome = "joão"\nprint(nome.upper())', 'error': 'upper() com u minúsculo', 'explanation': 'Métodos Python são case-sensitive, upper() é minúsculo', 'hint': 'Métodos de string são minúsculos...'},
                {'wrong': 'lista = [1,2,3]\nlista.Append(4)', 'correct': 'lista = [1,2,3]\nlista.append(4)', 'error': 'append() com a minúsculo', 'explanation': 'Métodos de lista são minúsculos', 'hint': 'Métodos de lista começam com minúscula...'},
                
                # Estruturas
                {'wrong': 'try:\n    x = 1/0\nexcept:\n    print("Erro")', 'correct': 'try:\n    x = 1/0\nexcept ZeroDivisionError:\n    print("Erro")', 'error': 'Especificar exceção', 'explanation': 'É boa prática especificar o tipo de exceção', 'hint': 'Except deveria capturar exceções específicas...'},
            ],
            
            'html': [
                # Tags básicas
                {'wrong': '<h1>Título<h1>', 'correct': '<h1>Título</h1>', 'error': 'Tag de fechamento incorreta', 'explanation': 'Tags HTML de fechamento devem ter uma barra (/) antes do nome da tag', 'hint': 'Tags de fechamento precisam de uma barra antes do nome...'},
                {'wrong': '<p>Parágrafo<P>', 'correct': '<p>Parágrafo</p>', 'error': 'Tags devem ter mesma capitalização', 'explanation': 'Tags HTML de abertura e fechamento devem usar a mesma capitalização', 'hint': 'Tags de abertura e fechamento devem ter a mesma formatação...'},
                {'wrong': '<H1>Título</H1>', 'correct': '<h1>Título</h1>', 'error': 'Tags em minúsculas', 'explanation': 'Por convenção, tags HTML devem ser minúsculas', 'hint': 'Tags HTML modernas são escritas em minúsculas...'},
                
                # Atributos obrigatórios
                {'wrong': '<img src="foto.jpg">', 'correct': '<img src="foto.jpg" alt="descrição">', 'error': 'Falta atributo alt', 'explanation': 'Imagens devem ter o atributo alt para acessibilidade', 'hint': 'Imagens precisam de um atributo para descrever seu conteúdo...'},
                {'wrong': '<a href="link.html">Clique</a>', 'correct': '<a href="link.html" title="Descrição">Clique</a>', 'error': 'Falta atributo title', 'explanation': 'Links devem ter title para melhor acessibilidade', 'hint': 'Links ficam mais acessíveis com descrições...'},
                {'wrong': '<input type="text">', 'correct': '<input type="text" name="campo">', 'error': 'Falta atributo name', 'explanation': 'Inputs devem ter name para serem processados', 'hint': 'Campos de formulário precisam de identificação...'},
                
                # Aninhamento
                {'wrong': '<div><p>Texto</div></p>', 'correct': '<div><p>Texto</p></div>', 'error': 'Tags aninhadas incorretamente', 'explanation': 'Tags HTML devem ser fechadas na ordem inversa de abertura (LIFO)', 'hint': 'A última tag aberta deve ser a primeira a ser fechada...'},
                {'wrong': '<b><i>Texto</b></i>', 'correct': '<b><i>Texto</i></b>', 'error': 'Aninhamento incorreto', 'explanation': 'Tags devem ser fechadas na ordem correta', 'hint': 'Feche as tags na ordem inversa da abertura...'},
                
                # Estrutura
                {'wrong': '<html><body><h1>Título</h1></html></body>', 'correct': '<html><body><h1>Título</h1></body></html>', 'error': 'Ordem de fechamento', 'explanation': 'Body deve ser fechado antes de html', 'hint': 'Estrutura HTML tem ordem específica de fechamento...'},
                {'wrong': '<table><td>Célula</td></table>', 'correct': '<table><tr><td>Célula</td></tr></table>', 'error': 'Falta tag tr', 'explanation': 'Células de tabela devem estar dentro de linhas (tr)', 'hint': 'Tabelas precisam de linhas para organizar células...'},
                
                # Atributos
                {'wrong': '<div class=container>', 'correct': '<div class="container">', 'error': 'Aspas nos atributos', 'explanation': 'Valores de atributos devem estar entre aspas', 'hint': 'Valores de atributos precisam de aspas...'},
                {'wrong': '<a href="link.html" target=_blank>', 'correct': '<a href="link.html" target="_blank">', 'error': 'Aspas no target', 'explanation': 'Todos os valores de atributos devem ter aspas', 'hint': 'Target também precisa de aspas...'},
                
                # Semântica
                {'wrong': '<div>Título Principal</div>', 'correct': '<h1>Título Principal</h1>', 'error': 'Use tag semântica', 'explanation': 'Use h1 para títulos principais, não div', 'hint': 'Títulos têm tags específicas mais semânticas...'},
                {'wrong': '<span>Este é um parágrafo</span>', 'correct': '<p>Este é um parágrafo</p>', 'error': 'Use tag p para parágrafos', 'explanation': 'Parágrafos devem usar a tag p, não span', 'hint': 'Parágrafos têm sua própria tag semântica...'},
            ]
        }
    
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def show_intro(self):
        self.clear_screen()
        print("=" * 70)
        print("🚀 DEBUGNATOR - O CAÇADOR DE BUGS 🐛")
        print("=" * 70)
        print()
        print("📖 HISTÓRIA:")
        print("Você é um programador experiente que descobriu uma forma")
        print("revolucionária de debugar código: ENTRAR DENTRO DO PRÓPRIO PROGRAMA!")
        print()
        print("🧑‍💻 Como um DEV MANEIRO, você se materializou dentro do sistema")
        print("para enfrentar os temidos GLITCHES - bugs que ganharam vida")
        print("e estão corrompendo seu código precioso!")
        print()
        print("⚔️  SUA MISSÃO:")
        print("• Elimine os glitches corrigindo os códigos bugados")
        print("• Você tem apenas 60 segundos antes do sistema crashar")
        print("• Use suas habilidades de debugging para salvar o programa!")
        print()
        print("🎮 COMO JOGAR:")
        print("• Glitches aparecem com códigos corrompidos")
        print("• Digite o código corrigido para eliminá-los")
        print("• Use 'hint' para dicas (máximo 3)")
        print("• Use 'skip' para pular (-5s de penalidade)")
        print("• Faça o máximo de pontos e entre no hall da fama!")
        print()
        print("=" * 70)
        input("Pressione Enter para entrar no sistema e começar o debug...")
    
    def get_remaining_time(self):
        if self.start_time:
            elapsed = time.time() - self.start_time
            remaining = max(0, self.game_time - elapsed)
            return remaining
        return self.game_time
    
    def spawn_glitch(self):
        language = random.choice(['c', 'python', 'html'])
        challenge = random.choice(self.challenges[language])
        glitch = {
            'pos': 20,
            'language': language,
            'challenge': challenge,
            'alive': True
        }
        self.glitches.append(glitch)
    
    def display_game(self):
        self.clear_screen()
        remaining_time = self.get_remaining_time()
        
        print("=" * 70)
        print("🧑‍💻 DEBUGNATOR - Caçando Glitches no Sistema! 🐛")
        print("=" * 70)
        print(f"Score: {self.score} | ⏰ Tempo: {remaining_time:.1f}s | 💡 Dicas: {self.max_hints - self.hints_used}")
        print()
        
        # Linha do jogo
        line = [' '] * 21
        line[0] = '🧑‍💻'  # Dev maneiro
        
        for glitch in self.glitches:
            if glitch['alive'] and 0 <= glitch['pos'] < 21:
                line[glitch['pos']] = '🐛'  # Glitch
        
        print(''.join(line))
        print(''.join([str(i%10) for i in range(21)]))
        print()
        
        # Mostrar glitches ativos
        for i, glitch in enumerate(self.glitches):
            if glitch['alive']:
                print(f"🐛 Glitch #{i+1} (Linguagem: {glitch['language'].upper()}):")
                print(f"❌ Código corrompido: {glitch['challenge']['wrong']}")
                print(f"🔍 Problema detectado: {glitch['challenge']['error']}")
                print()
        
        print("Comandos: 'hint' (dica) | 'skip' (pular -5s) | 'quit' (sair)")
        print("-" * 70)
    
    def show_hint(self):
        if self.hints_used >= self.max_hints:
            print("❌ Você já usou todas as suas dicas de debugging!")
            return False
        
        alive_glitches = [g for g in self.glitches if g['alive']]
        if alive_glitches:
            glitch = alive_glitches[0]
            print(f"💡 DICA DE DEBUG: {glitch['challenge']['hint']}")
            self.hints_used += 1
            return True
        return False
    
    def skip_glitch(self):
        alive_glitches = [g for g in self.glitches if g['alive']]
        if alive_glitches:
            glitch = alive_glitches[0]
            glitch['alive'] = False
            self.game_time -= 5
            print(f"⏭️  Glitch ignorado! Sistema instável: -5 segundos")
            print(f"📚 ANÁLISE DO BUG: {glitch['challenge']['explanation']}")
            print(f"✅ Correção necessária: {glitch['challenge']['correct']}")
            return True
        return False
    
    def move_glitches(self):
        for glitch in self.glitches:
            if glitch['alive']:
                glitch['pos'] -= 1
                if glitch['pos'] <= 0:
                    print("🐛 Um glitch corrompeu seu sistema!")
                    print(f"📚 ANÁLISE DO BUG: {glitch['challenge']['explanation']}")
                    print(f"✅ A correção era: {glitch['challenge']['correct']}")
                    print("💥 SISTEMA CRASHADO!")
                    self.game_running = False
    
    def check_answer(self, user_input):
        for i, glitch in enumerate(self.glitches):
            if glitch['alive'] and user_input.strip() == glitch['challenge']['correct']:
                glitch['alive'] = False
                self.score += 10
                print("✅ Bug eliminado! Sistema estabilizado! (+10 pontos)")
                return True
        return False
    
    def load_leaderboard(self):
        try:
            with open(self.leaderboard_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    
    def save_leaderboard(self, leaderboard):
        with open(self.leaderboard_file, 'w') as f:
            json.dump(leaderboard, f, indent=2)
    
    def add_to_leaderboard(self, name, score):
        leaderboard = self.load_leaderboard()
        entry = {
            'name': name,
            'score': score,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        leaderboard.append(entry)
        leaderboard.sort(key=lambda x: x['score'], reverse=True)
        leaderboard = leaderboard[:10]
        self.save_leaderboard(leaderboard)
    
    def show_leaderboard(self):
        leaderboard = self.load_leaderboard()
        print("\n" + "=" * 60)
        print("🏆 HALL DA FAMA - TOP 10 DEBUGGERS")
        print("=" * 60)
        if leaderboard:
            for i, entry in enumerate(leaderboard, 1):
                print(f"{i:2d}. {entry['name']:<15} - {entry['score']:3d} bugs eliminados ({entry['date']})")
        else:
            print("Nenhum debugger registrado ainda!")
        print("=" * 60)
    
    def play(self):
        self.show_intro()
        self.show_leaderboard()
        
        player_name = input("\n🧑‍💻 Digite seu nome de debugger: ").strip()
        if not player_name:
            player_name = "Dev Anônimo"
        
        print(f"\n🚀 Bem-vindo ao sistema, {player_name}!")
        input("Pressione Enter para iniciar o debugging...")
        
        self.start_time = time.time()
        spawn_timer = 0
        
        while self.game_running and self.get_remaining_time() > 0:
            spawn_timer += 1
            if spawn_timer >= 3:
                self.spawn_glitch()
                spawn_timer = 0
            
            self.display_game()
            
            alive_glitches = [g for g in self.glitches if g['alive']]
            if not alive_glitches:
                time.sleep(0.5)
                continue
            
            print("🔧 Digite o código corrigido para eliminar o glitch:")
            user_input = input("> ").strip()
            
            if user_input.lower() == 'quit':
                break
            elif user_input == 'sair135':
                print("🚪 Comando de saída executado! Encerrando sistema...")
                break
            elif user_input.lower() == 'hint':
                self.show_hint()
                input("Pressione Enter para continuar o debugging...")
                continue
            elif user_input.lower() == 'skip':
                self.skip_glitch()
                input("Pressione Enter para continuar...")
            else:
                if not self.check_answer(user_input):
                    print("❌ Código ainda bugado! Tente novamente.")
                    time.sleep(1)
            
            self.move_glitches()
            self.glitches = [g for g in self.glitches if g['alive'] or g['pos'] > 0]
        
        # Fim do jogo
        if self.get_remaining_time() <= 0:
            print("\n⏰ Tempo esgotado! Sistema em colapso!")
        
        print(f"\n🎯 Sessão de debugging finalizada!")
        print(f"🧑‍💻 Debugger: {player_name}")
        print(f"🐛 Bugs eliminados: {self.score//10}")
        print(f"🏆 Score final: {self.score}")
        print(f"💡 Dicas utilizadas: {self.hints_used}/{self.max_hints}")
        
        self.add_to_leaderboard(player_name, self.score)
        
        print("\n📖 Continue praticando suas habilidades de debugging!")
        self.show_leaderboard()

if __name__ == "__main__":
    game = Debugnator()
    game.play()
