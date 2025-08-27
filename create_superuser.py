#!/usr/bin/env python
"""
Script para criar superusuário do Django
Execute este script após iniciar os containers
"""

import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_app.settings')
django.setup()

from django.contrib.auth.models import User

def create_superuser():
    try:
        # Verificar se já existe um superusuário
        if User.objects.filter(is_superuser=True).exists():
            print("Superusuário já existe!")
            return
        
        # Criar superusuário
        user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin'
        )
        print(f"Superusuário criado com sucesso!")
        print(f"Username: {user.username}")
        print(f"Email: {user.email}")
        print(f"Senha: admin")
        
    except Exception as e:
        print(f"Erro ao criar superusuário: {e}")

if __name__ == '__main__':
    create_superuser()
