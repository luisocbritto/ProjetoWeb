# Gestão Ás Terraplanagem

Sistema web para gestão operacional de máquinas e obras de terraplanagem.

![Status](https://img.shields.io/badge/status-em_desenvolvimento-yellow)
![Versão](https://img.shields.io/badge/vers%C3%A3o-1.0.0-blue)
![Licença](https://img.shields.io/badge/licen%C3%A7a-acad%C3%AAmica-lightgrey)

## Informações do projeto

- **Instituição:** UniCEUB - Centro Universitário de Brasília
- **Curso:** Análise e Desenvolvimento de Sistemas
- **Disciplina:** Desenvolvimento Web (Python + Django)
- **Semestre:** 2026.2
- **Professor:** Felippe Pires Ferreira
- **Status:** Em desenvolvimento

---

## Sumário

1. [Descrição do projeto](#1-descrição-do-projeto)
2. [Funcionalidades](#2-funcionalidades)
3. [Demonstração](#3-demonstração)
4. [Tecnologias utilizadas](#4-tecnologias-utilizadas)
5. [Arquitetura](#5-arquitetura)
6. [Organização dos diretórios](#6-organização-dos-diretórios)
7. [Participantes](#7-participantes)
8. [Como executar](#8-como-executar)
9. [Configuração](#9-configuração)
10. [Testes](#10-testes)
11. [Uso de inteligência artificial](#11-uso-de-inteligência-artificial)
12. [Contribuição e fluxo de trabalho](#12-contribuição-e-fluxo-de-trabalho)
13. [Histórico de versões](#13-histórico-de-versões)
14. [Limitações e próximos passos](#14-limitações-e-próximos-passos)
15. [Licença e contato](#15-licença-e-contato)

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

- **Desempenho:** os endpoints da API devem responder em menos de 300 ms.
- **Segurança:** utilização de autenticação JWT e variáveis sensíveis armazenadas em `.env`.
- **Usabilidade:** interface responsiva para utilização em computadores e tablets.
- **Execução:** utilização de Docker para facilitar a configuração do ambiente.

---

## 3. Demonstração

As imagens utilizadas na documentação estão disponíveis no diretório `images/`.

| Tela               | Descrição                                         |
| ------------------ | ------------------------------------------------- |
| Dashboard          | Exibe informações gerais sobre a frota e as obras |
| Apontamento diário | Permite registrar o horímetro das máquinas        |
| Ordens de serviço  | Permite acompanhar as manutenções                 |

Repositório:

https://github.com/luis-britto/ProjetoWeb

---

## 4. Tecnologias utilizadas

| Categoria       | Tecnologia               |
| --------------- | ------------------------ |
| Linguagem       | Python 3.11+             |
| Backend         | Django                   |
| API             | Django REST Framework    |
| Frontend        | HTML5, CSS, JavaScript   |
| Banco de dados  | PostgreSQL / SQLite      |
| Testes          | pytest-django / unittest |
| Servidor        | Gunicorn                 |
| Proxy           | Nginx                    |
| Containerização | Docker / Docker Compose  |
| Versionamento   | Git / GitHub             |
| Testes de API   | Postman                  |
| APIs externas   | ViaCEP / OpenWeatherMap  |

---

## 5. Arquitetura

A aplicação utiliza o padrão **MVT (Model-View-Template)** do Django.

O Django é responsável pela aplicação web e o Django REST Framework é utilizado para disponibilizar os endpoints da API.

```text
Usuário
   |
   v
Nginx
   |
   v
Gunicorn
   |
   v
Aplicação Django
   |
   +-------------------+
   |                   |
   v                   v
PostgreSQL        APIs externas
                  |
                  +-- ViaCEP
                  |
                  +-- OpenWeatherMap