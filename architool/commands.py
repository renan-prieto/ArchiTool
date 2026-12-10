import typer

from architool.createPath import createPath
from architool.useFramework import useFramework
from architool.createArchive import createArchives
from architool.createPath import getPaths

import json

app = typer.Typer(no_args_is_help=True)

@app.callback()
def main():
    pass

@app.command()
def create(
    directory: str,
    language: str = typer.Option(None, "--language", "-l"),
    framework: str = typer.Option(None, "--framework", "-f"),
    architecture: str = typer.Option(..., "--architecture", "-a"),
    type: str = typer.Option(..., "--type", "-t", help="Type of project to create (backend, frontend, fullstack)"),
):
    if language and framework:
        useFramework(language.lower(), framework.lower(), directory)

    paths = getPaths(architecture.upper())
    createPath(directory, architecture.upper(), type.lower())
    createArchives(language.lower(), paths, directory, type.lower())

@app.command()
def jsonfile(
    init_config: bool = typer.Option(None, "--init-config", "-i", help="Path to the JSON file containing project creation details"),
    use_config: bool = typer.Option(None, "--use-config", "-u", help="Use an existing JSON file to create the project")

):
    if init_config:
        data = {
            "directory": "",
            "language": "",
            "framework": "",
            "architecture": "",
            "type": "",
            "dockerfile": True,
        } 
        with open("config.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    if use_config:
        with open("config.json", 'r') as f:
            config = json.load(f)
            directory = config.get('directory')
            language = config.get('language')
            framework = config.get('framework')
            architecture = config.get('architecture')
            type = config.get('type')
 
        if language and framework != "":
            useFramework(language.lower(), framework.lower(), directory)

        paths = getPaths(architecture.upper())
        createPath(directory, architecture.upper(), type.lower())
        createArchives(language.lower() if language else None, paths, directory, type.lower())
