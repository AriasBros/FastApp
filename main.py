import logging

import uvicorn
from fastframework.application import Application

import __init__ as fastapp
from bootstrap.providers import providers

logger = logging.getLogger("FastApp")
logger.setLevel(logging.DEBUG)
logger.addHandler(logging.StreamHandler())

app = Application(logger, *providers, version=fastapp.__version__)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
