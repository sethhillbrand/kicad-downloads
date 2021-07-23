import os
import json
import app.config as config


def load_platforms():
    platforms = {}

    with open(os.path.join(config.BASE_DIR, "data/platforms.json")) as f:
        platforms = json.load(f)

    return platforms


def load_mirrors():
    mirrors = {}

    with open(os.path.join(config.BASE_DIR, "data/mirrors.json")) as f:
        mirrors = json.load(f)

    return mirrors