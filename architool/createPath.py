import os

def getPaths(arch):
    if arch == "MVC":
        paths = ["models", "views", "controllers"]
    elif arch == "MVP":
        paths = ["models", "views", "presenters"]
    elif arch == "MVVM":
        paths = ["models", "views", "viewmodels"]
    elif arch == "MVVMC":
        paths = ["models", "views", "viewmodels", "coodinators"]
    elif arch == "VIPER":
        paths = ["views", "interactors", "presenters", "entitys", "routes"]
    return paths

def createPath(directory, arch, paths, type):    
    if os.path.isdir(directory) == False:
        os.mkdir(directory)
    if type == "fullstack":
        os.mkdir(f"{directory}/backend")
        os.mkdir(f"{directory}/backend/src")

        os.mkdir(f"{directory}/frontend")
        os.mkdir(f"{directory}/frontend/src")


        os.mkdir(f"{directory}/database")

        os.mkdir(f"{directory}/docker")
        os.mkdir(f"{directory}/docker/frontend")
        os.mkdir(f"{directory}/docker/backend")

        os.mkdir(f"{directory}/.ia")
        os.mkdir(f"{directory}/.ia/skills")

        for i in paths:
            os.mkdir(f"{directory}/backend/src/{i}")
            os.mkdir(f"{directory}/frontend/src/{i}")

    else:
        os.mkdir(f"{directory}/src")
    
        for i in paths:
            os.mkdir(f"{directory}/src/{i}")

