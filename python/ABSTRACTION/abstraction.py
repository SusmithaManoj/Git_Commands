from abc import ABC,abstractmethod
from math import square

from abstraction import B
class Bank(ABC):
    @abstractmethod
    def interest(self):
        print("Security")
        pass
class SBI(Bank):
    def interest(self):
        print("SBI interest increases 7%")
class HDFC(Bank):
    def interest(self):
        print("HDFC interest increases 8%")
s=SBI()
h=HDFC()
s.interest()
h.interest()