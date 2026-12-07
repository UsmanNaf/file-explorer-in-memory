class Node:
    def __init__(self, id_node, nama, path_lengkap, tipe, ukuran=0, induk=None, tujuan_link=None):
        self.id_node = id_node
        self.nama = nama
        self.path_lengkap = path_lengkap
        self.tipe = tipe
        self.ukuran = ukuran
        self.induk = induk
        self.tujuan_link = tujuan_link
        self.isi_folder = None
        self.terhapus = False

    def info(self):
        return f"[{self.tipe}] {self.path_lengkap} (id={self.id_node}, ukuran={self.ukuran})"