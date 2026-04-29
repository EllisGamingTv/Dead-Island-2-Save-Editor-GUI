import os
import csv
from utils.file_utils import get_data_path

def load_rarities():
    
    inventory_path = os.path.join(get_data_path(), "inventory")

    rarities = []
    mapping = {}

    with open(os.path.join(inventory_path, "rarities.csv"), newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ui = row["ui_name"]
            internal = row["name"]

            rarities.append(ui)
            mapping[ui] = internal

    return rarities, mapping