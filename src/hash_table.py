class HashTable:
    def __init__(self, kapasitas=16):
        if kapasitas < 1:
            raise ValueError("Kapasitas minimal 1")
        self.kapasitas = kapasitas
        self.jumlah = 0
        self.bucket = [[] for _ in range(kapasitas)]

    def _hash(self, kunci):
        h = 0
        for ch in kunci:
            h = (h * 31 + ord(ch)) % self.kapasitas
        return h

    def _resize(self):
        lama = self.bucket
        self.kapasitas *= 2
        self.bucket = [[] for _ in range(self.kapasitas)]
        self.jumlah = 0
        for isi in lama:
            for kunci, nilai in isi:
                self.insert(kunci, nilai)

    def insert(self, kunci, nilai):
        idx = self._hash(kunci)
        for pasangan in self.bucket[idx]:
            if pasangan[0] == kunci:
                pasangan[1] = nilai
                return
        if (self.jumlah + 1) / self.kapasitas > 0.75:
            self._resize()
            idx = self._hash(kunci)
        self.bucket[idx].append([kunci, nilai])
        self.jumlah += 1

    def lookup(self, kunci):
        idx = self._hash(kunci)
        for k, v in self.bucket[idx]:
            if k == kunci:
                return v
        return None

    def delete(self, kunci):
        idx = self._hash(kunci)
        daftar = self.bucket[idx]
        for i in range(len(daftar)):
            if daftar[i][0] == kunci:
                daftar.pop(i)
                self.jumlah -= 1
                return True
        return False