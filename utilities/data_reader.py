
import json

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def read_json(file_name):

    file_path = PROJECT_ROOT / "test_data" / file_name

    with open(file_path, "r", encoding="utf-8") as file:

        return json.load(file)


def get_login_users():

    data = read_json("users.json")

    return data["login_users"]
