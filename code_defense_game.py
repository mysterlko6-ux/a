import random
import time
import os
import json
from datetime import datetime

class CodeDefenseGame:
    def __init__(self):
        self.player_pos = 0
        self.zombies = []
        self.score = 0
        self.game_running = True
        self.hints_used = 0
        self.max_hints = 3
        self.game_time = 60  # 1 minuto
        self.start_time = None
        self.leaderboard_file = "leaderboard.json"
        
        # Códigos com erros, correções e explicações detalhadas
        self.challenges = {
            'c': [
                {
                    'wrong': 'printf("Hello World")', 
                    'correct': 'printf("Hello World");', 
                    'error': 'Falta ponto e vírgula',
                    'explanation': 'Em C, toda instrução deve terminar com ponto e vírgula (;). É uma regra fundamental da sintaxe.',
                    'hint': 'Toda linha de comando em C precisa de um caractere especial no final...'
                },
                {
                    'wrong': 'int x = 5\nprintf("%d", x)', 
                    'correct': 'int x = 5;\nprintf("%d", x);', 
                    'error': 'Falta ponto e vírgula',
                    'explanation': 'Cada declaração e chamada de função em C deve terminar com ponto e vírgula.',
                    'hint': 'Verifique se todas as linhas terminam corretamente...'
                },
                {
                    'wrong': 'if (x = 5)', 
                    'correct': 'if (x == 5)', 
                    'error': 'Usar == para comparação',
                    'explanation': 'Em C, = é atribuição e == é comparação. Para condições, use sempre ==.',
                    'hint': 'Para comparar valores, você precisa de dois sinais de igual...'
                },
                {
                    'wrong': 'for(i=0; i<10; i++)', 
                    'correct': 'for(int i=0; i<10; i++)', 
                    'error': 'Declarar variável i',
                    'explanation': 'Em C, variáveis devem ser declaradas com seu tipo antes de serem usadas.',
                    'hint': 'A variável i precisa ser declarada com seu tipo...'
                },
            ],
            'python': [
                {
                    'wrong': 'Print("Hello")', 
                    'correct': 'print("Hello")', 
                    'error': 'print com p minúsculo',
                    'explanation': 'Python é case-sensitive. A função print() deve ser escrita em minúsculas.',
                    'hint': 'Python diferencia maiúsculas de minúsculas...'
                },
                {
                    'wrong': 'if x = 5:', 
                    'correct': 'if x == 5:', 
                    'error': 'Usar == para comparação',
                    'explanation': 'Em Python, = é atribuição e == é comparação. Para condições, use ==.',
                    'hint': 'Para comparar valores em condições, use dois sinais de igual...'
                },
                {
                    'wrong': 'for i in range(10)\n    print(i)', 
                    'correct': 'for i in range(10):\n    print(i)', 
                    'error': 'Falta dois pontos',
                    'explanation': 'Em Python, estruturas de controle (if, for, while) devem terminar com dois pontos (:).',
                    'hint': 'Loops e condições em Python precisam de um caractere especial no final...'
                },
                {
                    'wrong': 'def funcao()\nreturn 5', 
                    'correct': 'def funcao():\n    return 5', 
                    'error': 'Falta dois pontos e indentação',
                    'explanation': 'Funções Python precisam de : após os parênteses e indentação no corpo.',
                    'hint': 'Funções precisam de dois pontos e o código interno deve estar indentado...'
                },
            ],
            'html': [
                {
                    'wrong': '<h1>Título<h1>', 
                    'correct': '<h1>Título</h1>', 
                    'error': 'Tag de fechamento incorreta',
                    'explanation': 'Tags HTML de fechamento devem ter uma barra (/) antes do nome da tag.',
                    'hint': 'Tags de fechamento precisam de uma barra antes do nome...'
                },
                {
                    'wrong': '<img src="foto.jpg">', 
                    'correct': '<img src="foto.jpg" alt="descrição">', 
                    'error': 'Falta atributo alt',
                    'explanation': 'Imagens devem ter o atributo alt para acessibilidade e SEO.',
                    'hint': 'Imagens precisam de um atributo para descrever seu conteúdo...'
                },
                {
                    'wrong': '<p>Texto</P>', 
                    'correct': '<p>Texto</p>', 
                    'error': 'Tags devem ter mesma capitalização',
                    'explanation': 'Tags HTML de abertura e fechamento devem usar a mesma capitalização.',
                    'hint': 'Tags de abertura e fechamento devem ter a mesma formatação...'
                },
                {
                    'wrong': '<div><p>Texto</div></p>', 
                    'correct': '<div><p>Texto</p></div>', 
                    'error': 'Tags aninhadas incorretamente',
                    'explanation': 'Tags HTML devem ser fechadas na ordem inversa de abertura (LIFO - Last In, First Out).',
                    'hint': 'A última tag aberta deve ser a primeira a ser fechada...'
                },
            ]
        }
    
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def spawn_zombie(self):
        language = random.choice(['c', 'python', 'html'])
        challenge = random.choice(self.challenges[language])
        zombie = {
            'pos': 20,
            'language': language,
            'challenge': challenge,
            'alive': True
        }
        self.zombies.append(zombie)
    
    def display_game(self):
        self.clear_screen()
        print("=" * 50)
        print("🌱 CODE DEFENSE - Defenda-se corrigindo códigos! 🧟")
        print("=" * 50)
        print(f"Score: {self.score}")
        print()
        
        # Linha do jogo
        line = [' '] * 21
        line[0] = '🌱'  # Planta (jogador)
        
        for zombie in self.zombies:
            if zombie['alive'] and 0 <= zombie['pos'] < 21:
                line[zombie['pos']] = '🧟'
        
        print(''.join(line))
        print(''.join([str(i%10) for i in range(21)]))
        print()
        
        # Mostrar desafios ativos
        for i, zombie in enumerate(self.zombies):
            if zombie['alive']:
                print(f"🧟 Zumbi {i+1} (Linguagem: {zombie['language'].upper()}):")
                print(f"❌ Código com erro: {zombie['challenge']['wrong']}")
                print(f"💡 Dica: {zombie['challenge']['error']}")
                print()
    
    def move_zombies(self):
        for zombie in self.zombies:
            if zombie['alive']:
                zombie['pos'] -= 1
                if zombie['pos'] <= 0:
                    print("🧟 Um zumbi chegou até você! GAME OVER!")
                    self.game_running = False
    
    def check_answer(self, user_input, zombie_index):
        if zombie_index < len(self.zombies):
            zombie = self.zombies[zombie_index]
            if zombie['alive'] and user_input.strip() == zombie['challenge']['correct']:
                zombie['alive'] = False
                self.score += 10
                print("✅ Correto! Zumbi eliminado!")
                return True
            else:
                print("❌ Incorreto! Tente novamente.")
                print(f"💡 Resposta correta: {zombie['challenge']['correct']}")
                return False
        return False
    
    def play(self):
        print("🎮 Bem-vindo ao Code Defense!")
        print("📚 Corrija os códigos para eliminar os zumbis!")
        print("⌨️  Digite 'quit' para sair")
        input("Pressione Enter para começar...")
        
        spawn_timer = 0
        
        while self.game_running:
            # Spawn zumbis periodicamente
            spawn_timer += 1
            if spawn_timer >= 3:
                self.spawn_zombie()
                spawn_timer = 0
            
            self.display_game()
            
            # Verificar se há zumbis vivos
            alive_zombies = [z for z in self.zombies if z['alive']]
            if not alive_zombies:
                continue
            
            # Input do jogador
            print("Digite o código corrigido (ou 'quit' para sair):")
            user_input = input("> ")
            
            if user_input.lower() == 'quit':
                break
            
            # Verificar resposta contra todos os zumbis vivos
            hit = False
            for i, zombie in enumerate(self.zombies):
                if zombie['alive'] and user_input.strip() == zombie['challenge']['correct']:
                    zombie['alive'] = False
                    self.score += 10
                    print("✅ Correto! Zumbi eliminado!")
                    hit = True
                    break
            
            if not hit:
                print("❌ Código não corresponde a nenhum zumbi!")
            
            # Mover zumbis
            self.move_zombies()
            
            # Remover zumbis mortos
            self.zombies = [z for z in self.zombies if z['alive'] or z['pos'] > 0]
            
            time.sleep(1)
        
        print(f"\n🎯 Jogo finalizado! Score final: {self.score}")
        print("📖 Continue praticando para melhorar suas habilidades de programação!")

if __name__ == "__main__":
    game = CodeDefenseGame()
    game.play()
