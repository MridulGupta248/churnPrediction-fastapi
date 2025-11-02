from fastapi import FastAPI
from fastapi.responses import JSONResponse,FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from schema.user_input import customer
from predict import get_prediction,model_version

import numpy as np
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_methods = ["*"],
    allow_headers = ["*"],
)

app.mount("/frontend", StaticFiles(directory="./frontend"), name="frontend")

@app.get("/")
async def read_index():
     return FileResponse("./frontend/index.html")

@app.get("/health")
def health_check():
     return{
          'Status': 'Ok',
          'Version':model_version
     }

@app.post("/predict")
def predict_churn(cust : customer):
     
     try:
          result = get_prediction(cust)
          return JSONResponse(status_code = 200,content = result)
     except Exception as e:
          return JSONResponse(status_code = 500,Content = str(e))

