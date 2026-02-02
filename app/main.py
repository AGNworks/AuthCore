"""
Main.
"""


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn


# List of allowed origins (replace with your frontend URL)
allowed_origins = []

# Create an instance of the FastAPI class
app = FastAPI(title='Auth')

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,  # List of allowed origins
    allow_credentials=True,         # Allow cookies
    allow_methods=["*"],            # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],            # Allow all headers
)

# Connect the routers
# app.include_router(base_router)


if __name__ == "__main__":
    uvicorn.run(
        app="app.main:app",
        reload=True,
    )
