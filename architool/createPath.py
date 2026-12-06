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

def createPath(directory, arch, paths):    
    if os.path.isdir(directory):
        pass
    else:
        os.mkdir(directory)
    os.mkdir(f"{directory}/src")
    
    for i in paths:
        os.mkdir(f"{directory}/src/{i}")

