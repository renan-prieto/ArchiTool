# ArchiTool

<p align="center">
  <strong>Estruturas de projetos prontas para começar a desenvolver.</strong>
</p>

> O ArchiTool é uma ferramenta de linha de comando escrita em Python que cria automaticamente diretórios e arquivos iniciais com arquiteturas populares, além de poder iniciar projetos com frameworks conhecidos.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Version](https://img.shields.io/badge/version-0.2.0-blue)](./pyproject.toml)
[![Typer](https://img.shields.io/badge/CLI-Typer-00ADD8)](https://typer.tiangolo.com/)
[![License](https://img.shields.io/badge/license-verificar-f59e0b)](./)

---

## Propósito

Configurar a base de um projeto costuma repetir os mesmos passos: criar pastas, organizar camadas, preparar Docker ou separar backend e frontend.

O **ArchiTool** tem como objetivo transformar esse trabalho manual em um único comando. Ele foi pensado para:

- acelerar o início de novos projetos;
- padronizar a organização de equipes;
- criar arquiteturas conhecidas como MVC, MVP e MVVM;
- gerar bases separadas para backend e frontend;
- aproveitar scaffolds oficiais de frameworks já suportados;
- ajudar estudantes e desenvolvedores iniciantes a visualizar uma estrutura organizada.

---

## Instalação

### Pré-requisitos

- Python **3.10 ou superior**
- `pip`
- Ferramenta de linha de comando do framework escolhido, quando aplicável

### Instalação para desenvolvimento

Na raiz do projeto, com o ambiente virtual ativo:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

A opção `-e` cria uma instalação editável: alterações no código ficam disponíveis imediatamente no comando.

### Instalação com pipx

Para disponibilizar o `architool` como comando global, o pipx é uma alternativa prática:

```bash
pipx install .
```

Verifique se o comando está disponível:

```bash
architool --help
```

---

## Como usar

A sintaxe principal é:

```bash
architool create <nome-do-projeto> --architecture <arquitetura> --type <tipo> [opções]
architool create <nome-do-projeto> -a <arquitetura> -t <tipo> [opções]
```

Os parâmetros são:

| Parâmetro | Forma curta | Obrigatório | Descrição |
|---|---|:---:|---|
| `create` | — | ✅ | Cria a pasta raiz do projeto |
| `--language` | `-l` | Não | Linguagem usada para a extensão dos arquivos e identificação do framework |
| `--framework` | `-f` | Opcional | Framework usado para gerar o scaffold inicial |
| `--architecture` | `-a` | ✅ | Arquitetura de pastas: `MVC`, `MVP`, `MVVM`, `MVVMC` ou `VIPER` |
| `--type` | `-t` | ✅ | Tipo do projeto: `backend`, `frontend`, `fullstack` ou `monolithic` |
| `--docker` / `--no-docker` | — | Não | Inclui ou omite os arquivos e diretórios Docker; habilitado por padrão |
| `--ai-skills` / `--no-ai-skills` | — | Não | Inclui ou omite `.ia/skills`; habilitado por padrão |
'
### Skills de IA padrão

As skills são incluídas por padrão em todos os tipos de projeto. Cada uma fica em uma pasta independente e contém um `SKILL.md` com orientações para agentes de IA sobre a estrutura e a manutenção do projeto:

```text
.ia/
└── skills/
  ├── architecture-design/SKILL.md
  ├── configuration-management/SKILL.md
  ├── module-boundaries/SKILL.md
  ├── project-structure/SKILL.md
  └── testing-strategy/SKILL.md
```

- `project-structure`: mantém a organização de diretórios e arquivos coerente com o tipo e a arquitetura do projeto;
- `architecture-design`: orienta responsabilidades das camadas, direção das dependências e registro de decisões arquiteturais;
- `module-boundaries`: define responsabilidades e contratos entre módulos para reduzir acoplamento;
- `configuration-management`: organiza configurações por ambiente e orienta o uso seguro de variáveis e segredos;
- `testing-strategy`: relaciona a estratégia de testes às camadas, aos módulos e aos contratos do projeto.

Os arquivos podem ser editados independentemente para adequar as orientações a cada projeto. Use `--no-ai-skills` no comando `create` ou configure `features.ai_skills` como `false` no `config.json` para não gerar essas skills.

### Tipos de projeto

| Tipo | Estrutura principal | Arquivos adicionais |
|---|---|---|
| `backend` | `src/` | Dockerfile de backend em `docker/backend/Dockerfile` |
| `frontend` | `src/` | Dockerfile de frontend em `docker/frontend/Dockerfile` |
| `fullstack` | `backend/src/` e `frontend/src/` | Dockerfiles de backend e frontend, `.env.example`, `docker-compose.yml` e `.dockerignore` |
| `monolithic` | `src/backend/` e `src/frontend/` | Dockerfiles de backend e frontend, `.env.example`, `docker-compose.yml` e `.dockerignore` |

No comando `create`, a arquitetura (`-a`) e o tipo (`-t`) são obrigatórios. Linguagem e framework são opcionais; sem linguagem, os arquivos de exemplo são criados sem extensão. O comando direto aceita um framework por execução. Para configurar scaffolds independentes de backend e frontend, use `config.json`.

### Exemplos

Criar uma estrutura MVC para backend em Python:

```bash
architool create meu-projeto-backend -l python -a MVC -t backend
```

Criar uma estrutura frontend em JavaScript:

```bash
architool create meu-projeto-web -l javascript -a MVP -t frontend
```

Criar um projeto monolítico com backend e frontend separados internamente:

```bash
architool create meu-monolith -l typescript -a MVC -t monolithic
```

Criar uma aplicação fullstack com Django:

```bash
architool create minha-aplicacao \
  -l python \
  -f django \
  -a MVC \
  -t fullstack
```

> Ao informar linguagem e framework, o ArchiTool executa primeiro o comando de scaffold configurado no projeto.
>
> O comando de scaffold precisa estar disponível no sistema. O ArchiTool ignora o scaffold se o diretório de destino já contiver arquivos.

### Docker

Docker é habilitado por padrão. Ao criar o projeto, o ArchiTool escreve conteúdo inicial nos Dockerfiles, em vez de criar arquivos vazios. Em `fullstack` e `monolithic`, também gera um Compose para iniciar os serviços de backend e frontend juntos.

Para criar e iniciar um projeto fullstack usando os padrões do CLI:

```bash
architool create minha-aplicacao -l python -a MVC -t fullstack
cd minha-aplicacao
cp .env.example .env
docker compose up --build
```

Para encerrar os containers:

```bash
docker compose down
```

O Compose publica o backend na porta `8000` e o frontend na porta `3000`. As portas podem ser alteradas no `.env`:

```dotenv
APP_ENV=development
BACKEND_PORT=8000
FRONTEND_PORT=3000
```

O Compose monta os diretórios de código no container para refletir alterações locais. No frontend, `/app/node_modules` fica em um volume separado para não ser ocultado pelo bind mount.

#### Exemplo de arquivos

Em um projeto fullstack, a estrutura Docker fica assim:

```text
minha-aplicacao/
├── backend/
│   └── src/
├── frontend/
│   └── src/
├── docker/
│   ├── backend/
│   │   └── Dockerfile
│   └── frontend/
│       └── Dockerfile
├── .dockerignore
├── .env.example
└── docker-compose.yml
```

O `docker-compose.yml` gerado conecta os dois serviços e monta os caminhos do projeto:

```yaml
services:
  backend:
    build:
      context: .
      dockerfile: docker/backend/Dockerfile
    ports:
      - "${BACKEND_PORT:-8000}:8000"
    volumes:
      - ./backend:/app
  frontend:
    build:
      context: .
      dockerfile: docker/frontend/Dockerfile
    ports:
      - "${FRONTEND_PORT:-3000}:3000"
    volumes:
      - ./frontend:/app
      - /app/node_modules
    depends_on:
      - backend
```

Para o mesmo exemplo, o Dockerfile de backend Python gerado é:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY backend/ ./
RUN if [ -f requirements.txt ]; then pip install --no-cache-dir -r requirements.txt; fi
ENV PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["python", "-m", "http.server", "8000"]
```

O Dockerfile de frontend JavaScript/TypeScript/Node é:

```dockerfile
FROM node:22-alpine
WORKDIR /app
COPY frontend/ ./
RUN if [ -f package-lock.json ]; then npm ci; elif [ -f package.json ]; then npm install; fi
EXPOSE 3000
CMD ["sh", "-c", "if [ -f package.json ]; then npm run dev -- --host 0.0.0.0 --port 3000; else npx --yes serve . --listen 0.0.0.0:3000; fi"]
```

O Dockerfile Python usa `python:3.12-slim`, instala `requirements.txt` quando presente e expõe a porta `8000`. O Dockerfile JavaScript/TypeScript/Node usa `node:22-alpine`, instala dependências a partir do `package-lock.json` ou `package.json` e expõe a porta `3000`. Para PHP, Ruby e Java, são usadas imagens oficiais e portas padrão desses templates; linguagens sem template específico recebem uma base Alpine genérica.

Os Dockerfiles são pontos de partida: revise o comando `CMD`, a porta e a instalação de dependências para corresponder ao framework e aos arquivos reais da aplicação. Por exemplo, um backend Django, FastAPI, Rails ou Spring pode precisar de um comando diferente do servidor simples incluído no template. O scaffold não instala Docker no computador.

Para omitir os arquivos Docker ao gerar um projeto:

```bash
architool create minha-aplicacao -l python -a MVC -t backend --no-docker
```

No modo JSON, use `"features": { "docker": false }`. A opção remove os arquivos Docker da geração, mas não apaga arquivos de uma execução anterior. Se um arquivo Docker de destino já existir, o ArchiTool o preserva em vez de sobrescrevê-lo.

### Configuração por arquivo JSON

O arquivo `config.json` permite criar o projeto sem repetir todas as opções na linha de comando. Ele pode ser gerado pelo modelo atual e depois personalizado:

```bash
architool jsonfile --init-config
architool jsonfile --use-config --config config.json
```

Estrutura completa aceita pelo ArchiTool:

```json
{
  "name": "meu-projeto",
  "project_type": "fullstack",
  "architecture": "MVC",
  "backend": {
    "language": "python",
    "framework": "django",
    "modules": [
      "auth",
      "user"
    ]
  },
  "frontend": {
    "language": "typescript",
    "framework": "next.js"
  },
  "features": {
    "docker": true,
    "ai_skills": true
  }
}
```

- `name`: nome da pasta raiz que será criada;
- `project_type`: `backend`, `frontend`, `fullstack` ou `monolithic`;
- `architecture`: `MVC`, `MVP`, `MVVM`, `MVVMC` ou `VIPER`;
- `project_structure`: no momento, só altera projetos `backend`; use `layered`, `modular` ou `multi-service`. Nos outros tipos, essa opção não altera a estrutura;
- `backend.language` e `backend.framework`: linguagem e scaffold usados no backend;
- `frontend.language` e `frontend.framework`: linguagem e scaffold usados no frontend;
- `backend.modules`: lista de módulos ou serviços que também terão pastas geradas em `src/modules`, `src/services` (backend) ou `backend/src/modules` (fullstack);
- `features.docker`: habilita arquivos e diretórios relacionados a Docker;
- `features.ai_skills`: habilita a pasta `.ia/skills`.

`name`, `project_type` e `architecture` são obrigatórios. Preencha também os campos de linguagem/framework que quiser usar: valores vazios no modelo gerado por `--init-config` não iniciam um scaffold.

Para projetos `backend`, `project_structure` pode ser `layered`, `modular` ou `multi-service`. `layered` separa camadas como rotas, controladores e repositórios; `modular` cria uma base compartilhada em `src/modules/shared` e aceita diretórios adicionais em `backend.modules`; `multi-service` cria diretórios de serviços, gateway e infraestrutura. Os caminhos de serviço ainda são genéricos e podem precisar de ajuste manual. Esses valores não são opções do comando `create` direto.

### Estrutura gerada

Para projetos `backend` ou `frontend`, o ArchiTool cria:

```text
meu-projeto/
└── src/
    ├── models/
    ├── views/
    └── controllers/
```

Para `fullstack`, a estrutura inclui diretórios separados e recursos básicos de infraestrutura:

```text
meu-projeto/
├── backend/
│   └── src/
│       ├── models/
│       ├── views/
│       └── controllers/
├── frontend/
│   └── src/
│       ├── models/
│       ├── views/
│       └── controllers/
├── database/
│   └── migrations/
├── docker/
│   ├── backend/
│   │   └── Dockerfile
│   └── frontend/
│       └── Dockerfile
├── .ia/
│   └── skills/
├── .env.example
├── .dockerignore
└── docker-compose.yml
```

Para `monolithic`, o código backend e frontend fica dentro de `src/`:

```text
meu-projeto/
├── src/
│   ├── backend/
│   │   ├── models/
│   │   ├── views/
│   │   └── controllers/
│   ├── frontend/
│   │   ├── models/
│   │   ├── views/
│   │   └── controllers/
│   └── database/
│       └── migrations/
├── docker/
│   ├── backend/
│   │   └── Dockerfile
│   └── frontend/
│       └── Dockerfile
├── .ia/
│   └── skills/
├── .env.example
├── .dockerignore
└── docker-compose.yml
```

Também são criados arquivos de exemplo vazios nas camadas da arquitetura. A extensão desses arquivos depende da linguagem selecionada.

Em projetos `backend`, a configuração JSON também aceita `project_structure` igual a `layered`, `modular` ou `multi-service`. Essas variações recebem um Dockerfile em `docker/backend/Dockerfile`, mas não geram um Compose.

---

## Suporte atual

**Legenda:**

- ✅ Disponível no arquivo de configuração e acionável pelo CLI
- 🟡 Planejado ou parcialmente implementado
- ❌ Não disponível

### Linguagens

| Linguagem | Status atual |
|---|:---:|
| Python | ✅ Arquivos `.py` e frameworks disponíveis |
| PHP | ✅ Arquivos `.php` e frameworks disponíveis |
| Ruby | ✅ Arquivos `.rb` e frameworks disponíveis |
| C/C++ | 🟡 Suporte básico à extensão `.cpp`; sem framework configurado |
| Rust | ✅ Arquivos `.rs` e Tauri disponível |
| JavaScript | ✅ Arquivos `.js` e frameworks disponíveis |
| Node.js | ✅ Arquivos `.js` e frameworks disponíveis |
| TypeScript | ✅ Arquivos `.ts` e frameworks disponíveis |
| React | ✅ Arquivos `.jsx` e ferramentas disponíveis |
| Java | ✅ Arquivos `.java` e frameworks disponíveis |
| Zig | 🟡 Suporte básico à extensão `.zig`; sem framework configurado |

### Frameworks configurados

| Linguagem | Frameworks |
|---|---|
| Python | FastAPI, Django |
| PHP | Laravel, Symfony, CodeIgniter, CakePHP |
| Ruby | Ruby on Rails, Hanami |
| Rust | Tauri |
| JavaScript | React, Vue.js, Angular, Svelte, Astro |
| Node.js | Express.js, NestJS, Fastify, Hono |
| TypeScript | Next.js, NestJS, Angular, Nuxt, SvelteKit |
| React | Next.js, React Native, Expo, Gatsby, React Router |
| Java | Spring Boot, Quarkus, Micronaut |

### Arquiteturas

| Arquitetura | Status |
|---|:---:|
| MVC | ✅ |
| MVP | ✅ |
| MVVM | ✅ |
| MVVMC | ✅ |
| VIPER | ✅ |

---

## Estado atual do projeto

### Atualizações da versão 0.2.0

- novo fluxo de criação por `config.json`, com `--init-config`, `--use-config` e `--config`;
- validação de tipos de projeto e arquiteturas diretamente no CLI e no carregamento do JSON;
- suporte ampliado ao projeto `monolithic` e à criação separada de backend e frontend;
- suporte a módulos backend e estruturas `layered`, `modular` e `multi-service`;
- opções independentes para habilitar Docker e `.ia/skills` pela configuração;
- configurações internas divididas em arquivos JSON específicos para linguagens, arquiteturas, tipos e arquivos extras;
- normalização de identificadores de linguagem, incluindo `Node.js` e variantes de C/C++;
- correções no empacotamento dos arquivos de dados no `pyproject.toml`.

### Implementado

- Interface de linha de comando com Typer;
- seleção de arquitetura e tipo de projeto;
- criação idempotente de diretórios com `exist_ok=True`;
- suporte aos tipos `backend`, `frontend`, `fullstack` e `monolithic`;
- criação de módulos e pastas específicas para estruturas backend configuradas;
- criação de diretórios de banco, Docker e `.ia/skills` quando habilitados;
- criação de arquivos de exemplo com extensões por linguagem;
- geração de templates Docker com Dockerfiles preenchidos, Compose para `fullstack` e `monolithic`, `.dockerignore` e `.env.example`;
- configuração de scaffolds para diversos frameworks;
- criação de projeto a partir de um arquivo JSON;
- instalação editável via `pip` e suporte a `pipx`.

### Ainda não implementado ou limitado

- testes automatizados;
- nomes de arquivo e conteúdo realmente personalizáveis;
- tratamento completo de diretórios de projeto já existentes; arquivos Docker gerados são preservados quando já existem;
- execução segura e isolada dos comandos dos frameworks;
- suporte consistente a frameworks em todas as linguagens listadas;
- configuração completa de C/C++ e Zig;
- documentação integrada ao próprio CLI com exemplos detalhados;
- licença definida no projeto;
- validação completa de todas as combinações de linguagem, framework e estrutura.

---

## Desenvolvimento local

Clone o repositório e instale as dependências em modo editável:

```bash
git clone https://github.com/renan-prieto/ArchiTool.git
cd architool
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

Execute o CLI diretamente durante o desenvolvimento:

```bash
python main.py --help
python main.py create meu-projeto -l python -a MVC -t backend
```

---

## Próximos passos

- adicionar templates reais para cada arquitetura;
- permitir escolher entre diferentes estruturas de diretórios;
- validar combinações de linguagem, framework e arquitetura;
- personalizar os templates Docker por framework e adicionar configurações de produção;
- evitar sobrescrita de projetos existentes;
- adicionar testes para criação de diretórios e arquivos;
- publicar opções de configuração mais flexíveis;
- oferecer templates de configuração para ferramentas de IA e squads de desenvolvimento.

---

<p align="center"><strong>ArchiTool</strong> — menos tempo configurando, mais tempo desenvolvendo.</p>
