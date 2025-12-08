import json

def init_json(filename='data/data_amazon.json'):
    with open(filename, 'w') as f:
        json.dump([], f)

def write_json(new_data, filename='data/data_amazon.json'):
    with open(filename, 'r+') as file:
        file_data = json.load(file)
        file_data.append(new_data)
        file.seek(0)
        json.dump(file_data, file, indent=4)
