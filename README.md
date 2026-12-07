# Gestão As Terraplanagem

Sistema web para gestão operacional de máquinas e obras de terraplanagem.

![Status](https://img.shields.io/badge/status-fase_2_em_andamento-blue)
![Versão](https://img.shields.io/badge/vers%C3%A3o-1.1.0-blue)
![Licença](https://img.shields.io/badge/licen%C3%A7a-acad%C3%AAmica-lightgrey)

## Informações do projeto

- **Instituição:** UniCEUB - Centro Universitário de Brasília
- **Curso:** Análise e Desenvolvimento de Sistemas
- **Disciplina:** Desenvolvimento Web (Python + Django)
- **Semestre:** 2026.2
- **Professor:** Felippe Pires Ferreira
- **Status:** Publicado em ambiente de testes no Render / Fase 2

---

## Sumário

1. [Descrição do projeto](#1-descrição-do-projeto)
2. [Funcionalidades](#2-funcionalidades)
3. [Demonstração](#3-demonstração)
4. [Instruções de uso da aplicação](#4-instruções-de-uso-da-aplicação)
5. [Tecnologias utilizadas](#5-tecnologias-utilizadas)
6. [Arquitetura](#6-arquitetura)
7. [Organização dos diretórios](#7-organização-dos-diretórios)
8. [Participantes](#8-participantes)
9. [Como executar](#9-como-executar)
10. [Configuração](#10-configuração)
11. [Testes](#11-testes)
12. [Uso de inteligência artificial](#12-uso-de-inteligência-artificial)
13. [Contribuição e fluxo de trabalho](#13-contribuição-e-fluxo-de-trabalho)
14. [Histórico de versões](#14-histórico-de-versões)
15. [Limitações e próximos passos](#15-limitações-e-próximos-passos)
16. [Licença e contato](#16-licença-e-contato)

---

## 1. Descrição do projeto

A gestão de serviços de terraplanagem envolve o acompanhamento de máquinas, horas trabalhadas, manutenções e obras. O controle dessas informações de forma manual pode dificultar o acompanhamento das atividades e gerar problemas no controle de horas e manutenções.

O **Gestão Ás Terraplanagem** é uma aplicação web desenvolvida em **Python e Django** para auxiliar no controle dessas informações.

O sistema permite registrar máquinas, obras, horas trabalhadas e ordens de serviço, além de disponibilizar informações de clima e endereço por meio de APIs externas.

A aplicação também possui uma API REST desenvolvida com **Django REST Framework (DRF)**.

### Objetivos

O objetivo principal é desenvolver uma aplicação para auxiliar no controle de máquinas e atividades realizadas em obras de terraplanagem.

Entre os principais objetivos estão:

- Registrar o horímetro inicial e final das máquinas.
- Controlar as horas trabalhadas em cada obra.
- Acompanhar manutenções preventivas e corretivas.
- Cadastrar clientes e obras.
- Buscar automaticamente dados de endereço através do CEP.
- Consultar informações climáticas dos locais das obras.
- Disponibilizar uma API REST para acesso aos dados.

### Público-alvo

O sistema foi pensado para os seguintes usuários:

- **Engenheiros e gerentes de obras:** acompanhamento das obras e equipamentos.
- **Apontadores e operadores:** registro das horas trabalhadas.
- **Mecânicos e responsáveis pela frota:** controle das ordens de serviço.
- **Clientes:** consulta de informações e relatórios relacionados às horas trabalhadas.

---

## 2. Funcionalidades

| Funcionalidade             | Descrição                                           | Status       |
| -------------------------- | --------------------------------------------------- | ------------ |
| Autenticação               | Login, logout e controle de usuários                | Implementada |
| Gestão de clientes e obras | Cadastro e gerenciamento de obras                   | Implementada |
| Gestão de frota            | Cadastro e acompanhamento das máquinas              | Implementada |
| Horímetro                  | Registro das horas iniciais e finais das máquinas   | Implementada |
| Ordens de serviço          | Registro de manutenções preventivas e corretivas    | Implementada |
| ViaCEP                     | Preenchimento automático de endereço através do CEP | Implementada |
| OpenWeatherMap             | Consulta das condições climáticas                   | Implementada |
| API REST                   | Endpoints para acesso aos dados do sistema          | Implementada |

### Requisitos não funcionais

- **Desempenho:** os endpoints da API devem responder de forma ágil para uso operacional.
- **Segurança:** utilização de autenticação JWT / sessão, variáveis sensíveis em variáveis de ambiente e verificações SAST/DAST.
- **Usabilidade:** interface responsiva para utilização em computadores e celulares.
- **Deploy:** build automatizado em ambiente web (`build.sh` / Gunicorn / WhiteNoise).

---

## 3. Demonstração

As evidências de testes e telas do sistema estão em `docs/testes/evidencias/` e os ativos visuais em `img/` e `static/`.

| Tela / Evidência   | Descrição                                                 |
| ------------------ | --------------------------------------------------------- |
| Acesso e login     | Fluxo de autenticação e proteção de rotas sem login       |
| Cadastro e edição  | Gestão de obras, validações e consulta de CEP             |
| Relatório          | Visualização em tela e impressão/PDF                      |
| API REST           | Testes de autenticação, filtros, paginação e proteção     |

Repositório:

[https://github.com/luisocbritto/ProjetoWeb](https://github.com/luisocbritto/ProjetoWeb)

---

## 4. Instruções de uso da aplicação

A aplicação está publicada online e pode ser acessada para avaliação sem necessidade de instalação.

### Acesso

- **Link de acesso:** [https://asterraplanagem.onrender.com/login?next=/](https://asterraplanagem.onrender.com/login?next=/)
- **Login:** `avaliador`
- **Senha:** informada diretamente ao professor durante a avaliação/apresentação

### Passo a passo

1. Acesse o link acima pelo navegador.
2. Informe o login e a senha de avaliação e clique em entrar.
3. Após a autenticação, o sistema abrirá o painel principal, com as informações gerais da frota e das obras.
4. Utilize o menu de navegação para acessar os módulos do sistema.

> **Observação:** a aplicação está hospedada em um plano gratuito do Render. Após um período sem acessos, o servidor pode entrar em repouso e a primeira requisição pode levar cerca de 1 minuto para carregar. Aguarde e, se necessário, atualize a página.

---

## 5. Tecnologias utilizadas

| Categoria       | Tecnologia                                  |
| --------------- | ------------------------------------------- |
| Linguagem       | Python 3.11+                                |
| Backend         | Django / Django REST Framework              |
| Frontend        | HTML5, CSS, JavaScript                      |
| Banco de dados  | PostgreSQL (produção) / SQLite              |
| Servidor WSGI   | Gunicorn / WhiteNoise                       |
| Testes          | Testes automatizados e evidências manuais  |
| Segurança       | Bandit, pip-audit, Django check, OWASP ZAP  |
| Versionamento   | Git / GitHub                                |
| APIs externas   | ViaCEP / OpenWeatherMap                      |

---

## 6. Arquitetura

A aplicação utiliza o padrão **MVT (Model-View-Template)** do Django em conjunto com endpoints REST via **Django REST Framework**.

```text
Usuário / Cliente API
   |
   v
Render / Gunicorn + WhiteNoise
   |
   v
Aplicação Django (`projeto` + `terrasebritas`)
   |
   +-----------------------+
   |                       |
   v                       v
Banco de dados          APIs externas
(PostgreSQL/SQLite)     (ViaCEP / OpenWeatherMap)
```

---

## 7. Organização dos diretórios

```text
.
├── README.md
├── INSTRUCOES.md
├── .env.example
├── .gitattributes
├── .gitignore
├── build.sh
├── manage.py
├── requirements.txt
│
├── docs/
│   ├── arquitetura/
│   │   └── especificacao-arquitetura.md
│   ├── banco-de-dados/
│   │   └── modelo-de-dados
│   ├── casos-de-uso/
│   │   └── especificacoes-casos-de-uso.md
│   ├── modelagem/
│   │   ├── Planejamento da Fase 2
│   │   ├── Plano de Integração com APIs
│   │   ├── contrato Inicial da API
│   │   └── prototipos
│   ├── seguranca/
│   │   ├── relatorio-seguranca.md
│   │   ├── dast/
│   │   └── sast/
│   ├── testes/
│   │   └── evidencias/
│   └── visao/
│       └── documento-de-visao.md
│
├── img/
├── projeto/
├── static/
├── templates/
└── terrasebritas/
```

### Principais arquivos e diretórios

| Arquivo / Diretório | Descrição                                                             |
| ------------------- | --------------------------------------------------------------------- |
| `README.md`         | Documentação principal do projeto                                     |
| `INSTRUCOES.md`     | Instruções complementares do projeto                                  |
| `build.sh`          | Script de build/deploy utilizado na publicação                        |
| `projeto/`          | Configurações centrais (`settings.py`, `urls.py`, WSGI/ASGI)         |
| `terrasebritas/`    | App principal (models, views, serializers, admin, commands, testes)   |
| `templates/`        | Templates HTML da aplicação web                                       |
| `static/` e `img/`  | Arquivos estáticos (CSS, imagens)                                    |
| `docs/`             | Documentação, modelagem, testes e relatórios de segurança             |

---

## 8. Participantes

| Nome                        | Matrícula | Função                                                        |
| --------------------------- | --------: | ------------------------------------------------------------- |
| João Lucas Trindade Diniz   |  22605421 | Coordenação, Backend, Modelagem de Dados, API REST e Testes   |
| Cauã Medeiros Alegre        |  22553411 | Backend, lógica de horímetro e manutenções                    |
| Luís Otávio Da Costa Britto |  22553336 | Frontend, Templates Django, integrações de API e documentação |

---

## 9. Como executar

### Pré-requisitos

- Git
- Python 3.11+ (e ambiente virtual `.venv`)

### Clonar o projeto

```bash
git clone https://github.com/luisocbritto/ProjetoWeb.git
cd ProjetoWeb
```

### Configurar o ambiente

Crie e ative o ambiente virtual, instale as dependências e configure o `.env` a partir do `.env.example`:

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

### Executar migrações e servidor local

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## 10. Configuração

As principais variáveis utilizadas pela aplicação são:

| Variável              | Obrigatória | Descrição                              |
| --------------------- | ----------- | -------------------------------------- |
| `SECRET_KEY`          | Sim         | Chave de segurança do Django           |
| `DEBUG`               | Sim         | Define o modo de depuração             |
| `DATABASE_URL`        | Sim         | URL de conexão com o banco de dados    |
| `OPENWEATHER_API_KEY` | Sim         | Chave de acesso à API OpenWeatherMap   |

As credenciais reais não devem ser versionadas no repositório.

---

## 11. Testes

Para executar os testes automatizados da aplicação:

```bash
python manage.py test
```

Além dos testes automatizados em `terrasebritas/tests.py`, há evidências de testes funcionais e da API em `docs/testes/evidencias/` e verificações estáticas/dinâmicas em `docs/seguranca/`.

---

## 12. Uso de inteligência artificial

Durante o desenvolvimento do projeto foram utilizadas ferramentas de inteligência artificial como apoio em algumas atividades.

### Ferramentas utilizadas

- ChatGPT
- Google Gemini
- Claude

### Utilização

As ferramentas foram utilizadas principalmente para:

- Revisão de textos;
- Formatação de documentos Markdown;
- Auxílio na elaboração e organização de documentação;
- Apoio técnico em consultas e revisões de código e testes.

As decisões relacionadas às regras de negócio, arquitetura, modelagem do banco de dados e implementação das principais funcionalidades foram realizadas pela equipe.

---

## 13. Contribuição e fluxo de trabalho

O desenvolvimento segue na branch `main` no GitHub, com atualização contínua e deploy automático no Render.

Os commits seguem o padrão:

```text
feat: adiciona nova funcionalidade
fix: corrige problema
docs: atualiza documentação
```

---

## 14. Histórico de versões

| Versão | Data       | Descrição                                                              |
| ------ | ---------- | ---------------------------------------------------------------------- |
| 1.1.0  | 06/12/2026 | Atualizações da Fase 2, deploy e relatórios de segurança (SAST e DAST) |
| 1.0.0  | 04/10/2026 | Entrega da Fase 1, documentação, arquitetura, modelo ER e endpoints da API |
| 0.1.0  | 20/09/2026 | Estrutura inicial do projeto                                           |

---

## 15. Limitações e próximos passos

### Limitações atuais

Atualmente, algumas funcionalidades dependem de conexão com a internet (como consultas a APIs externas e acesso ao ambiente publicado no plano gratuito do Render).

### Próximos passos

- Expandir cobertura de testes automatizados e cenários autenticados no DAST.
- Evoluir funcionalidades operacionais e de relatórios conforme a Fase 2.

---

## 16. Licença e contato

### Licença

Projeto desenvolvido para fins acadêmicos no UniCEUB.

### Documentação

- [Documento de Visão](docs/visao/documento-de-visao.md)
- [Casos de Uso](docs/casos-de-uso/especificacoes-casos-de-uso.md)
- [Arquitetura](docs/arquitetura/especificacao-arquitetura.md)
- [Modelo de Dados](docs/banco-de-dados/modelo-de-dados)
- [Decisões da Fase 2](docs/decisoes-fase2.md)
- [Relatório de Segurança (SAST e DAST)](docs/seguranca/relatorio-seguranca.md)

### Contato

luis.britto@sempreceub.com
caua.medeiros@sempreceub.com
joao.diniz19@sempreceub.com
Issues: GitHub Issues