import json
import os


def load_test_data():

    with open("data/test_data.json", "r") as file:
        return json.load(file)

    data["business_card_path"] = os.path.abspath(
        data["business_card_path"]
    )

    return data