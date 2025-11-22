from fastapi import APIRouter, Depends, HTTPException
router = APIRouter()

@router.post('/register')
async def register():
    return {'msg':'register endpoint (implement DB and password hashing)'}
