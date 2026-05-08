from fastapi import FastAPI, Body
from finished_model import Predictor, show_similar
from fastapi.middleware.cors import CORSMiddleware

import joblib


model = joblib.load('model.pkl')
model = Predictor(model)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ['*'],
    allow_methods = ['*'],
    allow_headers = ['*']
)

@app.get('/')
def load_app():
    return 'hi'

@app.post('/io')
def run_func(input_str: str = Body()):
    result = model.test_model(input_str)
    return {0: result[0]}

@app.post('/autocorrect')
def run_func(input_str: str = Body()):
    result = show_similar(input_str)
    return result
