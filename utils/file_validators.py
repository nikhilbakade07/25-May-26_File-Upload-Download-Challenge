import os
from config.settings import Settings

def validate_file_name(file_path: str, expected_name: str):
    base_name = os.path.basename(file_path)
    assert base_name == expected_name, f"File name deviation detected! Found: {base_name}"

def validate_file_size(file_path: str):
    stat_info = os.stat(file_path)
    size_mb = stat_info.st_size / (1024 * 1024)
    assert stat_info.st_size > 0, "Error: Downloaded file size is empty."
    assert size_mb <= Settings.MAX_FILE_SIZE_MB, f"File exceeds framework thresholds: {size_mb} MB"

def validate_file_type(file_path: str):
    _, ext = os.path.splitext(file_path)
    assert ext.lower() not in Settings.BLOCKED_EXTENSIONS, f"Dangerous execution extension intercepted: {ext}"