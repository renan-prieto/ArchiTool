import json
import os
from pathlib import Path

def createArchives(language, architecture, project, type):
    data_file = Path(__file__).parent / "data.json"
    with open(data_file, "r", encoding="utf-8") as file:
        datas = json.load(file)

    extension = datas[language]["extension"]
    
    if type == "fullstack":
        for path in architecture:
            os.open(f"{project}/backend/src/{path}/{path.capitalize()}Example.{extension}", os.O_CREAT)
            os.open(f"{project}/frontend/src/{path}/{path.capitalize()}Example.{extension}", os.O_CREAT)
            os.open(f"{project}/.env.example", os.O_CREAT)
            os.open(f"{project}/docker-compose.yml", os.O_CREAT)
            os.open(f"{project}/docker/frontend/Dockerfile", os.O_CREAT)
            os.open(f"{project}/docker/backend/Dockerfile", os.O_CREAT)
            
    for path in architecture:
        os.open(f"{project}/src/{path}/{path.capitalize()}Example.{extension}", os.O_CREAT)