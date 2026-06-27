from abc import ABC
from abc import abstractmethod


class BaseCheck(ABC):

    @abstractmethod
    def run(self, context):
        pass