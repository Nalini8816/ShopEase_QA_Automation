
from pathlib import Path
import yaml


PROJECT_ROOT = Path(__file__).resolve().parent.parent

CONFIG_PATH = PROJECT_ROOT / "config" / "config.yaml"


def load_config():

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:

        config = yaml.safe_load(file)

    return config


CONFIG = load_config()

BASE_URL = CONFIG["application"]["base_url"]

BROWSER = CONFIG["execution"]["browser"]

ENGINE = CONFIG["execution"]["engine"]

HEADLESS = CONFIG["execution"]["headless"]

TIMEOUT = CONFIG["execution"]["timeout"]
