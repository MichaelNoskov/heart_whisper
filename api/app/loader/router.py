from fastapi import APIRouter, Query
from datetime import datetime
from typing import Optional

router = APIRouter()


@router.get("/hr/")
def hr(
    start: Optional[datetime] = Query(None),
    end: Optional[datetime] = Query(None)
):
    pass


@router.get("/rr/")
def rr(
    start: Optional[datetime] = Query(None),
    end: Optional[datetime] = Query(None)
):
    pass
