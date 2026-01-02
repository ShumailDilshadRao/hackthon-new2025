from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers using relative imports
from .api.v1 import chat, content, auth

app = FastAPI(title="Physical AI & Humanoid Robotics Course Platform API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])
app.include_router(content.router, prefix="/api/v1", tags=["content"])
app.include_router(auth.router, prefix="/api/v1", tags=["auth"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Physical AI & Humanoid Robotics Course Platform API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}