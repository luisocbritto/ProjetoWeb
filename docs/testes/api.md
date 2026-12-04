# Coleção de requisições da API

Base: `https://<nome>.onrender.com/api/v1` (local: `http://127.0.0.1:8000/api/v1`).
Também é possível executar tudo pelo Swagger em `/api/v1/docs/` (botão **Authorize** aceita o token).

Preencha a coluna *Resposta obtida* com o status e o trecho do JSON devolvido.

Antes de tudo, obtenha o token (A02) e use o valor de `access` abaixo como `<ACCESS>`.

| ID | Caso | Esperado | Resposta obtida |
|---|---|---|---|
| A01 | GET sem token | 401 | |
| A02 | POST token | 200 com `access` e `refresh` | |
| A03 | GET com filtro de status | 200 | |
| A04 | POST apontamento válido | 201 | |
| A05 | POST apontamento com horímetro menor | 400 com mensagem do horímetro | |
| A06 | DELETE de obra com apontamentos | 409 | |
| A07 | DELETE de apontamento | 405 | |

```bash
BASE=https://<nome>.onrender.com/api/v1

# A01 - sem token
curl -i $BASE/obras/

# A02 - token
curl -i -X POST $BASE/token/ -H "Content-Type: application/json" \
     -d '{"username": "USUARIO", "password": "SENHA"}'

# A03 - listar com filtro de status
curl -i "$BASE/obras/?status=EM_ANDAMENTO" -H "Authorization: Bearer <ACCESS>"

# A04 - apontamento válido (horimetro_final MAIOR que o horímetro atual da máquina)
curl -i -X POST $BASE/apontamentos/ -H "Authorization: Bearer <ACCESS>" \
     -H "Content-Type: application/json" \
     -d '{"obra": 1, "maquina": 1, "data_apontamento": "2026-11-12", "horimetro_final": 9999.0}'

# A05 - apontamento inválido (horímetro MENOR que o atual)
curl -i -X POST $BASE/apontamentos/ -H "Authorization: Bearer <ACCESS>" \
     -H "Content-Type: application/json" \
     -d '{"obra": 1, "maquina": 1, "data_apontamento": "2026-11-12", "horimetro_final": 1.0}'

# A06 - exclusão protegida (obra que já tem apontamentos)
curl -i -X DELETE $BASE/obras/1/ -H "Authorization: Bearer <ACCESS>"

# A07 - método não permitido
curl -i -X DELETE $BASE/apontamentos/1/ -H "Authorization: Bearer <ACCESS>"
```


## Observações
