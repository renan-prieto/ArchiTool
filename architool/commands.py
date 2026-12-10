import json
from pathlib import Path

import typer

from architool.createArchive import createArchives
from architool.createPath import createPath, getPaths
from architool.useFramework import useFramework


app = typer.Typer(no_args_is_help=True)

SUPPORTED_TYPES = {"backend", "frontend", "fullstack", "monolithic"}
SUPPORTED_ARCHITECTURES = {"MVC", "MVP", "MVVM", "MVVMC", "VIPER"}


@app.callback()
def main():
    pass


def _config_template():
    return {
        "name": "",
        "project_type": "",
        "architecture": "",
        "project_structure": "",
        "backend": {
            "type": "",
            "language": "",
            "framework": "",
            "modules": [],
        },
        "frontend": {
            "language": "",
            "framework": "",
        },
        "features": {
            "docker": True,
            "ai_skills": True,
        },
    }


def _normalize_language(value):
    if not value:
        return None
    normalized = str(value).strip().lower().replace(" ", "")
    return normalized.replace(".", "") if normalized.startswith(("node", "c++", "c/c++")) else normalized


def _validate_config(config):
    name = str(config.get("name") or config.get("directory") or "").strip()
    project_type = str(config.get("project_type") or config.get("type") or "").strip().lower()
    architecture = str(config.get("architecture") or "").strip().upper()

    if not name:
        raise ValueError("Configuração inválida: 'name' é obrigatório.")
    if project_type not in SUPPORTED_TYPES:
        raise ValueError(
            f"Tipo de projeto inválido: '{project_type}'. Use backend, frontend, fullstack ou monolithic."
        )
    if architecture not in SUPPORTED_ARCHITECTURES:
        raise ValueError(
            f"Arquitetura inválida: '{architecture}'. Use MVC, MVP, MVVM, MVVMC ou VIPER."
        )

    return name, project_type, architecture


def create_from_config(config):
    name, project_type, architecture = _validate_config(config)

    backend = config.get("backend") or {}
    frontend = config.get("frontend") or {}
    features = config.get("features") or {}
    docker = bool(features.get("docker", config.get("dockerfile", True)))
    ai_skills = bool(features.get("ai_skills", True))

    structure = str(config.get("project_structure") or "").strip().lower()

    modules = backend.get("modules") or []
    modules = [str(module).strip() for module in modules if str(module).strip()]

    if project_type == "backend" and structure in {"layered", "modular", "multi-service"}:
        effective_type = f"backend-{structure}"
    else:
        effective_type = project_type

    backend_language = _normalize_language(backend.get("language") or config.get("language"))
    frontend_language = _normalize_language(frontend.get("language"))

    if project_type in {"backend", "monolithic"}:
        framework = backend.get("framework")
        if backend_language and framework:
            useFramework(backend_language, str(framework).lower(), name)

    if project_type in {"frontend", "monolithic"}:
        framework = frontend.get("framework")
        if frontend_language and framework:
            useFramework(frontend_language, str(framework).lower(), name)

    if project_type == "monolithic":
        framework = backend.get("framework")
        if backend_language and framework:
            useFramework(backend_language, str(framework).lower(), str(Path(name) / "src/backend"))

        framework = frontend.get("framework")
        if frontend_language and framework:
            useFramework(frontend_language, str(framework).lower(), str(Path(name) / "src/frontend"))

    if project_type == "fullstack":
        backend_framework = backend.get("framework")
        if backend_language and backend_framework:
            useFramework(backend_language, str(backend_framework).lower(), str(Path(name) / "backend"))

        frontend_framework = frontend.get("framework")
        if frontend_language and frontend_framework:
            useFramework(frontend_language, str(frontend_framework).lower(), str(Path(name) / "frontend"))

    paths = getPaths(architecture)
    createPath(
        name,
        architecture,
        effective_type,
        docker=docker,
        ai_skills=ai_skills,
        modules=modules,
    )

    language = backend_language if project_type in {"backend", "monolithic", "fullstack"} else frontend_language
    createArchives(
        language,
        paths,
        name,
        effective_type,
        docker=docker,
        ai_skills=ai_skills,
        modules=modules,
        frontend_language=frontend_language,
    )

    typer.echo(f"Projeto '{name}' criado com arquitetura {architecture} ({project_type}).")


@app.command()
def create(
    directory: str,
    language: str = typer.Option(None, "--language", "-l"),
    framework: str = typer.Option(None, "--framework", "-f"),
    architecture: str = typer.Option(..., "--architecture", "-a"),
    type: str = typer.Option(..., "--type", "-t", help="Tipo do projeto: backend, frontend, fullstack ou monolithic"),
    docker: bool = typer.Option(True, "--docker/--no-docker", help="Incluir ou não arquivos Docker"),
    ai_skills: bool = typer.Option(True, "--ai-skills/--no-ai-skills", help="Incluir ou não habilidades de IA"),
):
    normalized_language = _normalize_language(language)

    normalized_type = type.lower()
    if normalized_type not in SUPPORTED_TYPES:
        raise typer.BadParameter("Tipo inválido. Use backend, frontend, fullstack ou monolithic.")

    normalized_architecture = architecture.upper()
    if normalized_architecture not in SUPPORTED_ARCHITECTURES:
        raise typer.BadParameter("Arquitetura inválida. Use MVC, MVP, MVVM, MVVMC ou VIPER.")

    if normalized_language and framework:
        if normalized_type == "fullstack":
            target = str(Path(directory) / ("backend" if language and language.lower().startswith(("python", "php", "ruby", "node", "java")) else "frontend"))
        elif normalized_type == "monolithic":
            target = str(Path(directory) / ("src/backend" if language and language.lower().startswith(("python", "php", "ruby", "node", "java")) else "src/frontend"))
        else:
            target = directory
        useFramework(normalized_language, framework.lower(), target)

    paths = getPaths(normalized_architecture)
    createPath(directory, normalized_architecture, normalized_type, docker, ai_skills)
    createArchives(
        normalized_language,
        paths,
        directory,
        normalized_type,
        docker=docker,
        ai_skills=ai_skills,
    )


@app.command()
def jsonfile(
    init_config: bool = typer.Option(False, "--init-config", "-i", help="Cria config.json com o modelo atual"),
    use_config: bool = typer.Option(False, "--use-config", "-u", help="Usa config.json para criar o projeto"),
    config_path: str = typer.Option("config.json", "--config", "-c", help="Caminho do arquivo de configuração"),
):
    path = Path(config_path)

    if init_config:
        with path.open("w", encoding="utf-8") as file:
            json.dump(_config_template(), file, indent=4, ensure_ascii=False)
        typer.echo(f"Arquivo de configuração criado em '{path}'.")

    if use_config:
        if not path.exists():
            raise typer.BadParameter(f"Arquivo de configuração não encontrado: {path}")

        with path.open("r", encoding="utf-8") as file:
            config = json.load(file)

        try:
            create_from_config(config)
        except (ValueError, json.JSONDecodeError) as error:
            raise typer.BadParameter(str(error)) from error
