import json
import os
import shlex
import subprocess
from pathlib import Path


def useFramework(language, framework, project):
    data_file = Path(__file__).parent / "data" / "languages.json"

    with data_file.open("r", encoding="utf-8") as file:
        datas = json.load(file)

    language_data = datas.get(language.lower())
    if not language_data:
        print(f"Invalid language: {language}")
        return False

    command_template = language_data.get(framework.lower())
    if not command_template:
        print(f"Invalid framework '{framework}' for language '{language}'.")
        return False

    target = Path(project).expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)

    if target.exists() and any(target.iterdir()):
        print(f"Diretório '{target}' já contém arquivos; scaffold '{framework}' ignorado para evitar sobrescrita.")
        return False

    if target.exists() and target.is_dir():
        target.rmdir()

    command = command_template.format(project=target.name)
    environment = os.environ.copy()
    environment["CI"] = "1"
    environment["npm_config_yes"] = "true"

    try:
        result = subprocess.run(
            shlex.split(command),
            cwd=target.parent,
            env=environment,
            check=False,
            text=True,
            timeout=300,
        )
    except FileNotFoundError as error:
        print(f"Não foi possível executar o framework: {error}")
        return False
    except subprocess.TimeoutExpired:
        print(f"O scaffold '{framework}' excedeu o tempo limite de 5 minutos.")
        return False

    if result.returncode != 0:
        print(f"Falha ao executar o scaffold '{framework}' (código {result.returncode}).")
        return False

    return True
