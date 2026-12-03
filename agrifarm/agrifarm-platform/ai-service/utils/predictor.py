import json
import numpy as np

from PIL import Image

from tensorflow.keras.models import load_model

model = load_model(
    "model/plant_disease_model.keras"
)

with open(
    "model/class_names.json",
    "r"
) as file:
    class_names = json.load(file)


def predict_disease(image_path):

    image = Image.open(image_path)

    image = image.resize((224, 224))

    image = np.array(image)

    image = image / 255.0

    image = np.expand_dims(
        image,
        axis=0
    )

    prediction = model.predict(image)

    index = np.argmax(prediction)

    confidence = float(
        prediction[0][index] * 100
    )

    class_name = class_names[index]

    crop, disease = class_name.split(
        "___"
    )

    return {
        "crop": crop,
        "disease": disease,
        "confidence": round(
            confidence,
            2
        ),
    }