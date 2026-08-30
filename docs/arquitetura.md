# Arquitetura do CloudLab Python

## Visão atual

O projeto utiliza uma arquitetura modular simples:

```text
                    CloudLab Python
                          |
                       main.py
                          |
       +------------------+------------------+
       |                  |                  |
  Fundamentos        Estruturas          Análise
       |                  |                  |
  Python básico     Dados de infra       NumPy
       |
       +------------------+
                          |
                    Infraestrutura
                          |
                       Servidor
```

## Responsabilidades

### `fundamentos/`
Exercícios de lógica e fundamentos da linguagem Python.

### `estruturas/`
Demonstração de estruturas de dados utilizando objetos relacionados a infraestrutura.

### `analise/`
Processamento de métricas utilizando NumPy.

### `infraestrutura/`
Modelagem de servidores através de Programação Orientada a Objetos.

### `main.py`
Ponto de entrada e menu principal da aplicação.

## Evolução planejada

A arquitetura foi mantida simples para acompanhar a evolução acadêmica. Futuramente pode ser expandida para:

```text
Cliente
   |
   v
API REST
   |
   v
Serviço Python
   |
   +------> Banco de dados
   |
   +------> Monitoramento
   |
   +------> Logs
   |
   v
Docker
   |
   v
Cloud
```

O objetivo é transformar gradualmente o laboratório acadêmico em um projeto demonstrativo de desenvolvimento e infraestrutura em nuvem.
