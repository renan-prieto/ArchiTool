import os

ARCHITECTURES = {
    "MVC": ["models", "views", "controllers"],
    "MVP": ["models", "views", "presenters"],
    "MVVM": ["models", "views", "viewmodels"],
    "MVVMC": ["models", "views", "viewmodels", "coordinators"],
    "VIPER": ["views", "interactors", "presenters", "entities", "routes"]
}

PROJECT_TYPES = {
    "fullstack": [
        "backend/src",
        "frontend/src",
        "database/migrations",
        "docker/frontend",
        "docker/backend",
        ".ia/skills"
    ],
    "monolithic": [
        "src/backend",
        "src/frontend",
        "src/database/migrations",
        "docker",
        ".ia/skills"
    ],
    "front_back_end": [
        "src",
        "docker",
        ".ia/skills"
    ]
}

def getPaths(arch):
    return ARCHITECTURES.get(arch, [])

def createPath(directory, arch, type):    
    if type not in PROJECT_TYPES:
        print("Invalid project type.")
        return
    
    paths = PROJECT_TYPES[type]

    for path in paths:
        os.makedirs(
            os.path.join(directory, path),
            exist_ok=True
        )

        architecture_paths = getPaths(arch)

        for base in paths:
            if base.endswith("src") or base in ("src/backend", "src/frontend"):
                for folder in architecture_paths:
                    os.makedirs(
                        os.path.join(directory, base, folder),
                        exist_ok=True
                    )