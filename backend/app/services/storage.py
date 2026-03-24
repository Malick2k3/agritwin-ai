from pathlib import Path
from uuid import uuid4

from app.core.config import get_settings


def save_upload_file(file_bytes: bytes, original_filename: str, user_id: int) -> tuple[str, str]:
    settings = get_settings()
    upload_root = Path(settings.upload_dir).resolve()
    upload_root.mkdir(parents=True, exist_ok=True)

    extension = Path(original_filename).suffix.lower() or ".bin"
    stored_filename = f"user-{user_id}-{uuid4().hex}{extension}"
    target_path = upload_root / stored_filename
    target_path.write_bytes(file_bytes)

    return stored_filename, str(target_path)
