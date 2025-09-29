from fastapi import APIRouter, Query, HTTPException
from datetime import datetime
from typing import Optional
import app.utils as utils

router = APIRouter()

@router.get("/hr/")
async def hr(
    start: Optional[datetime] = Query(None, description="Start datetime filter"),
    end: Optional[datetime] = Query(None, description="End datetime filter"),
    stats: bool = Query(False, description="Return statistics instead of raw data")
):
    try:
        if stats:
            result = await utils.get_hr_stats(start, end)
            return {
                "type": "statistics",
                "data": result,
                "time_range": {
                    "start": start.isoformat() if start else None,
                    "end": end.isoformat() if end else None
                }
            }
        else:
            result = await utils.get_hr_data(start, end)
            return {
                "type": "raw_data",
                "count": len(result),
                "data": result,
                "time_range": {
                    "start": start.isoformat() if start else None,
                    "end": end.isoformat() if end else None
                }
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving HR data: {str(e)}")

@router.get("/rr/")
async def rr(
    start: Optional[datetime] = Query(None, description="Start datetime filter"),
    end: Optional[datetime] = Query(None, description="End datetime filter"),
    stats: bool = Query(False, description="Return statistics instead of raw data")
):
    try:
        if stats:
            result = await utils.get_rr_stats(start, end)
            return {
                "type": "statistics",
                "data": result,
                "time_range": {
                    "start": start.isoformat() if start else None,
                    "end": end.isoformat() if end else None
                }
            }
        else:
            result = await utils.get_rr_data(start, end)
            return {
                "type": "raw_data",
                "count": len(result),
                "data": result,
                "time_range": {
                    "start": start.isoformat() if start else None,
                    "end": end.isoformat() if end else None
                }
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving RR data: {str(e)}")

@router.get("/hr/latest")
async def get_latest_hr(count: int = Query(10, ge=1, le=1000, description="Number of latest records")):
    try:
        result = await utils.get_latest_hr(count)
        
        return {
            "count": len(result),
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving latest HR data: {str(e)}")

@router.get("/rr/latest")
async def get_latest_rr(count: int = Query(10, ge=1, le=1000, description="Number of latest records")):
    try:
        result = await utils.get_latest_rr(count)
        
        return {
            "count": len(result),
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving latest RR data: {str(e)}")
