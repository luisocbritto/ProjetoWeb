# Relatório de segurança (SAST e DAST)

> Os relatórios brutos estão em `docs/seguranca/sast/` e `docs/seguranca/dast/`.
> Trechos marcados com _escrever_ são a análise do grupo.

## 1. Achado: segredos versionados no GitHub

- **Descoberta:** _escrever_ (o `.env` com a SECRET_KEY, o `db.sqlite3` com o hash da senha do admin, `.DS_Store`, `.pyc` e `img/` estavam no repositório).
- **Correção:** `.gitignore` criado, arquivos removidos do índice (`git rm --cached`), SECRET_KEY nova, senha do admin alterada. Commit: `____`
- **Risco aceito:** os arquivos continuam no histórico do git (o histórico não foi reescrito); mitigado porque a chave antiga nunca é usada em produção e a senha foi trocada.

## 2. SAST

| Campo | Bandit | pip-audit | Django `check --deploy` |
|---|---|---|---|
| Ferramenta e versão | Bandit 1.9.4 | pip-audit 2.10.1 | Django 5.2 |
| Data e duração | _escrever_ | _escrever_ | _escrever_ |
| Alvo e escopo | commit `____`, pastas `terrasebritas`, `projeto` (sem migrations) | `requirements.txt` do mesmo commit | mesmo commit |
| Configuração (comando exato) | `bandit -r terrasebritas projeto -x "*/migrations/*,*/tests.py"` | `pip-audit -r requirements.txt` | `DEBUG=False ALLOWED_HOSTS=exemplo.com python manage.py check --deploy` |

### Achados: inicial × final

| Ferramenta | Inicial | Final |
|---|---|---|
| Bandit (High/Medium/Low) | 0 / 0 / 0 | 0 / 0 / 0 |
| pip-audit | 9 vulnerabilidades em 3 pacotes (djangorestframework 3.16.1, requests 2.32.5, python-dotenv 1.1.1) | 0 |
| Django check --deploy | 2 avisos (W005, W021) | 2 avisos (W005, W021) |

(Números gerados pelas execuções em `docs/seguranca/sast/*-inicial.*` e `*-final.*`. Refaçam as execuções no commit de vocês e confirmem.)

- **Falsos positivos:** _escrever_
- **Correções:** dependências atualizadas em `requirements.txt` (djangorestframework 3.18.x, requests 2.33.x, python-dotenv 1.2.x); HSTS de 1 ano, `X-Content-Type-Options` e `X-Frame-Options: DENY` em produção. Commit: `____`
- **Riscos aceitos:** W005 (`SECURE_HSTS_INCLUDE_SUBDOMAINS`) e W021 (`SECURE_HSTS_PRELOAD`) não aplicados: _escrever a justificativa_ (o domínio `onrender.com` não é do grupo).

## 3. DAST (OWASP ZAP, baseline scan)

- **Alvo:** `https://____.onrender.com` (aplicação do próprio grupo) · commit publicado: `____` · data: `____`
- **Versão do ZAP / parâmetros / duração:** _escrever_
- **Comando:** `docker run --rm -v "$(pwd)/docs/seguranca/dast:/zap/wrk/:rw" -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://____.onrender.com -r zap-inicial.html -J zap-inicial.json`

| Risco | Inicial | Final |
|---|---|---|
| High | _ _ | _ _ |
| Medium | _ _ | _ _ |
| Low | _ _ | _ _ |
| Informational | _ _ | _ _ |

- **Falsos positivos:** _escrever_
- **Correções (com commit):** _escrever_
- **Riscos aceitos:** _escrever_

## 4. Nova verificação

Comparação inicial × final: _escrever_
