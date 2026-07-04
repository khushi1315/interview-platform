from supabase import create_client, Client
import os
from typing import Optional
from app.core.config import settings

_supabase: Optional[Client] = None

def get_supabase_client() -> Client:
    global _supabase
    if _supabase is None:
        _supabase = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
    return _supabase

def upload_file_to_storage(bucket: str, path: str, file_data: bytes) -> str:
    supabase = get_supabase_client()

    # Upload file
    response = supabase.storage.from_(bucket).upload(path, file_data)

    if response.status_code != 200:
        raise Exception(f"Failed to upload file: {response.error_message}")

    # Get public URL
    public_url = supabase.storage.from_(bucket).get_public_url(path)
    return public_url

def get_file_url(bucket: str, path: str) -> str:
    supabase = get_supabase_client()
    return supabase.storage.from_(bucket).get_public_url(path)

def delete_file(bucket: str, path: str) -> None:
    supabase = get_supabase_client()
    supabase.storage.from_(bucket).remove([path])