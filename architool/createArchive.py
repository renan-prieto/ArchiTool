import json
from pathlib import Path


DATA_DIR = Path(__file__).parent / "data"


def _load_json(filename):
    with open(DATA_DIR / filename, "r", encoding="utf-8") as file:
        return json.load(file)


def createArchives(language, architecture, project, type, docker=True, ai_skills=True, modules=None, frontend_language=None):
    project_paths = _load_json("project_paths.json")
    extra_files = _load_json("extra_files.json")

    languages = _load_json("languages.json")

    def get_extension(value):
        if not value:
            return None
        language_data = languages.get(str(value).lower())
        return language_data["extension"] if language_data else None

    backend_extension = get_extension(language)

    if type not in project_paths and type not in ("backend-layered", "backend-modular", "backend-multi-service"):
        print("Invalid project type.")
        return False

    root = Path(project)

    bases = project_paths.get(type, ["src"])
    if type == "backend-layered":
        bases = ["src"]
    elif type == "backend-modular":
        bases = ["src/modules"]

    for base in bases:
        if "frontend" in base:
            extension = get_extension(frontend_language)
        else:
            extension = backend_extension

        for folder in architecture:
            filename = f"{folder.capitalize()}Example"
            if extension:
                filename += f".{extension}"
            file = root / base / folder / filename
            file.parent.mkdir(parents=True, exist_ok=True)
            file.touch(exist_ok=True)

    if type in extra_files:
        for file in extra_files[type]:
            if file.startswith("docker/") and not docker:
                continue
            if file in {"docker-compose.yml", ".dockerignore"} and not docker:
                continue
            if file == ".env.example" and not docker:
                continue

            target = root / file
            target.parent.mkdir(parents=True, exist_ok=True)
            target.touch(exist_ok=True)

    if docker and type in {"fullstack", "monolithic", "backend", "frontend", "backend-layered", "backend-modular", "backend-multi-service"}:
        docker_dir = root / ("docker" if type != "fullstack" else "docker")
        docker_dir.mkdir(parents=True, exist_ok=True)

    modules = modules or []
    if modules:
        if type in {"backend", "backend-modular", "backend-layered"}:
            module_base = root / "src/modules"
        elif type == "backend-multi-service":
            module_base = root / "src/services"
        elif type == "fullstack":
            module_base = root / "backend/src/modules"
        else:
            module_base = None

        if module_base:
            for module in modules:
                (module_base / str(module).strip().replace(" ", "-")).mkdir(parents=True, exist_ok=True)

    if not ai_skills:
        ai_dir = root / ".ia"
        if ai_dir.exists() and not any(ai_dir.iterdir()):
            ai_dir.rmdir()

    return True
