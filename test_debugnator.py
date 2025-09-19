import unittest
import json
import os
from unittest.mock import patch, mock_open
from debugnator import Debugnator

class TestDebugnator(unittest.TestCase):
    
    def setUp(self):
        """Setup para cada teste"""
        self.game = Debugnator()
        self.test_leaderboard_file = "test_leaderboard.json"
        self.game.leaderboard_file = self.test_leaderboard_file
    
    def tearDown(self):
        """Cleanup após cada teste"""
        if os.path.exists(self.test_leaderboard_file):
            os.remove(self.test_leaderboard_file)
    
    def test_initialization(self):
        """Testa inicialização da classe Debugnator"""
        self.assertEqual(self.game.score, 0)
        self.assertEqual(self.game.hints_used, 0)
        self.assertEqual(self.game.max_hints, 3)
        self.assertEqual(self.game.game_time, 60)
        self.assertTrue(self.game.game_running)
        self.assertEqual(len(self.game.glitches), 0)
    
    def test_challenge_database_structure(self):
        """Testa estrutura do banco de dados de desafios"""
        # Verifica se todas as linguagens estão presentes
        self.assertIn('c', self.game.challenges)
        self.assertIn('python', self.game.challenges)
        self.assertIn('html', self.game.challenges)
        
        # Verifica se cada linguagem tem pelo menos 10 desafios
        self.assertGreaterEqual(len(self.game.challenges['c']), 10)
        self.assertGreaterEqual(len(self.game.challenges['python']), 10)
        self.assertGreaterEqual(len(self.game.challenges['html']), 10)
        
        # Verifica estrutura de cada desafio
        for language in self.game.challenges:
            for challenge in self.game.challenges[language]:
                self.assertIn('wrong', challenge)
                self.assertIn('correct', challenge)
                self.assertIn('error', challenge)
                self.assertIn('explanation', challenge)
                self.assertIn('hint', challenge)
    
    def test_spawn_glitch(self):
        """Testa criação de glitches"""
        initial_count = len(self.game.glitches)
        self.game.spawn_glitch()
        
        self.assertEqual(len(self.game.glitches), initial_count + 1)
        
        glitch = self.game.glitches[-1]
        self.assertEqual(glitch['pos'], 20)
        self.assertIn(glitch['language'], ['c', 'python', 'html'])
        self.assertTrue(glitch['alive'])
        self.assertIn('challenge', glitch)
    
    def test_check_answer_correct(self):
        """Testa verificação de resposta correta"""
        # Cria um glitch específico para teste
        test_challenge = {
            'wrong': 'printf("Hello")',
            'correct': 'printf("Hello");',
            'error': 'Falta ponto e vírgula',
            'explanation': 'Teste',
            'hint': 'Teste hint'
        }
        
        glitch = {
            'pos': 15,
            'language': 'c',
            'challenge': test_challenge,
            'alive': True
        }
        
        self.game.glitches.append(glitch)
        initial_score = self.game.score
        
        # Testa resposta correta
        result = self.game.check_answer('printf("Hello");')
        
        self.assertTrue(result)
        self.assertEqual(self.game.score, initial_score + 10)
        self.assertFalse(glitch['alive'])
    
    def test_check_answer_incorrect(self):
        """Testa verificação de resposta incorreta"""
        test_challenge = {
            'wrong': 'printf("Hello")',
            'correct': 'printf("Hello");',
            'error': 'Falta ponto e vírgula',
            'explanation': 'Teste',
            'hint': 'Teste hint'
        }
        
        glitch = {
            'pos': 15,
            'language': 'c',
            'challenge': test_challenge,
            'alive': True
        }
        
        self.game.glitches.append(glitch)
        initial_score = self.game.score
        
        # Testa resposta incorreta
        result = self.game.check_answer('printf("Wrong");')
        
        self.assertFalse(result)
        self.assertEqual(self.game.score, initial_score)
        self.assertTrue(glitch['alive'])
    
    def test_hint_system(self):
        """Testa sistema de dicas"""
        # Cria um glitch para teste
        test_challenge = {
            'wrong': 'printf("Hello")',
            'correct': 'printf("Hello");',
            'error': 'Falta ponto e vírgula',
            'explanation': 'Teste',
            'hint': 'Teste hint'
        }
        
        glitch = {
            'pos': 15,
            'language': 'c',
            'challenge': test_challenge,
            'alive': True
        }
        
        self.game.glitches.append(glitch)
        
        # Testa uso de dicas
        for i in range(3):
            result = self.game.show_hint()
            self.assertTrue(result)
            self.assertEqual(self.game.hints_used, i + 1)
        
        # Testa limite de dicas
        result = self.game.show_hint()
        self.assertFalse(result)
        self.assertEqual(self.game.hints_used, 3)
    
    def test_skip_glitch(self):
        """Testa funcionalidade de pular glitch"""
        test_challenge = {
            'wrong': 'printf("Hello")',
            'correct': 'printf("Hello");',
            'error': 'Falta ponto e vírgula',
            'explanation': 'Teste',
            'hint': 'Teste hint'
        }
        
        glitch = {
            'pos': 15,
            'language': 'c',
            'challenge': test_challenge,
            'alive': True
        }
        
        self.game.glitches.append(glitch)
        initial_time = self.game.game_time
        
        result = self.game.skip_glitch()
        
        self.assertTrue(result)
        self.assertFalse(glitch['alive'])
        self.assertEqual(self.game.game_time, initial_time - 5)
    
    def test_move_glitches(self):
        """Testa movimento dos glitches"""
        test_challenge = {
            'wrong': 'printf("Hello")',
            'correct': 'printf("Hello");',
            'error': 'Falta ponto e vírgula',
            'explanation': 'Teste',
            'hint': 'Teste hint'
        }
        
        glitch = {
            'pos': 5,
            'language': 'c',
            'challenge': test_challenge,
            'alive': True
        }
        
        self.game.glitches.append(glitch)
        initial_pos = glitch['pos']
        
        self.game.move_glitches()
        
        self.assertEqual(glitch['pos'], initial_pos - 1)
        self.assertTrue(self.game.game_running)
    
    def test_move_glitches_game_over(self):
        """Testa game over quando glitch chega na posição 0"""
        test_challenge = {
            'wrong': 'printf("Hello")',
            'correct': 'printf("Hello");',
            'error': 'Falta ponto e vírgula',
            'explanation': 'Teste',
            'hint': 'Teste hint'
        }
        
        glitch = {
            'pos': 1,
            'language': 'c',
            'challenge': test_challenge,
            'alive': True
        }
        
        self.game.glitches.append(glitch)
        
        self.game.move_glitches()
        
        self.assertFalse(self.game.game_running)
    
    def test_leaderboard_operations(self):
        """Testa operações do leaderboard"""
        # Testa leaderboard vazio
        leaderboard = self.game.load_leaderboard()
        self.assertEqual(leaderboard, [])
        
        # Adiciona entrada
        self.game.add_to_leaderboard("TestPlayer", 100)
        
        # Verifica se foi salvo
        leaderboard = self.game.load_leaderboard()
        self.assertEqual(len(leaderboard), 1)
        self.assertEqual(leaderboard[0]['name'], "TestPlayer")
        self.assertEqual(leaderboard[0]['score'], 100)
        
        # Adiciona mais entradas para testar ordenação
        self.game.add_to_leaderboard("Player2", 150)
        self.game.add_to_leaderboard("Player3", 75)
        
        leaderboard = self.game.load_leaderboard()
        self.assertEqual(len(leaderboard), 3)
        self.assertEqual(leaderboard[0]['score'], 150)  # Maior score primeiro
        self.assertEqual(leaderboard[1]['score'], 100)
        self.assertEqual(leaderboard[2]['score'], 75)

class TestDebugnatorIntegration(unittest.TestCase):
    """Testes de integração"""
    
    def setUp(self):
        self.game = Debugnator()
    
    def test_complete_game_flow(self):
        """Testa fluxo completo de uma jogada"""
        # Spawn um glitch
        self.game.spawn_glitch()
        self.assertEqual(len(self.game.glitches), 1)
        
        glitch = self.game.glitches[0]
        correct_answer = glitch['challenge']['correct']
        
        # Responde corretamente
        result = self.game.check_answer(correct_answer)
        self.assertTrue(result)
        self.assertEqual(self.game.score, 10)
        self.assertFalse(glitch['alive'])
    
    def test_multiple_glitches_handling(self):
        """Testa gerenciamento de múltiplos glitches"""
        # Spawn múltiplos glitches
        for _ in range(3):
            self.game.spawn_glitch()
        
        self.assertEqual(len(self.game.glitches), 3)
        
        # Verifica que todos estão vivos
        alive_count = sum(1 for g in self.game.glitches if g['alive'])
        self.assertEqual(alive_count, 3)
        
        # Elimina um glitch
        first_glitch = self.game.glitches[0]
        correct_answer = first_glitch['challenge']['correct']
        self.game.check_answer(correct_answer)
        
        # Verifica que apenas um foi eliminado
        alive_count = sum(1 for g in self.game.glitches if g['alive'])
        self.assertEqual(alive_count, 2)

if __name__ == '__main__':
    unittest.main()