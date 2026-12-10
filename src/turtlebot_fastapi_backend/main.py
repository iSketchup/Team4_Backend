from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette import status

from database import engine
import models
from routes import maps, health

# Erstellt alle Tabellen im Datenbank Schema (falls noch nicht vorhanden)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Maps Backend", description="Turtlebot maps", version="1.0.0")

# Custom Validation Error Handler
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []
    for error in exc.errors():
        field = error.get("loc")[-1]
        message = error.get("msg")
        errors.append({"field": field, "message": message})
    return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={
        "status": "validation error",
        "errors": errors,
    })


# Router aus den Modulen einbinden
app.include_router(maps.router)
app.include_router(health.router)


@app.get("/")
def root():
    return {"Message": "Hello World\n Besuche /docs für die API"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)