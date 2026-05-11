import uvicorn
from fastframework.application import Application

from app import __version__

app = Application(version=__version__)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
