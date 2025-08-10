from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers.pdf_controller import router as pdf_router
from app.database import engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="OCR System", description="FastAPI OCR System", version="1.0.0")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(pdf_router, tags=["PDF Operations"])

@app.get("/")
def read_root():
    return {"message": "OCR System API"}
