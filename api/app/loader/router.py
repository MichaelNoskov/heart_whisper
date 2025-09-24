from fastapi import APIRouter, Query, HTTPException
from datetime import datetime
from typing import Optional
import app.utils as utils

router = APIRouter()

@router.get("/hr/")
def hr(
    start: Optional[datetime] = Query(None, description="Start datetime filter"),
    end: Optional[datetime] = Query(None, description="End datetime filter"),
    stats: bool = Query(False, description="Return statistics instead of raw data")
):
    try:
        if stats:
            result = utils.get_hr_stats(start, end)
            return {
                "type": "statistics",
                "data": result,
                "time_range": {
                    "start": start.isoformat() if start else None,
                    "end": end.isoformat() if end else None
                }
            }
        else:
            result = utils.get_hr_data(start, end)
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
def rr(
    start: Optional[datetime] = Query(None, description="Start datetime filter"),
    end: Optional[datetime] = Query(None, description="End datetime filter"),
    stats: bool = Query(False, description="Return statistics instead of raw data")
):
    try:
        if stats:
            result = utils.get_rr_stats(start, end)
            return {
                "type": "statistics",
                "data": result,
                "time_range": {
                    "start": start.isoformat() if start else None,
                    "end": end.isoformat() if end else None
                }
            }
        else:
            result = utils.get_rr_data(start, end)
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
def get_latest_hr(count: int = Query(10, ge=1, le=1000, description="Number of latest records")):
    try:
        query = "SELECT event_time, value FROM hr ORDER BY event_time DESC LIMIT %(limit)s"
        result = utils.client.execute(query, {'limit': count})
        
        data = [
            {
                "timestamp": row[0].isoformat(),
                "value": row[1]
            }
            for row in reversed(result)
        ]
        
        return {
            "count": len(data),
            "data": data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving latest HR data: {str(e)}")

@router.get("/rr/latest")
def get_latest_rr(count: int = Query(10, ge=1, le=1000, description="Number of latest records")):
    try:
        query = "SELECT event_time, value FROM rr ORDER BY event_time DESC LIMIT %(limit)s"
        result = utils.client.execute(query, {'limit': count})
        
        data = [
            {
                "timestamp": row[0].isoformat(),
                "value": float(row[1])
            }
            for row in reversed(result)
        ]
        
        return {
            "count": len(data),
            "data": data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving latest RR data: {str(e)}")
