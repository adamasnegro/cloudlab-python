# ☁️ CloudLab Python

Laboratório prático desenvolvido em Python durante a formação em **Computação em Nuvem**.

O projeto transforma exercícios acadêmicos de fundamentos de Python em uma aplicação organizada e contextualizada com **infraestrutura, servidores, redes e monitoramento básico**.

> Projeto educacional/portfolio: os recursos de infraestrutura são simulados localmente e não representam gerenciamento real de servidores em nuvem.

## 🎯 Objetivos

- Praticar fundamentos da linguagem Python.
- Aplicar estruturas de dados em cenários de infraestrutura.
- Utilizar NumPy para análise de métricas.
- Aplicar Programação Orientada a Objetos.
- Organizar um projeto Python de forma modular.
- Criar uma base que possa evoluir para API, Docker, CI/CD e cloud.

## 🧠 Conceitos praticados

- Variáveis, entrada e saída
- Condicionais e loops
- Funções
- Tratamento de exceções
- Listas, tuplas, sets e dicionários
- NumPy
- Classes, atributos e métodos
- Organização modular
- Simulação de servidores
- Monitoramento básico

## 🏗️ Estrutura

```text
cloudlab-python/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── fundamentos/
│   │   ├── __init__.py
│   │   ├── media_aluno.py
│   │   ├── numeros_pares.py
│   │   └── classificacao_notas.py
│   ├── estruturas/
│   │   ├── __init__.py
│   │   └── estruturas_dados.py
│   ├── analise/
│   │   ├── __init__.py
│   │   └── analise_acessos.py
│   └── infraestrutura/
│       ├── __init__.py
│       └── servidor.py
└── docs/
    └── arquitetura.md
```

## 🚀 Requisitos

- Python 3.10 ou superior
- pip
- Git

## ⚙️ Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/cloudlab-python.git
cd cloudlab-python
```

### 2. Crie o ambiente virtual

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## ▶️ Executando

A partir da raiz do projeto:

```bash
python -m src.main
```

O menu permite acessar os módulos do laboratório.

## ☁️ Módulos

### Fundamentos

**Média do aluno**
- entrada de notas;
- cálculo de média;
- situação acadêmica.

**Números pares**
- utilização de `for`;
- operador módulo;
- geração de números pares.

**Classificação de notas**
- validação de entrada;
- `while`;
- condicionais;
- tratamento de `ValueError`.

### Estruturas de dados

O projeto demonstra:

| Estrutura | Exemplo |
|---|---|
| Lista | conjunto de servidores |
| Tupla | IP e máscara |
| Set | portas únicas |
| Dicionário | configuração de servidor |

### Análise com NumPy

São calculados:

- total de acessos;
- média;
- maior valor;
- menor valor;
- acessos multiplicados por dois.

### Infraestrutura

A classe `Servidor` simula:

- nome;
- sistema operacional;
- endereço IP;
- status;
- inicialização;
- desligamento.

## 🧪 Execução rápida dos módulos

```bash
python -m src.fundamentos.media_aluno
python -m src.fundamentos.numeros_pares
python -m src.fundamentos.classificacao_notas
python -m src.estruturas.estruturas_dados
python -m src.analise.analise_acessos
python -m src.infraestrutura.servidor
```

## 🔭 Próximas evoluções

- [ ] Testes automatizados com pytest
- [ ] Persistência de dados
- [ ] API REST com FastAPI
- [ ] Health check de servidores
- [ ] Métricas de CPU, memória e disco
- [ ] Logs estruturados
- [ ] Docker
- [ ] Docker Compose
- [ ] GitHub Actions
- [ ] Banco de dados
- [ ] Deploy em ambiente cloud

## 📚 Origem

Projeto desenvolvido a partir de exercícios acadêmicos da formação em **Computação em Nuvem**, posteriormente reorganizados e refatorados para estudo, prática e portfólio.

## 👨‍💻 Autor

**Adamas Negro**

Estudante de Computação em Nuvem.

---
Projeto educacional desenvolvido para demonstrar evolução prática em Python e fundamentos relacionados à infraestrutura em nuvem.
