import json
from pathlib import Path


DATA_DIR = Path(__file__).parent / "data"


def _load_json(filename):
    with open(DATA_DIR / filename, "r", encoding="utf-8") as file:
        return json.load(file)


def _dockerfile_content(language, app_path, frontend=False):
    normalized_language = str(language or ("javascript" if frontend else "python")).lower()
    app_path = app_path.rstrip("/")
    source = f"COPY {app_path or '.'}/ ./"

    if normalized_language in {"python", "py"}:
        return (
            "FROM python:3.12-slim\n"
            "WORKDIR /app\n"
            f"{source}\n"
            "RUN if [ -f requirements.txt ]; then pip install --no-cache-dir -r requirements.txt; fi\n"
            "ENV PYTHONUNBUFFERED=1\n"
            "EXPOSE 8000\n"
            'CMD [\"python\", \"-m\", \"http.server\", \"8000\"]\n'
        )

    if normalized_language in {"javascript", "js", "typescript", "ts", "node", "nodejs", "react"}:
        return (
            "FROM node:22-alpine\n"
            "WORKDIR /app\n"
            f"{source}\n"
            "RUN if [ -f package-lock.json ]; then npm ci; elif [ -f package.json ]; then npm install; fi\n"
            "EXPOSE 3000\n"
            'CMD [\"sh\", \"-c\", \"if [ -f package.json ]; then npm run dev -- --host 0.0.0.0 --port 3000; else npx --yes serve . --listen 0.0.0.0:3000; fi\"]\n'
        )

    if normalized_language == "php":
        return (
            "FROM php:8.3-cli\n"
            "WORKDIR /app\n"
            f"{source}\n"
            "EXPOSE 8000\n"
            'CMD [\"php\", \"-S\", \"0.0.0.0:8000\", \"-t\", \".\"]\n'
        )

    if normalized_language == "ruby":
        return (
            "FROM ruby:3.3-alpine\n"
            "WORKDIR /app\n"
            f"{source}\n"
            "RUN if [ -f Gemfile ]; then bundle install; fi\n"
            "EXPOSE 3000\n"
            'CMD [\"sh\", \"-c\", \"if [ -f Gemfile ]; then bundle exec ruby app.rb; else ruby -run -e httpd . -p 3000 -b 0.0.0.0; fi\"]\n'
        )

    if normalized_language == "java":
        return (
            "FROM eclipse-temurin:21-jdk\n"
            "WORKDIR /app\n"
            f"{source}\n"
            "EXPOSE 8080\n"
            'CMD [\"sh\", \"-c\", \"if [ -f app.jar ]; then java -jar app.jar; else sleep infinity; fi\"]\n'
        )

    return (
        "FROM alpine:3.20\n"
        "WORKDIR /app\n"
        f"{source}\n"
        'CMD [\"sh\"]\n'
    )


def _compose_content(project_type):
    backend_path = "backend" if project_type == "fullstack" else "src/backend"
    frontend_path = "frontend" if project_type == "fullstack" else "src/frontend"
    return (
        "services:\n"
        "  backend:\n"
        "    build:\n"
        "      context: .\n"
        "      dockerfile: docker/backend/Dockerfile\n"
        "    ports:\n"
        "      - \"${BACKEND_PORT:-8000}:8000\"\n"
        f"    volumes:\n      - ./{backend_path}:/app\n"
        "  frontend:\n"
        "    build:\n"
        "      context: .\n"
        "      dockerfile: docker/frontend/Dockerfile\n"
        "    ports:\n"
        "      - \"${FRONTEND_PORT:-3000}:3000\"\n"
        f"    volumes:\n      - ./{frontend_path}:/app\n      - /app/node_modules\n"
        "    depends_on:\n"
        "      - backend\n"
    )


def _write_if_missing(path, content):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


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
            if file.startswith("docker/") and file.endswith("/Dockerfile"):
                is_frontend = "/frontend/" in file
                docker_language = frontend_language if is_frontend else language
                app_path = {
                    "fullstack": "frontend" if is_frontend else "backend",
                    "monolithic": "src/frontend" if is_frontend else "src/backend",
                }.get(type, ".")
                _write_if_missing(
                    target,
                    _dockerfile_content(docker_language, app_path, is_frontend),
                )
            elif file == "docker-compose.yml":
                _write_if_missing(target, _compose_content(type))
            elif file == ".dockerignore":
                _write_if_missing(
                    target,
                    ".git\n.venv\nvenv\n__pycache__\n*.py[cod]\nnode_modules\n.env\nbuild\ndist\n",
                )
            elif file == ".env.example":
                _write_if_missing(
                    target,
                    "APP_ENV=development\nBACKEND_PORT=8000\nFRONTEND_PORT=3000\n",
                )
            else:
                target.touch(exist_ok=True)

    if docker and type in {"backend-layered", "backend-modular", "backend-multi-service"}:
        dockerfile = root / "docker/backend/Dockerfile"
        dockerfile.parent.mkdir(parents=True, exist_ok=True)
        _write_if_missing(dockerfile, _dockerfile_content(language, "."))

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

    if ai_skills:
        skills_template = DATA_DIR / "skills"
        for skill_file in skills_template.rglob("SKILL.md"):
            target = root / ".ia" / "skills" / skill_file.relative_to(skills_template)
            _write_if_missing(target, skill_file.read_text(encoding="utf-8"))

    if not ai_skills:
        ai_dir = root / ".ia"
        if ai_dir.exists() and not any(ai_dir.iterdir()):
            ai_dir.rmdir()

    return True
