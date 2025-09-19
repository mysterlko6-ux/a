#!/usr/bin/env python3
"""
MCP Server para Debugnator - Fornece desafios de debugging via Model Context Protocol
"""

import json
import asyncio
from typing import Any, Dict, List
from mcp.server import Server
from mcp.types import Resource, Tool, TextContent

# Simulação de servidor MCP para demonstração
class DebugnatorMCPServer:
    def __init__(self):
        self.server = Server("debugnator-challenges")
        self.challenges_db = self._load_challenges()
        
        # Registra recursos e ferramentas
        self._register_resources()
        self._register_tools()
    
    def _load_challenges(self) -> Dict[str, List[Dict[str, Any]]]:
        """Carrega base de desafios expandida"""
        return {
            'c': [
                {
                    'id': 'c_001',
                    'wrong': 'printf("Hello World")',
                    'correct': 'printf("Hello World");',
                    'error': 'Falta ponto e vírgula',
                    'difficulty': 'easy',
                    'category': 'syntax'
                },
                {
                    'id': 'c_002', 
                    'wrong': 'if (x = 5)',
                    'correct': 'if (x == 5)',
                    'error': 'Usar == para comparação',
                    'difficulty': 'medium',
                    'category': 'operators'
                }
            ],
            'python': [
                {
                    'id': 'py_001',
                    'wrong': 'Print("Hello")',
                    'correct': 'print("Hello")',
                    'error': 'print com p minúsculo',
                    'difficulty': 'easy',
                    'category': 'case_sensitivity'
                },
                {
                    'id': 'py_002',
                    'wrong': 'if x == 5',
                    'correct': 'if x == 5:',
                    'error': 'Falta dois pontos',
                    'difficulty': 'easy',
                    'category': 'syntax'
                }
            ],
            'html': [
                {
                    'id': 'html_001',
                    'wrong': '<h1>Título<h1>',
                    'correct': '<h1>Título</h1>',
                    'error': 'Tag de fechamento incorreta',
                    'difficulty': 'easy',
                    'category': 'tags'
                },
                {
                    'id': 'html_002',
                    'wrong': '<img src="foto.jpg">',
                    'correct': '<img src="foto.jpg" alt="descrição">',
                    'error': 'Falta atributo alt',
                    'difficulty': 'medium',
                    'category': 'accessibility'
                }
            ]
        }
    
    def _register_resources(self):
        """Registra recursos disponíveis"""
        @self.server.list_resources()
        async def list_resources() -> List[Resource]:
            return [
                Resource(
                    uri="debugnator://challenges/all",
                    name="All Debugging Challenges",
                    mimeType="application/json"
                ),
                Resource(
                    uri="debugnator://challenges/c",
                    name="C Language Challenges", 
                    mimeType="application/json"
                ),
                Resource(
                    uri="debugnator://challenges/python",
                    name="Python Language Challenges",
                    mimeType="application/json"
                ),
                Resource(
                    uri="debugnator://challenges/html",
                    name="HTML Language Challenges",
                    mimeType="application/json"
                )
            ]
        
        @self.server.read_resource()
        async def read_resource(uri: str) -> str:
            if uri == "debugnator://challenges/all":
                return json.dumps(self.challenges_db, indent=2)
            elif uri.startswith("debugnator://challenges/"):
                language = uri.split("/")[-1]
                if language in self.challenges_db:
                    return json.dumps(self.challenges_db[language], indent=2)
            
            raise ValueError(f"Resource not found: {uri}")
    
    def _register_tools(self):
        """Registra ferramentas disponíveis"""
        @self.server.list_tools()
        async def list_tools() -> List[Tool]:
            return [
                Tool(
                    name="get_challenge",
                    description="Get a random debugging challenge",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "language": {
                                "type": "string",
                                "enum": ["c", "python", "html"],
                                "description": "Programming language for the challenge"
                            },
                            "difficulty": {
                                "type": "string", 
                                "enum": ["easy", "medium", "hard"],
                                "description": "Difficulty level"
                            }
                        }
                    }
                ),
                Tool(
                    name="validate_solution",
                    description="Validate a debugging solution",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "challenge_id": {
                                "type": "string",
                                "description": "Challenge identifier"
                            },
                            "solution": {
                                "type": "string",
                                "description": "Proposed solution"
                            }
                        },
                        "required": ["challenge_id", "solution"]
                    }
                ),
                Tool(
                    name="get_hint",
                    description="Get a hint for a specific challenge",
                    inputSchema={
                        "type": "object", 
                        "properties": {
                            "challenge_id": {
                                "type": "string",
                                "description": "Challenge identifier"
                            }
                        },
                        "required": ["challenge_id"]
                    }
                )
            ]
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            if name == "get_challenge":
                return await self._get_challenge(arguments)
            elif name == "validate_solution":
                return await self._validate_solution(arguments)
            elif name == "get_hint":
                return await self._get_hint(arguments)
            else:
                raise ValueError(f"Unknown tool: {name}")
    
    async def _get_challenge(self, args: Dict[str, Any]) -> List[TextContent]:
        """Retorna um desafio baseado nos critérios"""
        import random
        
        language = args.get("language", "python")
        difficulty = args.get("difficulty", "easy")
        
        if language not in self.challenges_db:
            return [TextContent(type="text", text="Language not supported")]
        
        # Filtra por dificuldade se especificada
        challenges = self.challenges_db[language]
        if difficulty:
            challenges = [c for c in challenges if c.get('difficulty') == difficulty]
        
        if not challenges:
            return [TextContent(type="text", text="No challenges found for criteria")]
        
        challenge = random.choice(challenges)
        
        result = {
            "challenge_id": challenge['id'],
            "language": language,
            "wrong_code": challenge['wrong'],
            "error_description": challenge['error'],
            "difficulty": challenge.get('difficulty', 'unknown'),
            "category": challenge.get('category', 'general')
        }
        
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    
    async def _validate_solution(self, args: Dict[str, Any]) -> List[TextContent]:
        """Valida uma solução proposta"""
        challenge_id = args["challenge_id"]
        solution = args["solution"]
        
        # Busca o desafio
        challenge = None
        for lang_challenges in self.challenges_db.values():
            for c in lang_challenges:
                if c['id'] == challenge_id:
                    challenge = c
                    break
        
        if not challenge:
            return [TextContent(type="text", text="Challenge not found")]
        
        is_correct = solution.strip() == challenge['correct'].strip()
        
        result = {
            "challenge_id": challenge_id,
            "is_correct": is_correct,
            "expected": challenge['correct'],
            "provided": solution
        }
        
        if is_correct:
            result["message"] = "Correct! Bug eliminated!"
        else:
            result["message"] = "Incorrect solution. Try again!"
        
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    
    async def _get_hint(self, args: Dict[str, Any]) -> List[TextContent]:
        """Fornece dica para um desafio"""
        challenge_id = args["challenge_id"]
        
        # Busca o desafio
        challenge = None
        for lang_challenges in self.challenges_db.values():
            for c in lang_challenges:
                if c['id'] == challenge_id:
                    challenge = c
                    break
        
        if not challenge:
            return [TextContent(type="text", text="Challenge not found")]
        
        # Gera dica baseada na categoria
        hints = {
            'syntax': "Check for missing punctuation or syntax elements",
            'operators': "Look at the operators being used - are they correct for the context?",
            'case_sensitivity': "Pay attention to uppercase and lowercase letters",
            'tags': "Verify that HTML tags are properly opened and closed",
            'accessibility': "Consider what attributes are needed for accessibility"
        }
        
        category = challenge.get('category', 'general')
        hint = hints.get(category, "Look carefully at the code structure and syntax")
        
        result = {
            "challenge_id": challenge_id,
            "hint": hint,
            "category": category
        }
        
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    
    async def run(self, transport_type: str = "stdio"):
        """Executa o servidor MCP"""
        if transport_type == "stdio":
            from mcp.server.stdio import stdio_server
            async with stdio_server() as (read_stream, write_stream):
                await self.server.run(read_stream, write_stream, 
                                    self.server.create_initialization_options())

# Cliente MCP para integração com o jogo
class DebugnatorMCPClient:
    def __init__(self, server_url: str = "stdio://debugnator-mcp"):
        self.server_url = server_url
        self.connected = False
    
    async def connect(self):
        """Conecta ao servidor MCP"""
        # Simulação de conexão
        self.connected = True
        return True
    
    async def get_challenge(self, language: str = "python", difficulty: str = "easy"):
        """Obtém desafio do servidor MCP"""
        if not self.connected:
            await self.connect()
        
        # Simulação de chamada MCP
        mock_response = {
            "challenge_id": f"{language}_001",
            "language": language,
            "wrong_code": 'Print("Hello")' if language == "python" else 'printf("Hello")',
            "error_description": "Case sensitivity error" if language == "python" else "Missing semicolon",
            "difficulty": difficulty,
            "category": "syntax"
        }
        
        return mock_response
    
    async def validate_solution(self, challenge_id: str, solution: str):
        """Valida solução via MCP"""
        if not self.connected:
            await self.connect()
        
        # Simulação de validação
        expected_solutions = {
            "python_001": 'print("Hello")',
            "c_001": 'printf("Hello");'
        }
        
        expected = expected_solutions.get(challenge_id, "")
        is_correct = solution.strip() == expected.strip()
        
        return {
            "challenge_id": challenge_id,
            "is_correct": is_correct,
            "expected": expected,
            "provided": solution,
            "message": "Correct! Bug eliminated!" if is_correct else "Incorrect solution. Try again!"
        }

if __name__ == "__main__":
    # Executa servidor MCP
    server = DebugnatorMCPServer()
    asyncio.run(server.run())