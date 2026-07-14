from uuid import uuid4
from app.storage.localstorage import LocalStorage
class UploadService:
    @staticmethod
    def upload(file):
        job_id = str(uuid4())

        stored_filename = f"{job_id}.pdf"

        file_path = LocalStorage.save_pdf(file, stored_filename)
        # print(f"File uploaded successfully with job_id: {job_id}, stored_filename: {stored_filename}")

        return {
            "job_id": job_id,
            "stored_filename": stored_filename,
            "file_path": file_path,
            "status": "uploaded"
        }