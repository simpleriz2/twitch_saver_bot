import json

def get_config():
    with open("config/config.json",'r') as f:
        json_str = f.read()
    return json.loads(json_str)    


