from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
import uuid
from rembg import remove
from PIL import Image
import io
import os

app = FastAPI(title="Background Remove API")

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "results"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

@app.post("/remove-bg/")
async def remove_bg(file: UploadFile = File(...)):
    try:
        # Read image bytes
        image_bytes = await file.read()

        # Remove background
        result = remove(image_bytes)

        # Save result as PNG
        input_filename = f"{uuid.uuid4().hex}_{file.filename}"
        output_filename = input_filename.replace(".", "_no_bg.")  # safe
        output_path = os.path.join(RESULT_FOLDER, output_filename)

        img = Image.open(io.BytesIO(result))
        img.save(output_path, format="PNG")

        return FileResponse(output_path, media_type="image/png", filename="no_bg.png")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
