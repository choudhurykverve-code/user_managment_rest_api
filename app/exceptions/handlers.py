from fastapi import HTTPException
from app.constants.messages import USER_NOT_FOUND, EMAIL_ALREADY_EXISTS

def raise_user_not_found():
    raise HTTPException(status_code=404, detail=USER_NOT_FOUND)

def raise_email_already_exists():
    raise HTTPException(status_code=400, detail=EMAIL_ALREADY_EXISTS)

