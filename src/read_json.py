# read_json.py

import json
import os

def read_json():
    """
    Load and return configuration data from the local settings.json file.

    The file is expected to be located in the same directory as this module.
    If the file does not exist or is empty, a FileNotFoundError is raised.

    Returns:
        dict: Parsed JSON configuration data.

    Raises:
        FileNotFoundError: If the settings.json file is missing or empty.
        json.JSONDecodeError: If the file content is not valid JSON.
    """
    base_dir = os.path.dirname(__file__)
    path = os.path.join(base_dir, 'settings.json')
    
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        raise FileNotFoundError(f"settings.json não encontrado ou vazio em {path}")
    
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)