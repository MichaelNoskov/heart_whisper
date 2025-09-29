from fastapi import APIRouter, HTTPException
    
from app import utils as utils
from app.pydantic_models.heart_info import HRData, RRData

router = APIRouter()


@router.post("/hr/")
async def hr_log(data: HRData):
    try:
        await utils.save_hr(data.value, data.time)
        return {"status": "hr saved", "value": data.value, "time": data.time}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving HR data: {str(e)}")

@router.post("/rr/")
async def rr_log(data: RRData):
    try:
        await utils.save_rr(data.value, data.time)
        return {"status": "rr saved", "value": data.value, "time": data.time}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving RR data: {str(e)}")
