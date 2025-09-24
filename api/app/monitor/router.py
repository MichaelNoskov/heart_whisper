from fastapi import APIRouter
    
from app import utils
from app.pydantic_models.heart_info import HRData, RRData

router = APIRouter()


@router.post("/hr/")
def hr_log(data: HRData):
    utils.save_hr(data.value, data.time)
    return {"status": "hr saved", "value": data.value, "time": data.time}

@router.post("/rr/")
def rr_log(data: RRData):
    utils.save_rr(data.value, data.time)
    return {"status": "rr saved", "value": data.value, "time": data.time}
