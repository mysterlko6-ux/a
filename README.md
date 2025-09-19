# 🚀 DEBUGNATOR - O Caçador de Bugs 🐛

Um jogo educativo revolucionário onde você entra dentro do próprio programa para caçar glitches!

## 📖 História

Você é um **programador experiente** que descobriu uma forma revolucionária de debugar código: **ENTRAR DENTRO DO PRÓPRIO PROGRAMA!**

Como um **DEV MANEIRO** 🧑‍💻, você se materializou dentro do sistema para enfrentar os temidos **GLITCHES** 🐛 - bugs que ganharam vida e estão corrompendo seu código precioso!

## ⚔️ Sua Missão

- Elimine os glitches corrigindo os códigos bugados
- Você tem apenas **60 segundos** antes do sistema crashar
- Use suas habilidades de debugging para salvar o programa!

## 🎮 Como Jogar

1. Execute o jogo:
```bash
python debugnator.py
```

2. **Mecânica**:
   - ⏰ **Timer de 1 minuto** - Sistema em colapso iminente!
   - 🐛 Glitches aparecem com códigos corrompidos em **C**, **Python** ou **HTML**
   - ✅ Digite o código corrigido para eliminar o glitch (+10 pontos)
   - 💡 Use `hint` para dicas de debugging (máximo 3)
   - ⏭️ Use `skip` para ignorar glitches (-5 segundos de penalidade)
   - 📚 Análises detalhadas aparecem quando você erra ou pula
   - 🏆 Hall da Fama com top 10 debuggers

## 🔧 Comandos Durante o Debug

- **Digite o código corrigido** - Para eliminar glitches
- **`hint`** - Receber dica de debugging (máximo 3)
- **`skip`** - Ignorar glitch atual (penalidade: -5 segundos)
- **`quit`** - Sair do sistema

## 🐛 Tipos de Glitches (Banco de Dados Expandido)

### C - Glitches de Sistema (12+ variações)
- **Sintaxe**: Ponto e vírgula, vírgulas em printf
- **Operadores**: Atribuição vs comparação, operadores lógicos
- **Declarações**: Tipos de variáveis, arrays para strings
- **Estruturas**: Loops infinitos, switch sem break
- **Exemplo**: `printf("Hello World")` → `printf("Hello World");`

### Python - Glitches de Script (12+ variações)
- **Case Sensitivity**: print, if, for, métodos
- **Dois Pontos**: if, for, while, def, try
- **Indentação**: Blocos de código, funções
- **Operadores**: Comparações, strings
- **Exemplo**: `Print("Hello")` → `print("Hello")`

### HTML - Glitches de Interface (12+ variações)
- **Tags**: Fechamento, capitalização, semântica
- **Atributos**: alt, title, name, aspas
- **Aninhamento**: Ordem correta de fechamento
- **Estrutura**: Tabelas, formulários
- **Exemplo**: `<h1>Título<h1>` → `<h1>Título</h1>`

## 🎯 Sistema de Pontuação

- **+10 pontos** por glitch eliminado
- **Penalidades** por pular glitches (-5 segundos)
- **Hall da Fama** para competição entre debuggers

## 💡 Sistema de Dicas de Debug

- Máximo de **3 dicas** por sessão
- Dicas progressivas que orientam sem dar a resposta
- Exemplo: "Para comparar valores, você precisa de dois sinais de igual..."

## 📚 Feedback Educativo Avançado

- **Análises detalhadas** quando você erra ou pula
- **Contexto técnico** sobre cada tipo de bug
- **Diferenças entre linguagens** destacadas
- **Boas práticas** de programação

## ⏰ Pressão do Sistema

- **60 segundos** antes do colapso total
- Desenvolve **agilidade** na identificação de bugs
- **Penalidades** simulam consequências reais

## 🏆 Hall da Fama dos Debuggers

- **Top 10** melhores debuggers
- **Nome, score e timestamp** de cada sessão
- **Motivação** para melhorar continuamente
- **Arquivo persistente** (debugnator_leaderboard.json)

## 🎓 Conceitos de Programação Abordados

### Debugging Fundamental
- **Identificação rápida** de erros de sintaxe
- **Diferenças entre linguagens** (C, Python, HTML)
- **Padrões comuns** de bugs
- **Boas práticas** de codificação

### Habilidades Desenvolvidas
- **Agilidade** na correção de código
- **Atenção aos detalhes** sintáticos
- **Conhecimento multi-linguagem**
- **Pressão temporal** (simulando ambiente real)

## 🎯 Público-Alvo

**Estudantes de Ensino Médio e Superior** que estão:
- Aprendendo **sintaxe básica** de múltiplas linguagens
- Desenvolvendo **habilidades de debugging**
- Praticando **identificação rápida** de erros
- Competindo para **melhorar engajamento**

## 🚀 Diferenciais do Debugnator

- **Narrativa imersiva** - Você é o herói dentro do programa
- **Banco de dados expandido** - 36+ desafios únicos
- **Múltiplas linguagens** - C, Python e HTML
- **Sistema competitivo** - Hall da fama motivacional
- **Feedback educativo** - Aprenda com cada erro

Entre no sistema e torne-se o **DEBUGNATOR** supremo! 🧑‍💻🚀🐛

## 📸 Screenshot do Jogo

![Debugnator em ação](screenshot.png)
*O Debugnator em ação caçando glitches no sistema!*

## 🤖 Prompts Utilizados com Amazon Q Developer

### Prompts de Desenvolvimento:

1. **Criação do conceito inicial:**
   ```
   Crie um jogo educativo em Python onde o jogador é um programador que entra dentro do código para caçar bugs. O jogo deve ter:
   - Timer de 60 segundos
   - Desafios de debugging em C, Python e HTML
   - Sistema de pontuação
   - Hall da fama
   ```

2. **Expansão do banco de dados de desafios:**
   ```
   Expanda o banco de dados de desafios para incluir pelo menos 12 variações para cada linguagem (C, Python, HTML), cobrindo:
   - Erros de sintaxe comuns
   - Problemas de indentação
   - Operadores incorretos
   - Tags HTML malformadas
   ```

3. **Sistema de dicas e feedback:**
   ```
   Implemente um sistema de dicas progressivas e feedback educativo detalhado que:
   - Forneça até 3 dicas por sessão
   - Mostre explicações quando o jogador erra ou pula
   - Inclua contexto técnico sobre cada tipo de bug
   ```

4. **Interface e experiência do usuário:**
   ```
   Melhore a interface do jogo com:
   - Arte ASCII e emojis temáticos
   - Narrativa imersiva de "entrar no código"
   - Sistema de leaderboard persistente
   - Feedback visual claro para ações do jogador
   ```

5. **Otimização e polimento:**
   ```
   Otimize o código para:
   - Melhor organização das classes e métodos
   - Tratamento de erros robusto
   - Performance suave do gameplay
   - Documentação clara do código
   ```

## 🏷️ Tags

- `q-developer-quest-tdc-2025`
- `educational-game`
- `debugging`
- `python`
- `programming-education`