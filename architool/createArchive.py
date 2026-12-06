import json
import os
from pathlib import Path

def createArchives(language, architecture, project):
    data_file = Path(__file__).parent / "data.json"
    with open(data_file, "r", encoding="utf-8") as file:
        datas = json.load(file)

    extension = datas[language]["extension"]
    
    for path in architecture:
        os.open(f"{project}/src/{path}/{path.capitalize()}Example.{extension}", os.O_CREAT)