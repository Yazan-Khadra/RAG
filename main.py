# importing librares

# -fastAPI
from fastapi import FastAPI

# -load.env
from dotenv import load_dotenv

# -load the base file
from routes import base , data

# loading .env variables
load_dotenv(".env")

# declaring object from FastAPI
app = FastAPI()

# include the base router file
app.include_router(base.base_route, prefix="/api/v1", tags=["api_v1"])

# include data router
app.include_router(data.data_router)
