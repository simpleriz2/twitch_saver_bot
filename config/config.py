import json

def get_config():
    with open("config/config.json", 'r') as f:
        config = json.load(f)

    with open("config/secrets.json", 'r') as f:
        secrets = json.load(f)

    config['secrets'] = secrets

    return config


class auto_config:
    def __getitem__(self, key):
        return get_config()[key]
    
def get_auto_config():
    return auto_config()


