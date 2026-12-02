# ArchiTool

> Uma ferramenta para automatizar a criação de estruturas de projetos, agilizando o início do desenvolvimento de software.

## Ideia do Projeto

O **ArchiTool** é uma ferramenta desenvolvida para facilitar e acelerar a criação da estrutura inicial de projetos de software.

A proposta é permitir que desenvolvedores criem arquiteturas de pastas e arquivos de maneira automatizada, selecionando a linguagem de programação, o framework e a arquitetura desejada.

A ferramenta contará com modelos previamente preparados, contendo estruturas de diretórios e arquivos de exemplo, facilitando a organização e padronização dos projetos desde o início.

Além disso, terá suporte aos frameworks mais utilizados de cada linguagem, permitindo que o desenvolvedor comece a trabalhar sem precisar configurar manualmente toda a estrutura inicial.

## Público-alvo

- Startups que precisam agilizar o início de novos projetos.
- Desenvolvedores que desejam automatizar a configuração inicial de seus projetos.
- Desenvolvedores iniciantes que procuram exemplos de arquiteturas e organização de código.
- Equipes de desenvolvimento que buscam padronizar suas estruturas de projetos.

## Instalação

Dentro da raiz do projeto, com o ambiente virtual ativo:

```bash
pip install -e .
```

Isso instala o comando `architool` no ambiente. Para tê-lo disponível globalmente (fora do projeto), use o [pipx](https://pipx.pypa.io/):

```bash
pipx install .
```

## Como utilizar
> **Tenha em mente que é necessário ter o suporte a criação do framework que será usado.**
``` bash
architool create [diretorio] -l [linguagem] -f [framework-da-linguagem] -a [arquitetura]
```
### Parâmentros
``` bash
--language, -l -> definem a linguagem | -não obrigatório

--framework, -f -> definem o framework | -não obrigatório

--architecture, -a -> definem a arquitetura | -OBRIGATÓRIO
```

## Planejamento Técnico

| Característica      | Definição                                         |
| ------------------- | ------------------------------------------------- |
| Linguagem principal | Python                                            |
| Objetivo            | Automação de estruturas de projetos               |
| Formato             | Ferramenta de linha de comando (CLI)              |

## Suporte a Linguagens e Frameworks

A ferramenta pretende oferecer suporte a diferentes linguagens de programação e seus respectivos frameworks.

**Legenda:**

- ❌ Não implementado.
- 🟡 Em desenvolvimento.
- ✅ Implementado.

#### Python 🟡
  - 🟡 FastAPI
  - 🟡 Django


#### PHP 🟡
  - 🟡 Laravel
  - 🟡 Symfony
  - 🟡 CodeIgniter
  - 🟡 CakePHP

#### Ruby 🟡
  - 🟡 Ruby on Rails
  - 🟡 Hanami

#### C/C++ 🟡 

#### Rust 🟡
  - 🟡 Tauri

#### JavaScript 🟡 
  - 🟡 React
  - 🟡 Vue.js
  - 🟡 Angular
  - 🟡 Svelte
  - 🟡 Astro

#### Node.js 🟡
  - 🟡 Express.js
  - 🟡 NestJS
  - 🟡 Fastify
  - 🟡 Hono

#### TypeScript 🟡
  - 🟡 Next.js
  - 🟡 NestJS
  - 🟡 Angular
  - 🟡 Nuxt
  - 🟡 SvelteKit

#### React 🟡 
  - 🟡 Next.js
  - 🟡 React Native
  - 🟡 Expo
  - 🟡 Gatsby
  - 🟡 React Router

#### Java 🟡 
  - 🟡 Spring Boot
  - 🟡 Quarkus
  - 🟡 Micronaut

#### Zig 🟡 



## Propósito

O principal objetivo do Projeto ArchiTool é reduzir o tempo gasto na configuração inicial de projetos, oferecendo estruturas organizadas, exemplos práticos e suporte a diferentes tecnologias.

A ferramenta busca transformar uma tarefa repetitiva em um processo simples, rápido e padronizado.

---

**ArchiTool** — Menos tempo configurando, mais tempo desenvolvendo.
# ArchiTool
