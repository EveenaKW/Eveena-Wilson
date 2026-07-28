from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

from camera import capture_image
from face_recognition import get_face_embedding
from qdrant_db import save_face, search_face

from database import (
    add_customer,
    get_customer,
    update_last_attempt,
    update_successful_trial
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Perfume AI Backend Running"
    }


@app.get("/embedding")
def embedding():

    # ---------------------------------
    # Capture Image
    # ---------------------------------
    frame = capture_image()

    if frame is None:
        return {
            "status": "error",
            "message": "Camera not detected"
        }

    # ---------------------------------
    # Generate Face Embedding
    # ---------------------------------
    embedding = get_face_embedding(frame)

    if embedding is None:
        return {
            "status": "error",
            "message": "No face detected"
        }

    # ---------------------------------
    # Search in Qdrant
    # ---------------------------------
    existing_user = search_face(embedding)

    # ==================================================
    # EXISTING CUSTOMER
    # ==================================================
    if existing_user:

        customer = get_customer(existing_user)

        if customer:

            current_time = datetime.now()

            next_allowed = datetime.fromisoformat(
                customer["next_allowed"]
            )

            # ---------------------------------
            # Customer comes before 24 hours
            # ---------------------------------
            if current_time < next_allowed:

                update_last_attempt(existing_user)

                remaining = next_allowed - current_time

                total_seconds = int(remaining.total_seconds())

                hours = total_seconds // 3600
                minutes = (total_seconds % 3600) // 60

                return {
                    "status": "denied",
                    "message": "Trial Denied",
                    "remaining_hours": hours,
                    "remaining_minutes": minutes
                }

            # ---------------------------------
            # Customer eligible again
            # ---------------------------------
            update_successful_trial(customer)

            return {
                "status": "success",
                "message": "Perfume Dispensed",
                "customer_id": existing_user,
                "trial_count": customer["trial_count"] + 1
            }

    # ==================================================
    # NEW CUSTOMER
    # ==================================================

    user_id = save_face(embedding)

    add_customer(user_id)

    return {
        "status": "success",
        "message": "Perfume Dispensed",
        "customer_id": user_id,
        "trial_count": 1
    }