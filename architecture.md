# Arquitetura do Debugnator

```mermaid
graph TD
    A[Jogador] --> B[Debugnator Class]
    B --> C[Game Loop]
    C --> D[Spawn Glitches]
    C --> E[Display Game]
    C --> F[Process Input]
    C --> G[Move Glitches]
    
    D --> H[Challenge Database]
    H --> I[C Challenges]
    H --> J[Python Challenges]
    H --> K[HTML Challenges]
    
    F --> L[Check Answer]
    F --> M[Show Hint]
    F --> N[Skip Glitch]
    
    B --> O[Leaderboard System]
    O --> P[Load Scores]
    O --> Q[Save Scores]
    O --> R[JSON File]
    
    E --> S[Terminal Interface]
    S --> T[ASCII Art]
    S --> U[Game Status]
    S --> V[Glitch Display]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style H fill:#fff3e0
    style O fill:#e8f5e8
    style S fill:#fce4ec
```

## Componentes Principais

### 1. Debugnator Class
- **Responsabilidade**: Controlador principal do jogo
- **Atributos**: Score, tempo, dicas, glitches ativos
- **Métodos**: Inicialização, loop principal, gerenciamento de estado

### 2. Challenge Database
- **Estrutura**: Dicionário com 3 linguagens (C, Python, HTML)
- **Conteúdo**: 12+ desafios por linguagem
- **Formato**: wrong/correct/error/explanation/hint

### 3. Game Loop
- **Frequência**: Tempo real com timer de 60s
- **Ações**: Spawn glitches, processar input, mover elementos
- **Condições**: Tempo esgotado ou sistema crashado

### 4. Leaderboard System
- **Persistência**: JSON file (debugnator_leaderboard.json)
- **Capacidade**: Top 10 jogadores
- **Dados**: Nome, score, timestamp

### 5. Terminal Interface
- **Display**: ASCII art e emojis
- **Interação**: Input de texto para correções
- **Feedback**: Visual e textual em tempo real