class CountSquares:

    def __init__(self):
        self.myMap = {}
        
    def add(self, point: List[int]) -> None:
        idx = tuple(point)
        self.myMap[idx] = self.myMap.get(idx, 0) + 1 
        
    def count(self, point: List[int]) -> int:
        res = 0
        qX, qY = point[0], point[1]
        for x, y in self.myMap.keys():
            diffX = abs(x - qX)
            diffY = abs(y - qY)
            # Flat lines are not squared
            if diffX == 0 or diffY == 0 or diffX != diffY:
                continue
            if ((qX, y) in self.myMap and (x, qY) in self.myMap):
                res += 1 * self.myMap[(qX, y)] * self.myMap[(x, qY)] * self.myMap[(x, y)]
                print(res, 'ya', self.myMap)

        return res

