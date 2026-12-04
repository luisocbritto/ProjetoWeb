# Decisões e mudanças de escopo da Fase 2

Mudanças em relação à documentação da Fase 1. Para cada linha, escrevam o **porquê** com as palavras do grupo.

| Onde está na Fase 1 | O que a Fase 1 diz | O que o código faz | Por que mudou (preencher) |
|---|---|---|---|
| Visão, arquitetura, plano de integração, planejamento, protótipos | Integração com OpenWeatherMap (clima), com chave e cache de 2 h | Não implementado; só o ViaCEP | _escrever_ |
| Arquitetura | Estilos com Tailwind CSS | Bootstrap 5 com a mesma paleta, fonte Inter e logo | _escrever_ |
| Casos de uso (UC01) | Autorização por perfil (administrador, engenheiro, apontador, mecânico) | Login único: qualquer usuário logado acessa tudo; o campo `perfil` existe no banco mas não é usado | _escrever_ |
| Casos de uso (UC03) | Apontamento diário de horas pelo sistema | Registrado pela API (`POST /api/v1/apontamentos/`); não há tela | _escrever_ |
| Casos de uso (UC04) | Gestão de manutenções da frota | Tabela existe no banco, mas não há tela nem endpoint (apenas `/admin`) | _escrever_ |
| Protótipos | Telas de clientes, máquinas e manutenção | Clientes e máquinas pelo `/admin`; 4 telas no total | _escrever_ |
| Contrato da API | Endpoints e métodos previstos | Ver tabela abaixo | _escrever_ |
| Testes (README) | `pytest` / Docker | Testes do Django (`python manage.py test`) + roteiro manual; sem Docker | _escrever_ |

## Contrato da API: o que o código implementa

| Recurso | Endpoint | Métodos | Filtros |
|---|---|---|---|
| Token JWT | `/api/v1/token/` | POST | |
| Obras | `/api/v1/obras/` | GET, POST, PUT, PATCH, DELETE | `status`, `cidade`, `busca` |
| Máquinas | `/api/v1/maquinas/` | GET | |
| Apontamentos | `/api/v1/apontamentos/` | GET, POST | `obra`, `maquina` |

Listas paginadas (`count`, `next`, `previous`, `results`; 20 por página, `?page=2`).
Compare com o contrato da Fase 1 (`docs/modelagem/contrato Inicial da API`) e anote aqui o que mudou:

- _escrever_
