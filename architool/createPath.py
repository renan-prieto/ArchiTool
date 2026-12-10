import json
import os
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"


def _load_json(filename):
    with open(DATA_DIR / filename, "r", encoding="utf-8") as file:
        return json.load(file)


def getPaths(arch):
    architectures = _load_json("architectures.json")
    return architectures.get(str(arch).upper(), [])


def createPath(directory, arch, type, docker=True, ai_skills=True, modules=None):
    project_types = _load_json("project_types.json")

    if type not in project_types:
        print("Invalid project type.")
        return False

    architecture_paths = getPaths(arch)
    if not architecture_paths:
        print(f"Invalid architecture: {arch}")
        return False

    for path in project_types[type]:
        if path.startswith("docker/") or path == "docker":
            if not docker:
                continue
        if path.startswith(".ia/"):
            if not ai_skills:
                continue

        os.makedirs(os.path.join(directory, path), exist_ok=True)

        if path.endswith("src") or path in ("src/backend", "src/frontend"):
            for folder in architecture_paths:
                os.makedirs(os.path.join(directory, path, folder), exist_ok=True)

    modules = modules or []
    if modules:
        if type in {"backend", "backend-modular", "backend-layered", "backend-multi-service"}:
            module_base = Path(directory) / "src/modules"
            if type == "backend-multi-service":
                module_base = Path(directory) / "src/services"
        elif type == "fullstack":
            module_base = Path(directory) / "backend/src/modules"
        else:
            module_base = None

        if module_base:
            for module in modules:
                os.makedirs(module_base / str(module).strip().replace(" ", "-"), exist_ok=True)

    return True