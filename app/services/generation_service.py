from pathlib import Path
import json

from app.parser.pdf_parser import PDFParser


class GenerationService:

    GENERATED_DIR = Path("generated")

    @classmethod
    def generate(cls, job_id: str):

        pdf_path = Path("upload") / f"{job_id}.pdf"

        if not pdf_path.exists():
            raise FileNotFoundError("Uploaded PDF not found.")

        parsed_data = PDFParser.parse(str(pdf_path))

        cls.GENERATED_DIR.mkdir(exist_ok=True)

        json_path = cls.GENERATED_DIR / f"{job_id}.json"

        with open(json_path, "w", encoding="utf-8") as file:
            json.dump(parsed_data, file, indent=4)

        return {
            "job_id": job_id,
            "json_path": json_path.as_posix(),
            "status": "generated"
        }