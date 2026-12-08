import typer

from architool.createPath import createPath
from architool.useFramework import useFramework
from architool.createArchive import createArchives
from architool.createPath import getPaths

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
    type: str = typer.Option(..., "--type", "-t", help="Type of project to create (backend, frontend, fullstack)")
):
    if language and framework:
        useFramework(language.lower(), framework.lower(), directory)

    paths = getPaths(architecture.upper())
    createPath(directory, architecture.upper(), paths, type.lower())
    createArchives(language.lower(), paths, directory, type.lower())
