from pathlib import Path
from fastapi import HTTPException
import json
from app.schema.getSchema import Bike
from typing import List
from starlette.concurrency import run_in_threadpool

DATA_FILE = Path ("app") / ("db") / "data.json"
_bikes_data = []

async def load_data_from_file() -> List[Bike]:
    """Loads bike data from the local JSON file safely using a thread pool."""
    
    # Use run_in_threadpool to execute the blocking file read/JSON load
    def blocking_load():
        with open(DATA_FILE, 'r') as f:
            raw_data = json.load(f)
            # Convert raw data into Pydantic models
            return [Bike(**item) for item in raw_data]

    # This line runs 'blocking_load' in a separate thread, keeping the main FastAPI
    # event loop non-blocking (async).
    return await run_in_threadpool(blocking_load)