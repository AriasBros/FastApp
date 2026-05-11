from typing import Type

from fastframework.bootstrap import ServiceProvider
from fastframework.http.providers import (
    MiddlewaresServiceProvider,
    RoutersServiceProvider,
)

from app.providers.app import AppServiceProvider

providers: list[Type[ServiceProvider]] = [
    AppServiceProvider,
    RoutersServiceProvider,
    MiddlewaresServiceProvider,
]
