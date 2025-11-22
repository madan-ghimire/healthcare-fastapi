from fastapi import FastAPI
from app import models, database
from app.routes import auth_routes, patient_routes


models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Healthcare API")

# Routes
app.include_router(auth_routes.router)
app.include_router(patient_routes.router)
