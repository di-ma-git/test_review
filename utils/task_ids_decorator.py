import json
import os
from functools import wraps
from pathlib import Path

from logger import logger


def get_tmp_task_ids_dir() -> Path:
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent
    tmp_task_ids_dir = project_root / "tmp" / "fed_task_ids"
    tmp_task_ids_dir.mkdir(parents=True, exist_ok=True)
    return tmp_task_ids_dir


def save_task_id_to_file(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        if hasattr(result, 'json'):
            data = result.json()
        elif isinstance(result, dict):
            data = result
        else:
            return result

        task_id = data.get('taskId')
        if task_id:
            test_id = os.getenv("TEST_ID")
            current_test_id = test_id or os.getenv('TEST_ID') or None
            if current_test_id:
                save_task_id(task_id, current_test_id)
                logger.info(f"Saved task_id {task_id} for test {current_test_id}")
            else:
                save_task_id(task_id)
                logger.info(f"Saved task_id {task_id} for test current local test")
        return result

    return wrapper


def save_task_id(task_id: str, test_id: str = None):
    tmp_task_ids_dir = get_tmp_task_ids_dir()
    if test_id:
        file_path = tmp_task_ids_dir / f"{test_id}_task_ids.json"
    else:
        file_path = tmp_task_ids_dir / "local_task_ids.json"

    existing_ids = []
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r') as f:
                existing_ids = json.load(f)
        except:
            existing_ids = []

    if task_id not in existing_ids:
        existing_ids.append(task_id)
        with open(file_path, 'w') as f:
            json.dump(existing_ids, f, indent=2)

        logger.info(f"{task_id} saved to file {file_path}")

    return existing_ids


def cleanup_test_task_ids(test_id: str = None):
    tmp_task_ids_dir = get_tmp_task_ids_dir()
    if test_id:
        file_path = tmp_task_ids_dir / f"{test_id}_task_ids.json"
    else:
        file_path = tmp_task_ids_dir / "local_task_ids.json"

    if os.path.exists(file_path):
        os.remove(file_path)
        logger.info(f"{file_path} has been cleared")


def get_task_ids_for_test(test_id: str = None) -> list:
    tmp_task_ids_dir = get_tmp_task_ids_dir()
    if test_id:
        file_path = tmp_task_ids_dir / f"{test_id}_task_ids.json"
    else:
        file_path = tmp_task_ids_dir / "local_task_ids.json"

    if os.path.exists(file_path):
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except:
            return []
    return []
