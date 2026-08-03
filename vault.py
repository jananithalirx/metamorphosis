# vault.py
import os
import json
import shutil
from datetime import datetime

VAULT_FOLDER_NAME = ".met_vault"
METADATA_FILE = "metadata.json"

def get_vault_path(workspace_path):
    return os.path.join(workspace_path, VAULT_FOLDER_NAME)

def get_metadata_path(workspace_path):
    return os.path.join(get_vault_path(workspace_path), METADATA_FILE)

def ensure_vault_exists(workspace_path):
    vault_path = get_vault_path(workspace_path)
    backups_path = os.path.join(vault_path, "backups")

    if not os.path.exists(vault_path):
        os.makedirs(backups_path)
        print(f"New vault created at: {vault_path}")
    else:
        print(f"Vault already exists at: {vault_path}")

def load_metadata(workspace_path):
    meta_path = get_metadata_path(workspace_path)
    if not os.path.exists(meta_path):
        return {}
    with open(meta_path, "r") as f:
        return json.load(f)

def save_metadata(workspace_path, metadata):
    meta_path = get_metadata_path(workspace_path)
    with open(meta_path, "w") as f:
        json.dump(metadata, f, indent=2)

def push_file(workspace_path, filename):
    file_path = os.path.join(workspace_path, filename)

    if not os.path.isfile(file_path):
        return None, f"Error: '{filename}' does not exist in the workspace."

    metadata = load_metadata(workspace_path)
    versions = metadata.get(filename, [])
    new_version = len(versions) + 1

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_filename = f"{filename}.v{new_version}"
    backup_path = os.path.join(get_vault_path(workspace_path), "backups", backup_filename)

    shutil.copy2(file_path, backup_path)

    versions.append({"version": new_version, "timestamp": timestamp})
    metadata[filename] = versions
    save_metadata(workspace_path, metadata)

    return new_version, None

def get_history(workspace_path):
    """Returns the full metadata dict for display"""
    return load_metadata(workspace_path)