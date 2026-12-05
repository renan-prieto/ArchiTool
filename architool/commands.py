import typer

from architool.createPath import createPath
from architool.useFramework import useFramework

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
):
    if language and framework:
        useFramework(language.lower(), framework.lower(), directory)

    createPath(directory, architecture.upper())
