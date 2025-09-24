from fastapi import APIRouter

router = APIRouter()


@router.post("/hr/")
def hr_log(value: int):
    pass


@router.post("/rr/")
def rr_log(value: int):
    pass
