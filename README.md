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

https://github.com/luisocbritto/ProjetoWeb

---

## 4. Instruções de uso da aplicação

A aplicação está publicada online e pode ser acessada para avaliação sem necessidade de instalação.

### Acesso

- **Link de acesso:** https://asterraplanagem.onrender.com/login?next=/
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
   +-------------------+
   |                   |
   v                   v
Banco de dados      APIs externas
(PostgreSQL/SQLite)  (ViaCEP / OpenWeatherMap)
