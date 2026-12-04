# Roteiro de testes manuais

Executar no **site publicado** (URL: `____________`), preencher a coluna *Resultado obtido* e salvar
um print de cada caso em `docs/testes/evidencias/` (ex.: `T05-cep-inexistente.png`).

Data da execução: ____/____/______ · Responsável: ______________

## Telas

| ID | O que testar | Como | Resultado esperado | Resultado obtido | Evidência |
|---|---|---|---|---|---|
| T01 | Acesso sem login | Abrir `/listar_obras` sem estar logado | Redireciona para o login | | |
| T02 | Login inválido | Senha errada | Mensagem "Usuário ou senha inválidos" | | |
| T03 | Cadastro com validação | Nova obra, salvar com campos vazios | Mensagens de erro em cada campo obrigatório | | |
| T04 | ViaCEP funcionando | Nova obra, CEP `01001000`, Buscar CEP | Logradouro, bairro, cidade e UF preenchidos | | |
| T05 | ViaCEP com CEP inexistente | CEP `99999999` | Mensagem "CEP não encontrado" | | |
| T06 | ViaCEP com CEP inválido | CEP com 5 dígitos | Mensagem "O CEP deve ter 8 dígitos" | | |
| T07 | Cadastro completo | Preencher e salvar | Obra aparece na lista com mensagem de sucesso | | |
| T08 | Busca | Buscar por parte do nome ou da cidade | Só as obras correspondentes | | |
| T09 | Edição | Editar uma obra e salvar | Dados alterados na lista | | |
| T10 | Exclusão protegida | Excluir obra com apontamentos | Mensagem de que não pode ser excluída | | |
| T11 | Exclusão | Excluir a obra criada no T07 | Some da lista | | |
| T12 | Relatório | Abrir o relatório e clicar em Imprimir / PDF | Totais e tabelas; PDF sem o menu | | |
| T13 | Responsividade | Abrir o site no celular | Menu e tabelas utilizáveis | | |

## Testes automatizados

Os casos T01–T12 e A01–A07 também existem como testes automatizados em
`terrasebritas/tests.py`. Para rodar: `python manage.py test`.
(O ViaCEP é simulado nesses testes; o teste real, com a internet, é o T04–T06 acima.)

As requisições da API (A01–A07) estão em [`api.md`](api.md).
