from clickhouse_driver import Client
from config.settings import settings
from datetime import datetime
from typing import List, Dict, Any

client = Client(
    host=settings.CLICKHOUSE_HOST,
    port=settings.CLICKHOUSE_NATIVE_PORT,
    user=settings.CLICKHOUSE_USER,
    password=settings.CLICKHOUSE_PASSWORD,
    database="default"
)


def save_hr(value: int, time: datetime):
    query = "INSERT INTO hr (event_time, value) VALUES"
    client.execute(query, [(time, value)])

def save_rr(value: float, time: datetime):
    query = "INSERT INTO rr (event_time, value) VALUES"
    client.execute(query, [(time, value)])

def get_hr_data(start: datetime = None, end: datetime = None) -> List[Dict[str, Any]]:
    """Get HR data with optional time range filtering"""
    query = "SELECT event_time, value FROM hr"
    params = []
    
    if start and end:
        query += " WHERE event_time BETWEEN %(start)s AND %(end)s"
        params = {'start': start, 'end': end}
    elif start:
        query += " WHERE event_time >= %(start)s"
        params = {'start': start}
    elif end:
        query += " WHERE event_time <= %(end)s"
        params = {'end': end}
    
    query += " ORDER BY event_time"
    
    result = client.execute(query, params)
    
    return [
        {
            "timestamp": row[0].isoformat() if hasattr(row[0], 'isoformat') else str(row[0]),
            "value": row[1]
        }
        for row in result
    ]

def get_hr_stats(start: datetime = None, end: datetime = None) -> Dict[str, Any]:
    """Get HR statistics (min, max, avg) for time range"""
    query = """
    SELECT 
        MIN(value) as min_hr,
        MAX(value) as max_hr,
        AVG(value) as avg_hr,
        COUNT(*) as count
    FROM hr
    """
    params = {}
    
    if start and end:
        query += " WHERE event_time BETWEEN %(start)s AND %(end)s"
        params = {'start': start, 'end': end}
    elif start:
        query += " WHERE event_time >= %(start)s"
        params = {'start': start}
    elif end:
        query += " WHERE event_time <= %(end)s"
        params = {'end': end}
    
    result = client.execute(query, params)
    
    if result and result[0]:
        return {
            "min": float(result[0][0]) if result[0][0] is not None else 0,
            "max": float(result[0][1]) if result[0][1] is not None else 0,
            "average": float(result[0][2]) if result[0][2] is not None else 0,
            "count": result[0][3]
        }
    return {"min": 0, "max": 0, "average": 0, "count": 0}

def get_rr_data(start: datetime = None, end: datetime = None) -> List[Dict[str, Any]]:
    """Get RR data with optional time range filtering"""
    query = "SELECT event_time, value FROM rr"
    params = []
    
    if start and end:
        query += " WHERE event_time BETWEEN %(start)s AND %(end)s"
        params = {'start': start, 'end': end}
    elif start:
        query += " WHERE event_time >= %(start)s"
        params = {'start': start}
    elif end:
        query += " WHERE event_time <= %(end)s"
        params = {'end': end}
    
    query += " ORDER BY event_time"
    
    result = client.execute(query, params)
    
    return [
        {
            "timestamp": row[0].isoformat() if hasattr(row[0], 'isoformat') else str(row[0]),
            "value": float(row[1])
        }
        for row in result
    ]

def get_rr_stats(start: datetime = None, end: datetime = None) -> Dict[str, Any]:
    """Get RR statistics (min, max, avg) for time range"""
    query = """
    SELECT 
        MIN(value) as min_rr,
        MAX(value) as max_rr,
        AVG(value) as avg_rr,
        COUNT(*) as count
    FROM rr
    """
    params = {}
    
    if start and end:
        query += " WHERE event_time BETWEEN %(start)s AND %(end)s"
        params = {'start': start, 'end': end}
    elif start:
        query += " WHERE event_time >= %(start)s"
        params = {'start': start}
    elif end:
        query += " WHERE event_time <= %(end)s"
        params = {'end': end}
    
    result = client.execute(query, params)
    
    if result and result[0]:
        return {
            "min": float(result[0][0]) if result[0][0] is not None else 0,
            "max": float(result[0][1]) if result[0][1] is not None else 0,
            "average": float(result[0][2]) if result[0][2] is not None else 0,
            "count": result[0][3]
        }
    return {"min": 0, "max": 0, "average": 0, "count": 0}
