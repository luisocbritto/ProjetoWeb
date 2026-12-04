# Testes automatizados: python manage.py test
# Cobrem os fluxos críticos da tela (T..) e da API REST (A..) do roteiro em docs/testes/.
from datetime import date
from decimal import Decimal
from unittest import mock

import requests
from django.test import TestCase, override_settings
from django.urls import reverse
from rest_framework.test import APIClient

from .models import ApontamentoHoras, Cliente, Maquina, Obra, Usuario, registrar_apontamento


# Nos testes: sem HTTPS obrigatório e sem manifest de estáticos (que só existe após collectstatic)
STORAGES_TESTE = {
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    'staticfiles': {'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage'},
}


def criar_base():
    usuario = Usuario.objects.create_user('teste', 'teste@exemplo.com', 'senha-forte-123')
    cliente = Cliente.objects.create(razao_social='Cliente Ltda', nome_fantasia='Cliente', cnpj='11222333000181')
    obra = Obra.objects.create(cliente=cliente, nome_obra='Obra Alfa', cep='01001000',
                               cidade='Goiânia', estado='GO', data_inicio=date(2026, 1, 1))
    maquina = Maquina.objects.create(prefixo='ESC-001', tipo='Escavadeira', marca='CAT', modelo='320',
                                     horimetro_atual=Decimal('100.0'))
    return usuario, cliente, obra, maquina


DADOS_OBRA = {'nome_obra': 'Obra Nova', 'cep': '74000-000', 'cidade': 'Anápolis', 'estado': 'go',
              'status': 'EM_ANDAMENTO', 'data_inicio': '2026-02-01'}


@override_settings(SECURE_SSL_REDIRECT=False, STORAGES=STORAGES_TESTE)
class TelasTest(TestCase):
    def setUp(self):
        self.usuario, self.cliente, self.obra, self.maquina = criar_base()

    def logar(self):
        self.client.login(username='teste', password='senha-forte-123')

    def test_t01_acesso_sem_login_redireciona(self):
        for nome in ('relatorio', 'listar_obras', 'cadastrar_obra'):
            r = self.client.get(reverse(nome))
            self.assertEqual(r.status_code, 302)
            self.assertIn(reverse('login'), r['Location'])

    def test_t02_login_invalido(self):
        r = self.client.post(reverse('login'), {'username': 'teste', 'password': 'errada'})
        self.assertContains(r, 'Usuário ou senha inválidos')

    def test_login_valido(self):
        r = self.client.post(reverse('login'), {'username': 'teste', 'password': 'senha-forte-123'})
        self.assertRedirects(r, reverse('relatorio'))

    def test_t03_cadastro_com_campos_vazios(self):
        self.logar()
        r = self.client.post(reverse('cadastrar_obra'), {})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(Obra.objects.count(), 1)
        self.assertTrue(r.context['erros'])

    def test_t07_cadastro_completo_e_t09_edicao(self):
        self.logar()
        r = self.client.post(reverse('cadastrar_obra'), {**DADOS_OBRA, 'cliente_id': self.cliente.id}, follow=True)
        self.assertContains(r, 'Obra salva com sucesso')
        nova = Obra.objects.get(nome_obra='Obra Nova')
        self.assertEqual(nova.cep, '74000000')   # só números
        self.assertEqual(nova.estado, 'GO')      # maiúsculas
        self.client.post(reverse('editar_obra', args=[nova.id]),
                         {**DADOS_OBRA, 'nome_obra': 'Obra Editada', 'cliente_id': self.cliente.id})
        nova.refresh_from_db()
        self.assertEqual(nova.nome_obra, 'Obra Editada')

    def test_t08_busca(self):
        self.logar()
        Obra.objects.create(cliente=self.cliente, nome_obra='Outra', cep='1', cidade='Brasília',
                            estado='DF', data_inicio=date(2026, 1, 1))
        r = self.client.get(reverse('listar_obras'), {'busca': 'alfa'})
        self.assertContains(r, 'Obra Alfa')
        self.assertNotContains(r, 'Outra')
        r = self.client.get(reverse('listar_obras'), {'busca': 'brasília'})
        self.assertContains(r, 'Outra')
        self.assertNotContains(r, 'Obra Alfa')

    def test_t10_exclusao_protegida_e_t11_exclusao(self):
        self.logar()
        registrar_apontamento(self.obra, self.maquina, self.usuario, date(2026, 1, 2), Decimal('108.0'))
        r = self.client.post(reverse('deletar_obra', args=[self.obra.id]), follow=True)
        self.assertContains(r, 'não pode ser excluída')
        self.assertTrue(Obra.objects.filter(id=self.obra.id).exists())
        livre = Obra.objects.create(cliente=self.cliente, nome_obra='Livre', cep='1', cidade='X',
                                    estado='GO', data_inicio=date(2026, 1, 1))
        self.client.post(reverse('deletar_obra', args=[livre.id]))
        self.assertFalse(Obra.objects.filter(id=livre.id).exists())

    def test_exclusao_so_por_post(self):
        self.logar()
        r = self.client.get(reverse('deletar_obra', args=[self.obra.id]))
        self.assertEqual(r.status_code, 405)

    def test_t12_relatorio_soma_horas(self):
        self.logar()
        registrar_apontamento(self.obra, self.maquina, self.usuario, date(2026, 1, 2), Decimal('108.0'))
        r = self.client.get(reverse('relatorio'))
        self.assertEqual(r.context['totais']['horas'], Decimal('8.0'))
        self.assertEqual(r.context['totais']['quantidade'], 1)


@override_settings(SECURE_SSL_REDIRECT=False, STORAGES=STORAGES_TESTE)
class ViaCepTest(TestCase):
    def setUp(self):
        criar_base()
        self.client.login(username='teste', password='senha-forte-123')

    def get(self, cep):
        return self.client.get(reverse('buscar_cep'), {'cep': cep})

    def test_exige_login(self):
        self.client.logout()
        self.assertEqual(self.get('01001000').status_code, 302)

    @mock.patch('terrasebritas.views.requests.get')
    def test_t04_cep_valido(self, get):
        get.return_value.json.return_value = {'logradouro': 'Praça da Sé', 'bairro': 'Sé',
                                              'localidade': 'São Paulo', 'uf': 'SP'}
        r = self.get('01001-000')
        self.assertEqual(r.json(), {'logradouro': 'Praça da Sé', 'bairro': 'Sé',
                                    'cidade': 'São Paulo', 'estado': 'SP'})
        self.assertEqual(get.call_args.kwargs['timeout'], 5)

    @mock.patch('terrasebritas.views.requests.get')
    def test_t05_cep_inexistente(self, get):
        get.return_value.json.return_value = {'erro': True}
        r = self.get('99999999')
        self.assertEqual(r.status_code, 404)
        self.assertIn('não encontrado', r.json()['erro'])

    def test_t06_cep_invalido(self):
        r = self.get('12345')
        self.assertEqual(r.status_code, 400)
        self.assertIn('8 dígitos', r.json()['erro'])

    @mock.patch('terrasebritas.views.requests.get', side_effect=requests.exceptions.Timeout)
    def test_timeout(self, _):
        self.assertEqual(self.get('01001000').status_code, 504)

    @mock.patch('terrasebritas.views.requests.get', side_effect=requests.exceptions.ConnectionError)
    def test_indisponivel(self, _):
        self.assertEqual(self.get('01001000').status_code, 502)


@override_settings(SECURE_SSL_REDIRECT=False, STORAGES=STORAGES_TESTE)
class ApiTest(TestCase):
    def setUp(self):
        self.usuario, self.cliente, self.obra, self.maquina = criar_base()
        self.api = APIClient()

    def autenticar(self):
        r = self.api.post('/api/v1/token/', {'username': 'teste', 'password': 'senha-forte-123'}, format='json')
        self.assertEqual(r.status_code, 200)
        self.api.credentials(HTTP_AUTHORIZATION='Bearer ' + r.json()['access'])

    def payload(self, final):
        return {'obra': self.obra.id, 'maquina': self.maquina.id,
                'data_apontamento': '2026-11-12', 'horimetro_final': final}

    def test_a01_sem_token(self):
        self.assertEqual(self.api.get('/api/v1/obras/').status_code, 401)

    def test_a02_token(self):
        r = self.api.post('/api/v1/token/', {'username': 'teste', 'password': 'senha-forte-123'}, format='json')
        self.assertEqual(r.status_code, 200)
        self.assertIn('access', r.json())
        self.assertIn('refresh', r.json())

    def test_token_senha_errada(self):
        r = self.api.post('/api/v1/token/', {'username': 'teste', 'password': 'x'}, format='json')
        self.assertEqual(r.status_code, 401)

    def test_a03_filtro_por_status(self):
        Obra.objects.create(cliente=self.cliente, nome_obra='Pausada', cep='1', cidade='X',
                            estado='GO', status='PAUSADA', data_inicio=date(2026, 1, 1))
        self.autenticar()
        r = self.api.get('/api/v1/obras/?status=EM_ANDAMENTO')
        self.assertEqual(r.status_code, 200)
        self.assertEqual([o['nome_obra'] for o in r.json()['results']], ['Obra Alfa'])
        self.assertEqual(self.api.get('/api/v1/obras/?status=XYZ').status_code, 400)
        self.assertEqual(self.api.get('/api/v1/obras/').json()['count'], 2)

    def test_a04_apontamento_valido(self):
        self.autenticar()
        r = self.api.post('/api/v1/apontamentos/', self.payload('108.0'), format='json')
        self.assertEqual(r.status_code, 201)
        self.assertEqual(Decimal(r.json()['total_horas']), Decimal('8.0'))
        self.maquina.refresh_from_db()
        self.assertEqual(self.maquina.horimetro_atual, Decimal('108.0'))
        self.assertEqual(ApontamentoHoras.objects.get().usuario, self.usuario)

    def test_a05_apontamento_horimetro_menor(self):
        self.autenticar()
        r = self.api.post('/api/v1/apontamentos/', self.payload('50.0'), format='json')
        self.assertEqual(r.status_code, 400)
        self.assertIn('horimetro_final', r.json())
        self.assertEqual(ApontamentoHoras.objects.count(), 0)

    def test_apontamento_maquina_em_manutencao(self):
        self.autenticar()
        self.maquina.status = 'MANUTENCAO'
        self.maquina.save()
        r = self.api.post('/api/v1/apontamentos/', self.payload('108.0'), format='json')
        self.assertEqual(r.status_code, 400)

    def test_a06_exclusao_protegida(self):
        self.autenticar()
        registrar_apontamento(self.obra, self.maquina, self.usuario, date(2026, 1, 2), Decimal('108.0'))
        r = self.api.delete(f'/api/v1/obras/{self.obra.id}/')
        self.assertEqual(r.status_code, 409)

    def test_exclusao_de_obra_livre(self):
        self.autenticar()
        self.assertEqual(self.api.delete(f'/api/v1/obras/{self.obra.id}/').status_code, 204)

    def test_a07_metodo_nao_permitido(self):
        self.autenticar()
        registrar_apontamento(self.obra, self.maquina, self.usuario, date(2026, 1, 2), Decimal('108.0'))
        ap = ApontamentoHoras.objects.get()
        self.assertEqual(self.api.delete(f'/api/v1/apontamentos/{ap.id}/').status_code, 405)

    def test_validacao_obra_invalida(self):
        self.autenticar()
        r = self.api.post('/api/v1/obras/', {'nome_obra': ''}, format='json')
        self.assertEqual(r.status_code, 400)
