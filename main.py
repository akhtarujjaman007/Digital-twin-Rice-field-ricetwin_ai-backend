from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException,
)

from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from PIL import UnidentifiedImageError

from services.disease_predictor import (
    predict_disease,
    CLASS_NAMES,
)

from services.digital_twin_manager import (
    digital_twin_manager,
)
from services.actuator_manager import actuator_manager


# ============================================================
# PATH CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

CAPTURED_IMAGES_DIR = (
    BASE_DIR / "captured_images"
)

SIMULATION_IMAGES_DIR = (
    BASE_DIR / "simulation_images"
)

# Create folders automatically if missing
CAPTURED_IMAGES_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

SIMULATION_IMAGES_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


# ============================================================
# APPLICATION LIFESPAN
# ============================================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    print(
        "===================================="
    )

    print(
        "RiceTwin AI Backend Starting..."
    )

    print(
        "Available disease classes:"
    )

    for class_name in CLASS_NAMES:

        print(
            "-",
            class_name,
        )

    print(
        "===================================="
    )

    # Start Digital Twin simulator
    #
    # This will:
    # 1. Generate sensor data
    # 2. Start sensor simulation loop
    # 3. Select a rice image
    # 4. Run automatic disease prediction
    # 5. Repeat camera prediction every 2 hours

    await digital_twin_manager.start()

    print(
        "===================================="
    )

    print(
        "RiceTwin Digital Twin Started"
    )

    print(
        "Sensor simulation: ACTIVE"
    )

    print(
        "Automatic AI camera: ACTIVE"
    )

    print(
        "Camera interval: 2 hours"
    )

    print(
        "===================================="
    )

    yield

    # Stop background loops
    digital_twin_manager.stop()

    print(
        "===================================="
    )

    print(
        "RiceTwin AI Backend Stopped"
    )

    print(
        "===================================="
    )


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(

    title=
        "RiceTwin AI Backend",

    description=
        "AI-powered rice field Digital Twin "
        "with automatic disease prediction.",

    version=
        "2.0.0",

    lifespan=
        lifespan,

)


# ============================================================
# CORS
# ============================================================

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "*"
    ],

    allow_credentials=
        False,

    allow_methods=[
        "*"
    ],

    allow_headers=[
        "*"
    ],

)


# ============================================================
# SERVE CAPTURED IMAGES
# ============================================================

app.mount(

    "/captured-images",

    StaticFiles(
        directory=str(
            CAPTURED_IMAGES_DIR
        )
    ),

    name=
        "captured-images",

)


# ============================================================
# ROOT ENDPOINT
# ============================================================

@app.get("/")
def home():

    return {

        "system":
            "RiceTwin AI",

        "backend":
            "FastAPI",

        "status":
            "running",

        "model_loaded":
            True,

        "digital_twin":
            "running",

        "sensor_simulation":
            "active",

        "automatic_camera":
            "active",

        "camera_interval":
            "2 hours",

        "number_of_classes":
            len(
                CLASS_NAMES
            ),

        "classes":
            CLASS_NAMES,

    }


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
def health_check():

    return {

        "status":
            "healthy",

        "model":
            "loaded",

        "digital_twin":
            "running",

        "classes":
            len(
                CLASS_NAMES
            ),

    }


# ============================================================
# GET MODEL CLASSES
# ============================================================

@app.get("/classes")
def get_classes():

    return {

        "classes":
            CLASS_NAMES,

    }


# ============================================================
# MANUAL DISEASE PREDICTION
#
# Used by Flutter Disease AI screen.
# ============================================================

@app.post("/predict-disease")
async def predict_rice_disease(

    file: UploadFile = File(...),

):

    allowed_types = [

        "image/jpeg",

        "image/jpg",

        "image/png",

        "image/webp",

    ]

    if (
        file.content_type
        not in allowed_types
    ):

        raise HTTPException(

            status_code=400,

            detail=
                "Invalid file type. "
                "Please upload JPG, PNG, "
                "or WEBP image.",

        )

    try:

        # Read uploaded image

        image_bytes = (
            await file.read()
        )

        if len(image_bytes) == 0:

            raise HTTPException(

                status_code=400,

                detail=
                    "Uploaded image is empty.",

            )

        # AI prediction

        result = predict_disease(

            image_bytes

        )

        disease_name = (

            result[
                "disease"
            ]

        )

        is_healthy = (

            disease_name
            .lower()
            .strip()

            ==

            "healthy"

        )

        return {

            "success":
                True,

            "filename":
                file.filename,

            "disease":
                disease_name,

            "confidence":
                result[
                    "confidence"
                ],

            "confidence_percent":
                result[
                    "confidence_percent"
                ],

            "is_healthy":
                is_healthy,

            "top_predictions":
                result[
                    "top_predictions"
                ],

        }

    except UnidentifiedImageError:

        raise HTTPException(

            status_code=400,

            detail=
                "The uploaded file "
                "is not a valid image.",

        )

    except HTTPException:

        raise

    except Exception as error:

        print(

            "Prediction error:",

            error,

        )

        raise HTTPException(

            status_code=500,

            detail=
                "Disease prediction failed.",

        )


# ============================================================
# GET COMPLETE DIGITAL TWIN STATE
#
# Flutter will call this endpoint every few seconds.
# ============================================================

@app.get("/digital-twin")
async def get_digital_twin():

    return (

        digital_twin_manager
        .get_state()

    )


# ============================================================
# MANUAL SENSOR SIMULATION
#
# Useful for testing from Swagger.
# ============================================================

@app.post(
    "/simulate-sensor-update"
)
async def simulate_sensor_update():

    sensor_data = (

        digital_twin_manager
        .generate_sensor_data()

    )

    return {

        "success":
            True,

        "message":
            "New simulated sensor data generated.",

        "sensorData":
            sensor_data,

    }


# ============================================================
# MANUAL CAMERA CAPTURE
#
# Useful for testing without waiting 2 hours.
# ============================================================

@app.post(
    "/simulate-camera-capture"
)
async def simulate_camera_capture():

    try:

        result = await (

            digital_twin_manager
            .capture_and_predict()

        )

        if result is None:

            raise HTTPException(

                status_code=404,

                detail=
                    "No images found inside "
                    "simulation_images folder.",

            )

        return {

            "success":
                True,

            "message":
                "Simulated ESP32-CAM capture "
                "and AI prediction completed.",

            "diagnosis":
                result,

        }

    except HTTPException:

        raise

    except Exception as error:

        print(

            "Automatic camera error:",

            error,

        )

        raise HTTPException(

            status_code=500,

            detail=
                f"Camera simulation failed: "
                f"{str(error)}",

        )


# ============================================================
# GET CURRENT SENSOR DATA
# ============================================================

@app.get("/sensor-data")
async def get_sensor_data():

    state = (

        digital_twin_manager
        .get_state()

    )

    return {

        "success":
            True,

        "sensorData":
            state[
                "sensorData"
            ],

    }


# ============================================================
# GET LATEST AI DIAGNOSIS
# ============================================================

@app.get("/latest-diagnosis")
async def get_latest_diagnosis():

    state = (

        digital_twin_manager
        .get_state()

    )

    return {

        "success":
            True,

        "diagnosis":
            state[
                "latestDiagnosis"
            ],

        "latestImage":
            state[
                "latestImage"
            ],

        "lastCameraCapture":
            state[
                "lastCameraCapture"
            ],

    }

@app.get("/history")
def get_history(limit: int = 100):
    return digital_twin_manager.history(max(1, min(limit, 1000)))

@app.post("/actuator/pump/{state}")
def set_pump(state: str):
    try:
        actuator = actuator_manager.set_pump(state, "Flutter/manual Digital Twin command")
        digital_twin_manager.generate_sensor_data()
        return {"success": True, "actuatorState": actuator, "digitalTwin": digital_twin_manager.get_state()}
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
