
import json
from pathlib import Path


PROJECT_PATHS = {
    "fullstack": ["backend/src", "frontend/src"],
    "monolithic": ["src/backend", "src/frontend"],
    "backend": ["src"],
    "frontend": ["src"]
}

EXTRA_FILES = {
    "fullstack": [
        "docker/frontend/Dockerfile",
        "docker/backend/Dockerfile",
        ".env.example",
        "docker-compose.yml",
        ".dockerignore"
    ],
    "monolithic": [
        ".env.example",
        "docker-compose.yml",
        ".dockerignore"
    ]
}


def createArchives(language, architecture, project, type):
    data_file = Path(__file__).parent / "data.json"

    with open(data_file, encoding="utf-8") as file:
        extension = json.load(file)[language]["extension"]

    if type not in PROJECT_PATHS:
        print("Invalid project type.")
        return

    root = Path(project)

    for base in PROJECT_PATHS[type]:
        for folder in architecture:
            file = root / base / folder / f"{folder.capitalize()}Example.{extension}"
            file.touch(exist_ok=True)

    for file in EXTRA_FILES.get(type, []):
        (root / file).touch(exist_ok=True)
