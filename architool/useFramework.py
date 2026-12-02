import json
import os
from pathlib import Path

def useFramework(language, framework, project):
    data_file = Path(__file__).parent / "data.json"
    with open(data_file, "r", encoding="utf-8") as file:
        datas = json.load(file)

    command = datas[language][framework].format(project=project)
    os.system(f"{command}")
