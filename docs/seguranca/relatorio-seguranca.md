# Relatório de segurança (SAST e DAST)

Relatórios brutos: `docs/seguranca/sast/` e `docs/seguranca/dast/`.

## 1. Achado: segredos versionados no GitHub
- **Descoberta:** Identificamos esses arquivos a partir das instruções/revisão apontadas no material enviado pelo colega João Lucas, antes de finalizar a bateria de testes.
- **Itens que estavam no repositório:** `.env`, `db.sqlite3`, `.DS_Store`, arquivos `.pyc` (`__pycache__/`) e a pasta `img/`.
- **Correção:** `.gitignore` criado e arquivos removidos do índice do Git (`git rm --cached`) para `.env`, `db.sqlite3`, `.DS_Store` e `.pyc`. A pasta `img/` permaneceu versionada após conferência do conteúdo, sem segredos. Commit: `7f6931c` (`04/12/2026`).
- **Segredos trocados:** Uma nova `SECRET_KEY` foi gerada via comando no terminal e atualizada no Render e no `.env` local, entrando em vigor no deploy do commit `eb06bf3` (`07/12/2026 02:31 UTC` / `06/12/2026 23:31` em Brasília). A senha da conta de teste foi alterada pelo `/admin` da conta avaliador foi alterada pelo /admin às 23:49 (06/12/2026, horário de Brasília)
- **Risco aceito:** Não reescrevemos o histórico do Git para não atrapalhar o trabalho em equipe nem alterar os hashes de commits já usados. Como os arquivos saíram do índice atual, a `SECRET_KEY` foi trocada e a senha da conta de teste foi alterada pelo `/admin`, credenciais antigas não são mais válidas.

---

## 2. SAST

| Campo | Bandit | pip-audit | Django check --deploy |
| :--- | :--- | :--- | :--- |
| **Ferramenta e versão** | Bandit 1.9.4 (executado com `python -m bandit`) | pip-audit 2.10.1 | Django 5.2.20 |
| **Data e duração** | 06/12/2026, início às 21:24 UTC (18:24 em Brasília); menos de 1 minuto | 06/12/2026 (saída final regerada antes do commit `15cb11a`); menos de 1 minuto | 06/12/2026 (saída final regerada antes do commit `15cb11a`); menos de 1 minuto |
| **Alvo e escopo** | Final: commit `869d660`. Inicial: commit `56a52d6`. Pastas `terrasebritas` e `projeto`, sem `migrations` e sem `tests.py`. | `requirements.txt` do mesmo commit, sem a linha do `psycopg` (não instala no Python 3.15 local). | Somente estado final (commit `869d660`). Não executado no estado inicial. |
| **Configuração (comando exato)** | `python -m bandit -r terrasebritas projeto --exclude "*migrations*,*tests.py"` | `pip-audit -r req-local.txt` (cópia do `requirements.txt` sem `psycopg`) | `DEBUG=False ALLOWED_HOSTS=exemplo.com python manage.py check --deploy` |

### Achados: inicial × final

| Ferramenta | Inicial | Final |
| :--- | :--- | :--- |
| **Bandit (High/Medium/Low)** | 0 / 0 / 0 (449 linhas analisadas) | 0 / 0 / 0 (485 linhas analisadas) |
| **pip-audit** | 9 resultados em 3 pacotes (7 IDs distintos): `djangorestframework 3.16.1`, `requests 2.32.5`, `python-dotenv 1.1.1` | Nenhuma vulnerabilidade conhecida |
| **Django check --deploy** | Não executado | 2 avisos: `W005` e `W021` |

Arquivos brutos: `docs/seguranca/sast/*-inicial.*` e `*-final.*`.

- **Falsos positivos:** Nenhum identificado; o Bandit não reportou alertas e o `pip-audit` inicial apontou problemas conhecidos nas versões que estavam instaladas.
- **Correções:** alterações em `requirements.txt` e `projeto/settings.py`. Commit: `7f6931c`. No `requirements.txt`, foram atualizados `djangorestframework` (de `~=3.16.0` para `~=3.18.2`), `requests` (de `~=2.32.0` para `~=2.33.0`) e `python-dotenv` (de `~=1.1.0` para `~=1.2.2`). Em `projeto/settings.py`, `SECURE_HSTS_SECONDS` mudou de `3600` para `31536000` (1 ano) e foram adicionados `SECURE_CONTENT_TYPE_NOSNIFF = True` e `X_FRAME_OPTIONS = 'DENY'`.
- **Riscos aceitos:** `W005` (`SECURE_HSTS_INCLUDE_SUBDOMAINS`) e `W021` (`SECURE_HSTS_PRELOAD`): aceitos porque a aplicação roda em domínio da Render (`*.onrender.com`) e não cabe ao grupo mexer em subdomínios ou lista de preload do provedor.
- **Limitações:** Bandit e `pip-audit` olham padrões no código Python e pacotes listados, mas não cobrem falhas de regra de negócio, permissões ou front-end. `migrations` e `tests.py` ficaram fora do Bandit, e o `psycopg` não entrou no `pip-audit` porque foi tirado do `req-local.txt` para rodar no Python 3.15 local.

---

## 3. DAST (OWASP ZAP, baseline scan)
- **Alvo:** https://asterraplanagem.onrender.com (aplicação do próprio grupo)
- **Scan inicial:** 06/12/2026, terminou às 22:50 (Brasília). Commit publicado: `15cb11a`.
- **Scan final:** 06/12/2026, terminou às 23:03 (Brasília). Commit publicado: `89b3517`.
- **Versão do ZAP:** 2.17.1
- **Parâmetros / duração:** baseline (passivo), sem autenticação, 10 URLs; cerca de 1 a 2 minutos por scan, não cronometrado.
- **Comando:**

```text
docker run --rm -v "${PWD}\docs\seguranca\dast:/zap/wrk:rw" -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://asterraplanagem.onrender.com -r zap-inicial.html -J zap-inicial.json
```
(no scan final, `-r zap-final.html -J zap-final.json`)
- **Limitação de escopo:** o scan não faz login e só alcança a tela de login, os arquivos estáticos e a documentação da API.

| Risco | Inicial | Final |
| :--- | :---: | :---: |
| **High** | 0 | 0 |
| **Medium** | 3 | 2 |
| **Low** | 4 | 4 |
| **Informational** | 5 | 5 |

*Números tirados dos arquivos `zap-inicial.json` e `zap-final.json`. Conferir com a tabela de resumo dos HTML.*

- **Falsos positivos:** Nenhum registrado; os alertas refletem comportamentos observados nas respostas passivas nas rotas acessadas.
- **Correções (com commit):** `89b3517` (`WHITENOISE_ALLOW_ALL_ORIGINS = False`). Ajustou o alerta **Medium** ligado ao acesso cross-origin irrestrito nos arquivos estáticos servidos pelo WhiteNoise.
- **Riscos aceitos:**
  - **CSP:** deixar sem política estrita agora evita quebrar scripts ou estilos usados pelo Django/API durante o fechamento do trabalho.
  - **SRI:** recursos externos não têm hashes `integrity` configurados manualmente no projeto.
  - **Cookie No HttpOnly:** o cookie de CSRF precisa ser acessível no navegador para envio em requisições, mantendo o padrão do Django.
  - **Permissions Policy:** o sistema não usa câmera, microfone ou geolocalização que exijam restrição agora.
  - **COEP:** ativar isolamento rígido de incorporação pode bloquear recursos externos da documentação/estáticos sem necessidade no escopo atual.

---

## 4. Nova verificação
- **Comparação inicial × final:** No SAST, o `pip-audit` caiu de 9 ocorrências (em 3 pacotes) para nenhuma vulnerabilidade conhecida, o Bandit manteve 0 alertas em 485 linhas analisadas e o `check --deploy` ficou só com os 2 avisos de HSTS/preload justificados pelo domínio da Render. No DAST, após o ajuste no WhiteNoise no commit `89b3517`, os alertas **Medium** caíram de 3 para 2, mantendo 0 **High**, 4 **Low** e 5 **Informational**.