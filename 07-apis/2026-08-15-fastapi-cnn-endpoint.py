# app/main.py

import os
import cv2
import numpy as np
import torch
import torch.nn.functional as F
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# adds the project root to Python's import search path so we can import
# model.py from the parent folder (app/ is a subfolder)

from model import CeniviewCNN

app = FastAPI(title="Ceniview NTD Diagnostic API")
# creates the FastAPI application object — this "app" is what uvicorn runs

CLASS_NAMES = ["control", "onchocerciasis", "lymphatic_filariasis"]
# same order as CLASS_TO_IDX during training — this MUST match exactly,
# or your predictions will map to the wrong disease name

MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "models", "ceniview_cnn.pth")

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = CeniviewCNN(num_classes=3)
model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
# load_state_dict copies the saved weights into a freshly-built model architecture
# map_location=device ensures it loads correctly even if you trained on GPU
# but you're now running inference on CPU (or vice versa)

model.to(device)
model.eval()
# eval() mode ONCE at startup — inference should never be in train() mode


def preprocess_image(image_bytes):
    """Convert raw uploaded bytes into a model-ready tensor."""
    np_arr = np.frombuffer(image_bytes, np.uint8)
    # interprets the raw byte string as a flat array of unsigned 8-bit integers

    img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    # decodes those bytes as an actual image (JPG/PNG) into a normal BGR numpy array
    # this is the cv2 equivalent of cv2.imread, but reading from memory not disk

    img = cv2.resize(img, (128, 128))
    # force it to the exact size the CNN was trained on — mismatched sizes
    # will crash at the first Linear layer since flattened dimensions won't match

    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = img.astype(np.float32) / 255.0
    img = np.transpose(img, (2, 0, 1))
    # same three preprocessing steps as training — MUST match exactly,
    # a model is only as reliable as its train/inference consistency

    tensor = torch.from_numpy(img).unsqueeze(0)
    # unsqueeze(0) adds a batch dimension at position 0:
    # shape goes from (3, 128, 128) -> (1, 3, 128, 128)
    # the model always expects a BATCH, even if that batch has just 1 image

    return tensor.to(device)


@app.get("/")
def root():
    return {"message": "Ceniview API is running"}
    # for a GET request, whatever you return here (a dict) gets auto-converted
    # by FastAPI into a JSON response body — no manual serialization needed


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # UploadFile = File(...) tells FastAPI: expect a file upload in this request,
    # the "..." means it's REQUIRED (not optional)
    # async def lets FastAPI handle this request without blocking other requests
    # while waiting on I/O (like reading the uploaded file)

    image_bytes = await file.read()
    # .read() gets the raw bytes of the uploaded file
    # "await" is needed because file.read() is an async operation —
    # it pauses THIS request's execution (without blocking the whole server)
    # until the file data is fully available

    input_tensor = preprocess_image(image_bytes)

    with torch.no_grad():
        # inference doesn't need gradient tracking — saves memory/compute
        logits = model(input_tensor)
        # shape (1, 3) -> raw scores for [control, onchocerciasis, filariasis]

        probabilities = F.softmax(logits, dim=1)
        # NOW we apply softmax manually (training didn't need it, but for
        # human-readable output we want real percentages that sum to 1)
        # dim=1 applies softmax across the class dimension, not the batch dimension

        confidence, predicted_idx = torch.max(probabilities, dim=1)
        # confidence = highest probability value
        # predicted_idx = which class index that probability belongs to

    predicted_class = CLASS_NAMES[predicted_idx.item()]
    # .item() pulls the raw Python int out of the tensor so we can index a list with it

    return JSONResponse(content={
        "predicted_class": predicted_class,
        "confidence": round(confidence.item(), 4),
        "all_probabilities": {
            CLASS_NAMES[i]: round(probabilities[0][i].item(), 4)
            for i in range(len(CLASS_NAMES))
        }
    })
    # JSONResponse explicitly wraps our dict as an HTTP response with
    # Content-Type: application/json — this return statement is what actually
    # sends data back to whoever called the API (your future mobile app,
    # Postman, or curl). Once this line executes, the function ends and
    # the client receives this exact JSON body.
