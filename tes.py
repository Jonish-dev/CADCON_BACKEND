from dotenv import load_dotenv
import os

load_dotenv()

print("APP_NAME:", os.getenv("APP_NAME"))
print("MAX_UPLOAD_SIZE:", os.getenv("MAX_UPLOAD_SIZE"))