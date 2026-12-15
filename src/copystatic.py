import os, shutil


def copystatic(source, destination):
    if not os.path.exists(source):
        raise Exception("Path does not exist")
    if os.path.exists(destination):
        shutil.rmtree(destination)
    os.mkdir(destination)
    for content in os.listdir(source):
        path = os.path.join(source, content)
        print(path)
        if not os.path.isfile(path):
            copystatic(path, os.path.join(destination, content))
        else:
            shutil.copy(path, destination)
