from fastapi import APIRouter, Depends, FastAPI
from typing import List, AsyncGenerator
from app.schema.getSchema import Bike
from app.crud.getCrud import load_data_from_file
from contextlib import asynccontextmanager

router = APIRouter(prefix="/bikes",
    tags=["Bikes"])

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    Handles startup (data loading) and shutdown events.
    Yielding separates the startup logic from the shutdown logic.
    """
    global _bikes_data
    
    # --- Startup Logic (Runs before the app starts accepting requests) ---
    try:
        print("Starting up: Loading bike data asynchronously...")
        # Await the async data loading function
        _bikes_data = await load_data_from_file()
        print(f" Successfully loaded {len(_bikes_data)} bikes.")
    except Exception as e:
        print(f"Critical Error during startup: {e}")
        # Setting to empty list allows the app to run, but endpoints will 404/return empty
        _bikes_data = [] 

    # The 'yield' pauses the execution and the app starts serving requests
    yield
    
    # --- Shutdown Logic (Runs when the app shuts down) ---
    print("Shutting down: Cleanup complete.")

def get_local_data() -> List[Bike]:
    """Dependency that returns the globally loaded data."""
    return _bikes_data

@router.get("/", response_model=List[Bike])
async def get_all_bikes(bikes: List[Bike] = Depends(get_local_data)):
    """Retrieve all bikes."""
    return bikes