from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from fastapi.responses import FileResponse
from .logic import vectorize_filelike

router = APIRouter()

@router.post('/vectorizar')
async def vectorizar(file: UploadFile = File(...)):
    contents = await file.read()
    out_path = 'tmp/output.svg'
    # In real code: check user credits, auth, etc.
    svg_path = vectorize_filelike(contents, save_path=out_path)
    return {'svg_url': '/download/output.svg'}

@router.get('/download/{name}')
async def download(name: str):
    return FileResponse(f'tmp/{name}', media_type='image/svg+xml')
