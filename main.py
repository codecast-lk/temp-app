from fastapi import FastAPI

from typing import Optional

app = FastAPI()

@app.get("/")
async def root(name: Optional[str] = None):
    greeting = f"Hello {name}" if name else "Hello World"
    return {"message": greeting}
