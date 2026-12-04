#!/usr/bin/env bash
# Script de build usado na hospedagem (Render).
# Build Command: bash build.sh
# Start Command: gunicorn projeto.wsgi:application
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input

# Conta de teste para o professor (usa DJANGO_SUPERUSER_USERNAME/EMAIL/PASSWORD).
# Se a conta já existir, o comando falha e seguimos em frente.
if [ -n "$DJANGO_SUPERUSER_USERNAME" ]; then
    python manage.py createsuperuser --no-input || echo "Conta de teste já existe."
fi

# Dados fictícios para demonstração (não duplica se já existirem)
python manage.py popular_dados
