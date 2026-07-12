from pathlib import Path
import shutil


class LocalStorage:

    UPLOAD_DIR = Path("upload")

    @classmethod
    def save_pdf(cls, file, filename: str):

        cls.UPLOAD_DIR.mkdir(exist_ok=True)

        destination = cls.UPLOAD_DIR / filename

        with destination.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return str(destination)