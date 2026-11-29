# Módulo de Carrinho de Compras (TDD)

Pequeno módulo de software em Python para gerenciamento de carrinho de compras, validação de domínio e aplicação de cupons de desconto, desenvolvido estritamente com **Test-Driven Development (TDD)**.

## Tecnologias e Ferramentas

- **Linguagem:** Python 3
- **Testes Automatizados (TDD):** `pytest`
- **Documentação do Código-Fonte:** `pdoc` (Docstrings no padrão Google)
- **Versionamento:** Git e GitHub (integrados ao VS Code)

## Estrutura do Projeto

```text
tdd-carrinho-compras/
├── docs/                 # Documentação HTML gerada automaticamente pelo pdoc
├── src/
│   ├── __init__.py
│   └── carrinho.py       # Regras de negócio (Item e CarrinhoCompras)
├── tests/
│   ├── __init__.py
│   └── test_carrinho.py  # Suíte de testes unitários construída via TDD
├── pytest.ini            # Configuração de caminho para o pytest
├── requirements.txt      # Dependências do projeto
└── README.md
```

## Como Executar o Projeto e os Testes

1. Clone o repositório e acesse a pasta:
   ```bash
   git clone URL_DO_SEU_REPOSITORIO
   cd tdd-carrinho-compras
   ```
2. Crie e ative o ambiente virtual:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Execute a suíte de testes:
   ```bash
   pytest -v
   ```

## Como Gerar e Visualizar a Documentação do Código-Fonte

A documentação é gerada a partir das docstrings no padrão Google com a ferramenta `pdoc`.

- **Visualização rápida (servidor local):**
  ```bash
  pdoc src --docformat google
  ```
  Acesse `http://localhost:8080` no navegador.

- **Visualização estática (arquivos gerados):**
  Para regenerar os arquivos HTML na pasta `docs/`:
  ```bash
  pdoc src --docformat google -o docs
  ```
  Em seguida, abra `docs/index.html` diretamente no navegador.

## Fluxo de TDD e Commits

O histórico de commits segue *Conventional Commits* para rastrear cada etapa do ciclo **Red → Green → Refactor**:
- `test:` criação dos testes unitários antes da implementação (**Red**).
- `feat:` implementação mínima para satisfazer os testes (**Green**).
- `refactor:` melhoria estrutural mantendo a suíte verde (**Refactor**).
- `docs:` atualização da documentação de código e `README.md`.