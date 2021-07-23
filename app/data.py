import os
import json
import app.config as config


platforms = {}
mirrors = {}

def __load_platforms():
    global platforms
    platforms = {}

    with open(os.path.join(config.BASE_DIR, "data/platforms.json")) as f:
        platforms = json.load(f)

    return


def __load_mirrors():
    global mirrors
    mirrors = {}

    with open(os.path.join(config.BASE_DIR, "data/mirrors.json")) as f:
        mirrors = json.load(f)

    return

def load():
    __load_platforms()
    __load_mirrors()
    return