# GameMaker Toolbox

Uma ferramenta de automação robusta para desenvolvedores GameMaker, focada em organização de projetos, pesquisa de referências visuais e geração de conceitos através de Inteligência Artificial.

## 🚀 Funcionalidades

1.  **Scaffolding Automatizado:** Criação instantânea da estrutura de pastas padrão do GameMaker no sistema de arquivos e injeção automática no arquivo `.yyp`.
2.  **Gerador de Moodboards:** Pesquisa automatizada por múltiplos termos com download e montagem de um painel de referências (grid) em um único arquivo de imagem.
3.  **Conceitos Core com IA:** Geração de artes conceituais exclusivas via Pollinations AI, com prompts otimizados para o estilo *pixel art* e enquadramento *widescreen* (16:9).
4.  **Arquitetura Modular:** Projeto estruturado com Orientação a Objetos (OOP), separando lógica de busca, processamento de imagem e interface.
5.  **Sistema de Logs:** Monitoramento de execuções e erros utilizando o módulo `logging` nativo.

## 🛠️ Tecnologias e Bibliotecas

-   **Python 3.12+**
-   **[uv](https://github.com/astral-sh/uv):** Gerenciador de pacotes e ambientes ultrarápido.
-   **Pillow (PIL):** Processamento, redimensionamento e colagem de imagens.
-   **ddgs:** Interface de busca para o DuckDuckGo (imagens).
-   **Requests:** Comunicação com APIs de imagem e IA.

## 📂 Estrutura do Projeto

```text
gm_toolbox/
├── main.py                 # Interface de Menu Principal (Ponto de Entrada)
├── modules/
│   ├── __init__.py         # Inicializador de pacote
│   ├── scaffolder.py       # Gestão de pastas e manipulação de JSON (.yyp)
│   ├── moodboard_gen.py    # Scraping e montagem de painéis de referência
│   └── ai_concept_gen.py   # Geração de conceitos artísticos via IA
└── README.md               # Documentação do projeto
```

## 📦 Instalação
- Certifique-se de ter o uv instalado em sua máquina.

- Clone ou copie o projeto para uma pasta local.

- Instale as dependências automaticamente:

    ```bash
    uv sync
    ```

- Ou, caso prefira instalar manualmente no seu ambiente:

    ```bash
    uv add ddgs requests pillow
    ```

## 🎮 Como Usar
Para iniciar o assistente, execute o arquivo principal na raiz do projeto:

```bash
uv run main.py
Opções do Menu:
```

[1] Estruturar Pastas: Organiza o Asset Browser do seu projeto GameMaker.

[2] Gerar Moodboard: Cria um painel .jpg com referências visuais baseadas em seus termos.

[3] Executar Ambos: Realiza o scaffolding e gera o moodboard em sequência.

[4] Gerar Core Concept: Gera uma imagem conceitual única e detalhada usando IA.

## 🧠 Customização de IA
- O módulo de IA (ai_concept_gen.py) utiliza um motor de otimização de prompts para garantir que os resultados sigam a estética do seu jogo:

- Câmera: Formato 1:1 com comandos de enquadramento para evitar cortes no cenário.

<br>

*Desenvolvido para automatizar as tarefas repetitivas e focar no que importa: a criação do jogo.*
