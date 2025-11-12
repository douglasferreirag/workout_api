from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from workout_api.routers import api_router

app = FastAPI(title = 'WorkoutApi')
app.include_router(api_router)



"""  
if __name__ == "main":
    import uvicorn
    uvicorn.run('main:app',host = '0.0.0.0', log_level='info', reload = True)



if __name__ == "main":
    import uvicorn
    uvicorn.run('main:app',host = '0.0.0.0', log_level='info', reload = True)
"""  