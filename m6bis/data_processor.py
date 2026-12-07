from abc import ABC

class DataProcessor(ABC):
    @abstractmethod
    def validate(self, data: Any) -> bool:

    @abstractmethod
    def ingest(self, data: Any) -> None:

    @abstractmethod
    def output(self) -> tuple[int, str]:

