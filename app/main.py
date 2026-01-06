from app.router.getRouter import get_all_bikes
# from app.crud.getCrud import get_bike_data
from fastapi import FastAPI
from app.router import getRouter
from app.router.getRouter import lifespan

app = FastAPI(lifespan=lifespan)

app.include_router(getRouter.router)
