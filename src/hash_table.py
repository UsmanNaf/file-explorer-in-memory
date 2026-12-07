class HashTable:
    def __init__(self, kapasitas=16):
        self.kapasitas = kapasitas
        self.jumlah = 0
        self.bucket = [[] for _ in range(kapasitas)]

    def _hash(self, kunci):
        h = 0
        for ch in kunci:
            h = (h * 31 + ord(ch)) % self.kapasitas
        return h

    def insert(self, kunci, nilai):
        idx = self._hash(kunci)
        for pasangan in self.bucket[idx]:
            if pasangan[0] == kunci:
                pasangan[1] = nilai
                return
        self.bucket[idx].append([kunci, nilai])
        self.jumlah += 1

    def lookup(self, kunci):
        idx = self._hash(kunci)
        for k, v in self.bucket[idx]:
            if k == kunci:
                return v
        return None