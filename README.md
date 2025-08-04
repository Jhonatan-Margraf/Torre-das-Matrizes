# 🐉 Torre do Conhecimento – Jogo de Matrizes (Console)

## ✨ Enredo

Você é teletransportado até a Torre do Conhecimento, guardada por Merlin e desafiada por uma coruja falante. Cada andar apresenta enigmas sobre matrizes (triangular superior/inferior, quadrada, retangular, matriz zero etc.). Responda corretamente para ganhar pontos — acerte todas, avance nos andares; erre demais e... o dragão de Merlin estará à sua espera!

## 🤖 Como funciona (fluxo geral)

1. **Mensagem de boas-vindas**, ASCII art cenário do dragão/Merlin.  
2. Escolha inicial:  
   - 1) Começar  
   - 2) Desistir → fim do jogo  
3. Para cada pergunta:  
   - Exibe a matriz como desafio  
   - Mostra alternativas A–D  
   - Recebe resposta do usuário (valida formatação)  
   - Atualiza `Pontos` (+50 por acerto) ou decrementa `Vidas`  
   - Chama `MostrarVidas()` para exibir o status  
4. Se `Vidas <= 0`, game over (dragão come você).  
5. Se completar o andar, narrativa mística teleporta você para o próximo desafio.

## 🧮 Perguntas atuais

- **Andar 1**:  
  - *Matriz triangular superior*  
  - *Matriz triangular inferior*  
  - *Operação de transposição*

- **Andar 2 (até o momento)**:  
  - *Matriz quadrada*  
  - *Matriz retangular*  
  - *Matriz zero*

## 🧩 Como executar

- Salve todo o código em um arquivo `.py` (por exemplo: `torre_matrizes.py`).  
- Certifique-se de que Python (3.x) e terminal/console suportem códigos ANSI (cores).  
- Execute via terminal:  
  ```bash
  python torre_matrizes.py
