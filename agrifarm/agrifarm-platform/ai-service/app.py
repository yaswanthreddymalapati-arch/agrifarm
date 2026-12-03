from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException
)

from fastapi.middleware.cors import (
    CORSMiddleware
)

import os
import uuid

from utils.predictor import (
    predict_disease
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ALLOWED_TYPES = [
    "image/jpeg",
    "image/jpg",
    "image/png",
    "image/webp",
]

MAX_SIZE = 5 * 1024 * 1024


DISEASE_DATABASE = {

    "Leaf_Blast": {

        "pesticides": [
            "Tricyclazole",
            "Isoprothiolane"
        ],

        "fertilizers": [
            "NPK 20:20:20"
        ],

        "recommendation":
        "Reduce excess nitrogen and improve drainage."

    },

    "Brown_Spot": {

        "pesticides": [
            "Propiconazole",
            "Mancozeb"
        ],

        "fertilizers": [
            "Potassium Sulphate"
        ],

        "recommendation":
        "Improve soil fertility and moisture management."

    },

    "Early_Blight": {

        "pesticides": [
            "Mancozeb",
            "Chlorothalonil"
        ],

        "fertilizers": [
            "Calcium Nitrate"
        ],

        "recommendation":
        "Remove infected leaves and improve airflow."

    },

    "Late_Blight": {

        "pesticides": [
            "Metalaxyl",
            "Mancozeb"
        ],

        "fertilizers": [
            "NPK 19:19:19"
        ],

        "recommendation":
        "Avoid overhead irrigation and remove infected areas."

    }

}


@app.get("/")
def root():
    return {
        "status": "running"
    }


@app.post("/predict")
async def predict(
    file: UploadFile = File(...)
):

    if file.content_type not in ALLOWED_TYPES:

        raise HTTPException(
            status_code=400,
            detail="Only image files allowed"
        )

    contents = await file.read()

    if len(contents) > MAX_SIZE:

        raise HTTPException(
            status_code=400,
            detail="File size exceeds 5MB"
        )

    os.makedirs(
        "uploads",
        exist_ok=True
    )

    filename = (
        f"uploads/{uuid.uuid4()}.jpg"
    )

    with open(
        filename,
        "wb"
    ) as f:
        f.write(contents)

    prediction = predict_disease(
        filename
    )

    disease = prediction["disease"]

    info = DISEASE_DATABASE.get(
        disease,
        {
            "pesticides": [],
            "fertilizers": [],
            "recommendation":
            "Consult agricultural expert."
        }
    )

    return {
        **prediction,
        **info
    }