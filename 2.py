class HashTable:
    def __init__(self,capacity = 5):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[]for _ in range(capacity)]

    def _hash(self, key):
        if isinstance(key, str):
            return sum(ord(char) for char in key) % self.capacity
        elif isinstance(key,(int, float)):
            return hash(key) % self.capacity
        else:
            return hash(key) % self.capacity

    def put(self,key, value):
        index = self._hash(key)
        bucket = self.buckets[index]
        for i,(k,v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key,value)
                return
        bucket.append((key,value))
        self.size +=1

    def get(self,key):
        index = self._hash(key)
        bucket = self.buckets[index]
        for k,v in enumerate(bucket):
            return v

        return None

    def remove(self,key):
        index = self._hash(key)
        bucket = self.buckets[index]
        for i, (k,v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                return
        raise KeyError("Такого ключа нету")

    def __setitem__(self, key, value):
        self.put(key,value)

    def __getitem__(self, key):
        value = self.get(key)
        if value is None:
            raise KeyError ("такого ключа нету")
        return value

    def __delitem__(self, key):
        self.remove(key)

    def __str__(self):
        result = []
        for i, bucket in enumerate(self.buckets):
            if bucket:
                items = [f"'{k}': {v}" for k, v in bucket]
                result.append(f"Корзина {i}: [{', '.join(items)}]")
        return "\n".join(result) if result else "Таблица пуста"

if __name__ == "__main__":
    table = HashTable(capacity=5)
    table.put("apple", 10)
    table.put("banana", 20)
    table.put("orange", 30)
    table["grape"] = 40  # Используем __setitem__
    print(table)