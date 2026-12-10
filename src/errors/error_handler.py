from fastapi import HTTPException

from src.errors.types.bad_request import HttpBadRequestError

def error_handler(exception: Exception):
    if isinstance(exception, HttpBadRequestError):
        raise HTTPException(
            status_code=exception.status_code, 
            detail=exception.message
        )
    raise HTTPException(
        status_code=500,
        detail="Erro inesperado ao processar!!"
    )