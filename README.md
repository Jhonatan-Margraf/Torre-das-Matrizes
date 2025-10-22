# Torre das Matrizes

Bem-vindo à **Torre do Conhecimento Aventureiro**!  
Neste jogo interativo em Python, você embarca em uma aventura guiada pelo guardião Merlin, enfrentando desafios sobre matrizes. Cada resposta correta concede pontos, enquanto erros custam vidas.

---

## Como Jogar

1. Você começa com **3 vidas** e **0 pontos**.
2. O jogo apresenta uma série de perguntas sobre matrizes.
3. Escolha a alternativa correta digitando **A**, **B**, **C** ou **D**.
4. Respostas corretas aumentam sua pontuação, enquanto respostas incorretas reduzem suas vidas.
5. Se suas vidas chegarem a **0**, o jogo termina.

---

## Requisitos

- Python 3.x
- Terminal que suporte cores ANSI (para exibição de cores e efeitos)

---

## Funcionalidades

- **Print lento**: todas as mensagens são exibidas lentamente para dar efeito de narração.
- **Sistema de vidas e pontos**: erros diminuem vidas e acertos aumentam pontos.
- **Desafios progressivos**: cada andar da torre apresenta perguntas de complexidade crescente sobre matrizes.
- **Narrativa interativa**: o jogador é guiado por uma história com elementos visuais e texto descritivo.
- **ASCII art**: utiliza imagens em ASCII para criar atmosfera imersiva.

---

## Estrutura do Jogo

1. **Primeiro Andar**: Visualização de Matrizes  
   - Identificar tipos de matrizes: triangular superior, triangular inferior e transposta.
   - Cada acerto vale 50 pontos.

2. **Segundo Andar**: Charadas em Matriz  
   - Perguntas sobre propriedades de matrizes: quadrada, retangular e zero.
   - Cada acerto vale 50 pontos.

3. **Terceiro Andar**: (em desenvolvimento)  
   - Continuação da narrativa e novos desafios sobre matrizes.

---

## Exemplo de Perguntas

**Pergunta 1:**  
| 1 2 3 |
| 0 5 6 |
| 0 0 9 |

yaml
Copiar código
Qual tipo de matriz é essa?

- A) Matriz triangular inferior  
- B) Matriz transposta  
- C) Matriz triangular superior ✅  
- D) Matriz nula  

---

**Pergunta 2:**  
| 1 0 0 |
| 2 3 0 |
| 4 5 6 |

yaml
Copiar código
Qual tipo de matriz é essa?

- A) Matriz triangular inferior ✅  
- B) Matriz transposta  
- C) Matriz triangular superior  
- D) Matriz nula  

---

**Pergunta 3:**  
Matriz A: | 1 2 |
| 3 4 |
| 5 6 |

Matriz B: | 1 2 3 |
| 4 5 6 |

yaml
Copiar código
A matriz B foi obtida da matriz A por qual operação?

- A) Soma  
- B) Transposição ✅  
- C) Inversão  
- D) Multiplicação por escalar  

---

## Como Rodar

1. Clone o repositório ou baixe o arquivo `.py`.
2. No terminal, execute:

```bash
python torre_das_matrizes.py
