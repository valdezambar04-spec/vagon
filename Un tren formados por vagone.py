from typing import Generic, TypeVar
T= TypeVar ("T") 

class Vagon (Generic[T]):
    def __init__(self, numero:T)->None:
        self.numero:T = numero
        self.siguiente:Vagon[T] | None = None


vagon1 = Vagon(1)
vagon2 = Vagon(2)
vagon3 = Vagon(3)
vagon4 = Vagon(4)

vagon1.siguiente = vagon2
vagon2.siguiente = vagon3
vagon3.siguiente = vagon4


actual = vagon1
while actual is not None:
    print(actual.numero, end="->")
    actual = actual.siguiente
print("None")
