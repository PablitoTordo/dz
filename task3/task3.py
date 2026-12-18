import sys
import json

if len(sys.argv) != 4:
    print('Ошибка. Введите 3 пути к 3 файлам')
    sys.exit(1)

def load_json(arg: str):
    with open(arg, encoding="utf-8") as f:
        return json.load(f)

values = load_json(sys.argv[1])
tests = load_json(sys.argv[2])

res = {}
for dict in values["values"]:
    res.setdefault(dict["id"],dict["value"])

def rec_tree(dict):
    if "value" in dict:
        dict["value"] = res.get(dict["id"])
    if "values" in dict:
        for nested_dict in dict["values"]:
            rec_tree(nested_dict)

for dict in tests["tests"]:
    rec_tree(dict)

with open(sys.argv[3], "w", encoding="utf-8") as f:
    json.dump(tests, f, indent=1)
