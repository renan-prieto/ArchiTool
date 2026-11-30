import json
import os 

def useFramework(language, framework, project):
    with open("src/data.json", "r", encoding="utf-8") as file:
        datas = json.load(file)

    command = datas[language][framework].format(project=project)
    os.system(f"{command}")
