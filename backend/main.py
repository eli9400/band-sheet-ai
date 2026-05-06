from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException, UploadFile
from mutagen import File as MutagenFile

app = FastAPI(title="band-sheet-ai-api")

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "storage" / "audio_uploads"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "band-sheet-ai-api"}


def _is_audio_content_type(content_type: str | None) -> bool:
    return bool(content_type and content_type.startswith("audio/"))


def _build_stored_filename(original_filename: str) -> str:
    extension = Path(original_filename).suffix
    return f"{uuid4()}{extension}"


def _extract_audio_info(file_path: Path, mime_type: str) -> dict[str, float | int | str]:
    audio_file = MutagenFile(file_path)
    if audio_file is None or audio_file.info is None:
        raise ValueError("Audio metadata could not be parsed.")

    info = audio_file.info

    duration_seconds = float(getattr(info, "length", 0.0) or 0.0)
    bitrate = int(getattr(info, "bitrate", 0) or 0)
    sample_rate = int(getattr(info, "sample_rate", 0) or 0)
    channels = int(getattr(info, "channels", 0) or 0)
    file_size_mb = round(file_path.stat().st_size / (1024 * 1024), 3)

    return {
        "duration_seconds": round(duration_seconds, 2),
        "bitrate": bitrate,
        "sample_rate": sample_rate,
        "channels": channels,
        "file_size_mb": file_size_mb,
        "mime_type": mime_type,
    }


@app.post("/api/upload-audio")
async def upload_audio(audio_file: UploadFile) -> dict[str, str | bool | dict[str, float | int | str]]:
    destination: Path | None = None

    try:
        if not _is_audio_content_type(audio_file.content_type):
            raise HTTPException(status_code=400, detail="Only audio files are allowed.")

        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

        original_filename = Path(audio_file.filename or "audio-file").name
        stored_filename = _build_stored_filename(original_filename)
        destination = UPLOAD_DIR / stored_filename

        with destination.open("wb") as output_file:
            while True:
                chunk = await audio_file.read(1024 * 1024)
                if not chunk:
                    break
                output_file.write(chunk)

        audio_info = _extract_audio_info(destination, audio_file.content_type or "application/octet-stream")

        return {
            "success": True,
            "filename": stored_filename,
            "original_filename": original_filename,
            "audio_info": audio_info,
        }
    except HTTPException:
        raise
    except Exception as exc:
        if destination and destination.exists():
            destination.unlink(missing_ok=True)
        raise HTTPException(status_code=422, detail=f"Failed to analyze audio metadata: {exc}") from exc
    finally:
        await audio_file.close()
