from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn

from src.router import wolt_router
from src.exceptions import (WoltAPINotAvailableException, WoltBaseException, WoltWrongSlugException,
                        WoltDistanceTooFarException, WoltNotValidParamsException)


app = FastAPI()

def error_json(status_code: int, message: str):
    return JSONResponse(status_code=status_code, content={"status_code": status_code, "message": message})

@app.exception_handler(WoltBaseException)
async def wolt_api_not_available_exception_handler(req: Request, exc: WoltBaseException):
    if type(exc) is WoltAPINotAvailableException:
        return error_json(400, f"Wolt API is not available")

    if type(exc) is WoltWrongSlugException:
        return error_json(400, exc.message)

    if type(exc) is WoltDistanceTooFarException:
        message = (f"The delivery is not available for delivery distance - {round(exc.distance/1000, 2)} km - "
                   f"longer than {exc.max_delivery_distance/1000} km")
        return error_json(400, message)

    if type(exc) is WoltNotValidParamsException:
        return error_json(400, exc.message)


app.include_router(wolt_router)

if __name__ == '__main__':
    uvicorn.run(
        app='src.main:app',
    )