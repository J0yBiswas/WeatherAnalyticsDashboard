from typing import Protocol, Any


class WeatherServiceProtocol(Protocol):
    async def fetch(self, *args, **kwargs) -> Any:
        ...