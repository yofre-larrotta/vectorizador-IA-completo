# main.py - FastAPI app with auth + vectorize endpoint (skeleton)
from fastapi import FastAPI
from auth.router import router as auth_router
from vector.router import router as vector_router

app = FastAPI(title='Vectorizer API with Auth')

app.include_router(auth_router, prefix='/auth', tags=['auth'])
app.include_router(vector_router, prefix='', tags=['vector'])

@app.get('/')
async def root():
    return {'status':'ok', 'message':'Vectorizer API with Auth'}
