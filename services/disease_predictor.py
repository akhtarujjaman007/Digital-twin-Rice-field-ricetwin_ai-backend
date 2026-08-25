import io
import json
import os

import numpy as np
import tensorflow as tf

from PIL import Image


# ============================================================
# PATH CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "rice_disease_model.keras",
)

CLASS_NAMES_PATH = os.path.join(
    BASE_DIR,
    "models",
    "class_names.json",
)


# ============================================================
# MODEL CONFIGURATION
# ============================================================

IMAGE_WIDTH = 224
IMAGE_HEIGHT = 224


# ============================================================
# LOAD CLASS NAMES
# ============================================================

if not os.path.exists(CLASS_NAMES_PATH):

    raise FileNotFoundError(
        f"Class names file not found: "
        f"{CLASS_NAMES_PATH}"
    )


with open(
    CLASS_NAMES_PATH,
    "r",
    encoding="utf-8",
) as file:

    CLASS_NAMES = json.load(file)


print(
    "Loaded classes:",
    CLASS_NAMES,
)


# ============================================================
# LOAD MODEL
# ============================================================

if not os.path.exists(MODEL_PATH):

    raise FileNotFoundError(
        f"Model file not found: "
        f"{MODEL_PATH}"
    )


print(
    "Loading RiceTwin AI model..."
)


model = tf.keras.models.load_model(
    MODEL_PATH
)


print(
    "RiceTwin AI model loaded successfully."
)


# ============================================================
# VALIDATE MODEL OUTPUT
# ============================================================

output_classes = model.output_shape[-1]


if output_classes != len(CLASS_NAMES):

    raise ValueError(

        "Model output count does not match "
        "class_names.json.\n"

        f"Model outputs: {output_classes}\n"

        f"Class names: {len(CLASS_NAMES)}"

    )


# ============================================================
# IMAGE PREPROCESSING
# ============================================================

def prepare_image(
    image_bytes: bytes,
):

    image = Image.open(
        io.BytesIO(
            image_bytes
        )
    )


    image = image.convert(
        "RGB"
    )


    image = image.resize(
        (
            IMAGE_WIDTH,
            IMAGE_HEIGHT,
        )
    )


    image_array = np.array(
        image,
        dtype=np.float32,
    )


    # IMPORTANT:
    #
    # Do not divide by 255 here for the
    # EfficientNetB0 model created in our
    # training notebook.
    #
    # The saved EfficientNet architecture
    # handles its expected input scaling.


    image_array = np.expand_dims(
        image_array,
        axis=0,
    )


    return image_array


# ============================================================
# PREDICTION
# ============================================================

def predict_disease(
    image_bytes: bytes,
):

    image_array = prepare_image(
        image_bytes
    )


    predictions = model.predict(
        image_array,
        verbose=0,
    )[0]


    predicted_index = int(
        np.argmax(
            predictions
        )
    )


    predicted_class = (
        CLASS_NAMES[
            predicted_index
        ]
    )


    confidence = float(
        predictions[
            predicted_index
        ]
    )


    # ========================================================
    # GET TOP 3 PREDICTIONS
    # ========================================================

    top_indices = np.argsort(
        predictions
    )[::-1][:3]


    top_predictions = []


    for index in top_indices:

        top_predictions.append({

            "class":
                CLASS_NAMES[
                    int(index)
                ],

            "confidence":
                float(
                    predictions[
                        index
                    ]
                ),

            "confidence_percent":
                round(
                    float(
                        predictions[
                            index
                        ]
                    )
                    * 100,
                    2,
                ),

        })


    return {

        "disease":
            predicted_class,

        "confidence":
            confidence,

        "confidence_percent":
            round(
                confidence * 100,
                2,
            ),

        "top_predictions":
            top_predictions,

    }
# ============================================================
# PREDICTION FROM IMAGE FILE PATH
# ============================================================

def predict_disease_from_path(image_path):
    """
    Read an image from a file path and run the existing
    predict_disease() function using the image bytes.
    """

    with open(image_path, "rb") as image_file:
        image_bytes = image_file.read()

    return predict_disease(image_bytes)