from abc import ABC, abstractmethod


class BaseWeatherService(ABC):

    @abstractmethod
    async def fetch(self, *args, **kwargs):
        """
        Fetch data from API.
        Child classes must implement this method.
        """
        pass