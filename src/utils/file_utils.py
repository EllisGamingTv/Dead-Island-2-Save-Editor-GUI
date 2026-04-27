import csv
import os

def load_csv(path):
    data = []
    with open(path, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
    return data

def get_data_path():
    base = os.path.dirname(r"C:\Editor\di2save.exe")
    return os.path.join(base, "data")