# 📁 Aplicação Django com Docker - Upload de Arquivos

Uma aplicação Django completa para upload de arquivos, configurada com Docker para incluir múltiplos containers e volumes persistentes.

## 🚀 **Funcionalidades**

- ✅ **Upload de arquivos** simples e intuitivo
- ✅ **Listagem de arquivos** enviados com informações detalhadas
- ✅ **Interface responsiva** sem estilos complexos (conforme solicitado)
- ✅ **Persistência de dados** no PostgreSQL
- ✅ **Persistência de arquivos** em volume Docker
- ✅ **Proxy reverso** com Nginx
- ✅ **Container Django** com Gunicorn para produção

## 🏗️ **Arquitetura Docker**

### **Containers:**
1. **🐍 Django + Gunicorn** - Aplicação principal
2. **🌐 Nginx** - Proxy reverso e servidor web
3. **🐘 PostgreSQL** - Banco de dados relacional

### **Volumes:**
- `./uploads` - Arquivos enviados pelos usuários
- `./static` - Arquivos estáticos do Django
- `postgres_data` - Dados do banco PostgreSQL

## 📋 **Pré-requisitos**

- Docker Desktop instalado e rodando
- Docker Compose (incluído no Docker Desktop)
- Navegador web moderno

## 🚀 **Como Executar**

### **1. Clone o repositório:**
```bash
git clone <seu-repositorio>
cd django-app
```

### **2. Construir e iniciar os containers:**
```bash
docker-compose up --build
```

### **3. Acessar a aplicação:**
- **🌐 Aplicação principal**: http://localhost
- **⚙️ Admin Django**: http://localhost/admin

### **4. Para parar os containers:**
```bash
docker-compose down
```

## 👤 **Criar Superusuário (Opcional)**

Para acessar o painel administrativo do Django:

```bash
docker-compose exec django python create_superuser.py
```

**Credenciais padrão:**
- **Usuário**: admin
- **Senha**: admin
- **Email**: admin@example.com

## 📁 **Estrutura do Projeto**

```
django-app/
├── 📁 django_app/                 # Projeto Django principal
│   ├── 📄 __init__.py
│   ├── 📄 settings.py             # Configurações do Django
│   ├── 📄 urls.py                 # URLs principais
│   └── 📄 wsgi.py                 # Configuração WSGI
├── 📁 file_upload/                # App de upload de arquivos
│   ├── 📁 migrations/             # Migrações do banco
│   ├── 📁 templates/              # Templates HTML
│   ├── 📄 __init__.py
│   ├── 📄 admin.py                # Configuração do admin
│   ├── 📄 apps.py                 # Configuração do app
│   ├── 📄 models.py               # Modelo UploadedFile
│   ├── 📄 urls.py                 # URLs do app
│   └── 📄 views.py                # Views da aplicação
├── 📁 uploads/                     # Volume para arquivos (criado automaticamente)
├── 📁 static/                      # Volume para arquivos estáticos
├── 📄 .dockerignore               # Arquivos ignorados pelo Docker
├── 📄 create_superuser.py         # Script para criar superusuário
├── 📄 docker-compose.yml          # Orquestração dos containers
├── 📄 Dockerfile                  # Container Django
├── 📄 manage.py                   # Script de gerenciamento Django
├── 📄 nginx.conf                  # Configuração do Nginx
├── 📄 README.md                   # Este arquivo
└── 📄 requirements.txt            # Dependências Python
```

## 🔧 **Configurações Técnicas**

### **Portas:**
- **80** - Nginx (HTTP)
- **5432** - PostgreSQL
- **8000** - Django (interno)

### **Variáveis de Ambiente:**
- `POSTGRES_DB`: django_db
- `POSTGRES_USER`: django_user
- `POSTGRES_PASSWORD`: django_password
- `DEBUG`: True (desenvolvimento)

### **Dependências Python:**
- Django 4.2.7
- Gunicorn 21.2.0
- psycopg2-binary 2.9.9
- Pillow 10.1.0

## 🎯 **Como Usar a Aplicação**

### **Upload de Arquivos:**
1. Acesse http://localhost
2. Clique em "Escolher arquivo"
3. Selecione o arquivo desejado
4. Clique em "Enviar"
5. O arquivo aparecerá na lista à direita

### **Listagem de Arquivos:**
- Nome do arquivo
- Tamanho em bytes
- Data e hora do upload
- Ordenação por data (mais recente primeiro)

## 🐛 **Solução de Problemas**

### **Erro: "relation does not exist"**
- Execute: `docker-compose down`
- Execute: `docker-compose up --build`

### **Porta 80 já em uso**
- Altere a porta no `docker-compose.yml`:
```yaml
ports:
  - "8080:80"  # Mude para 8080
```

### **Container não inicia**
- Verifique se o Docker Desktop está rodando
- Execute: `docker system prune` para limpar recursos

## 🔒 **Segurança**

⚠️ **Atenção**: Esta configuração é para desenvolvimento
- DEBUG = True
- Senhas padrão
- Hosts permitidos: *

**Para produção:**
- Altere DEBUG para False
- Use variáveis de ambiente para senhas
- Configure ALLOWED_HOSTS adequadamente
- Use HTTPS

## 📚 **Tecnologias Utilizadas**

- **🐍 Python 3.11** - Linguagem de programação
- **🎯 Django 4.2.7** - Framework web
- **🚀 Gunicorn** - Servidor WSGI
- **🌐 Nginx** - Proxy reverso e servidor web
- **🐘 PostgreSQL 15** - Banco de dados
- **🐳 Docker** - Containerização
- **📦 Docker Compose** - Orquestração

## 🤝 **Contribuição**

1. Faça um fork do projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📄 **Licença**

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## 📞 **Suporte**

Se você encontrar algum problema ou tiver dúvidas:

1. Verifique os logs: `docker-compose logs`
2. Consulte a documentação do Django
3. Abra uma issue no repositório

---

**🎉 Desenvolvido com ❤️ para demonstração de Docker + Django**
