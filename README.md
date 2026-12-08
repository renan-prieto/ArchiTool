# ArchiTool

<p align="center">
  <strong>Estruturas de projetos prontas para começar a desenvolver.</strong>
</p>

> O ArchiTool é uma ferramenta de linha de comando escrita em Python que cria automaticamente diretórios e arquivos iniciais com arquiteturas populares, além de poder iniciar projetos com frameworks conhecidos.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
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
architool create <meu-projeto> --language <linguagem> --architecture <arquitetura> --type <tipo> [--framework <framework>]
```

Os parâmetros são:

| Parâmetro | Forma curta | Obrigatório | Descrição |
|---|---|:---:|---|
| `create` | — | ✅ | Cria a pasta raiz do projeto |
| `--language` | `-l` | Atualmente recomendado | Linguagem usada para a extensão dos arquivos e identificação do framework |
| `--framework` | `-f` | Opcional | Framework usado para gerar o scaffold inicial |
| `--architecture` | `-a` | ✅ | Arquitetura de pastas: `MVC`, `MVP`, `MVVM`, `MVVMC` ou `VIPER` |
| `--type` | `-t` | ✅ | Tipo do projeto: `backend`, `frontend` ou `fullstack` |

### Exemplos

Criar uma estrutura MVC para backend em Python:

```bash
architool create meu-projeto-backend -l python -a MVC -t backend
```

Criar uma estrutura frontend em JavaScript:

```bash
architool create meu-projeto-web -l javascript -a MVP -t frontend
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
> Para que o framework seja criado corretamente, suas dependências e ferramentas de linha de comando devem estar instaladas no sistema.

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
├── frontend/
│   └── src/
├── database/
├── docker/
│   ├── backend/
│   └── frontend/
├── .ia/
│   └── skills/
├── .env.example
└── docker-compose.yml
```

Também são criados arquivos de exemplo vazios nas camadas da arquitetura. A extensão desses arquivos depende da linguagem selecionada.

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

## Estado atual do projeto !!!

Este projeto está em estágio inicial e algumas partes ainda são protótipos.

### Implementado

- Interface de linha de comando com Typer;
- seleção de arquitetura e tipo de projeto;
- criação de diretórios para backend, frontend e fullstack;
- criação de arquivos de exemplo com extensões por linguagem;
- configuração de scaffolds para diversos frameworks;
- arquivos básicos para Docker e ambiente fullstack;
- instalação editável via `pip` e suporte a `pipx`.

### Ainda não implementado ou limitado

- testes automatizados;
- nomes de arquivo e conteúdo realmente personalizáveis;
- tratamento completo de diretórios já existentes;
- validação explícita das arquiteturas e linguagens;
- execução segura e isolada dos comandos dos frameworks;
- suporte consistente a frameworks em todas as linguagens listadas;
- configuração completa de C/C++ e Zig;
- documentação integrada ao próprio CLI com exemplos detalhados;
- licença definida no projeto;
- ambiente interativo para escolher linguagem, framework e arquitetura.

Alguns identificadores internos ainda possuem nomes com erros de grafia, como `coodinators` e `entitys`. Eles fazem parte da geração atual e podem ser corrigidos em uma revisão futura sem alterar o propósito da ferramenta.

---

## Desenvolvimento local

Clone o repositório e instale as dependências em modo editável:

```bash
git clone <url-do-repositorio>
cd architooll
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
- gerar arquivos `.gitignore`, `Dockerfile` e configurações automaticamente;
- evitar sobrescrita de projetos existentes;
- adicionar testes para criação de diretórios e arquivos;
- publicar opções de configuração mais flexíveis;
- oferecer templates de configuração para ferramentas de IA e squads de desenvolvimento.

---

<p align="center"><strong>ArchiTool</strong> — menos tempo configurando, mais tempo desenvolvendo.</p>
