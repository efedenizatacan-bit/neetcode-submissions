class MyHashMap:

    def __init__(self):
        self.dicti = {}

    def put(self, key: int, value: int) -> None:
        self.dicti[key] = value
        
    def get(self, key: int) -> int:
        if key in self.dicti:
            return self.dicti.get(key)
        else:
            return -1

    def remove(self, key: int) -> None:
        if key in self.dicti:
            self.dicti.pop(key)
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)