src/file_explorer.py

from src.node import Node
from src.bst import BST
from src.btree import BTree
from src.graph import DirectedGraph
from src.hash_table import HashTable


class FileExplorer:
    def _init_(self, btree_order=3):
        self.next_id = 0
        self.hash_table = HashTable()
        self.btree = BTree(order=btree_order)
        self.graph = DirectedGraph()

        self.root = self._buat_node(nama="/", path_lengkap="/", tipe="FOLDER")
        self.root.isi_folder = BST()
        self.cwd = self.root
        self.hash_table.insert("/", self.root)
        self.graph.add_node(self.root)

    def _buat_node(self, nama, path_lengkap, tipe, ukuran=0, induk=None, tujuan_link=None):
        node = Node(
            id_node=self.next_id,
            nama=nama,
            path_lengkap=path_lengkap,
            tipe=tipe,
            ukuran=ukuran,
            induk=induk,
            tujuan_link=tujuan_link,
        )
        self.next_id += 1
        return node

    def _validasi_nama_baru(self, nama):
        if not nama or nama in (".", "..") or "/" in nama:
            raise ValueError(f"Nama tidak valid: '{nama}'")
        if self.cwd.isi_folder.search(nama) is not None:
            raise ValueError(f"'{nama}' sudah ada di {self.cwd.path_lengkap}")

    def _path_anak(self, nama):
        if self.cwd is self.root:
            return f"/{nama}"
        return f"{self.cwd.path_lengkap}/{nama}"

    def _normalisasi_path(self, path):
        if not path:
            return self.cwd.path_lengkap

        tumpukan = []
        if not path.startswith("/") and self.cwd is not self.root:
            for bagian in self.cwd.path_lengkap.split("/"):
                if bagian:
                    tumpukan.append(bagian)

        for bagian in path.split("/"):
            if not bagian or bagian == ".":
                continue
            if bagian == "..":
                if tumpukan:
                    tumpukan.pop()
            else:
                tumpukan.append(bagian)

        return "/" + "/".join(tumpukan)

    def _resolve_target_symlink(self, node):
        dikunjungi = []
        cur = node
        while cur is not None and cur.tipe == "SYMLINK":
            if cur.id_node in dikunjungi:
                raise ValueError(f"Siklus symlink terdeteksi pada '{cur.path_lengkap}'")
            dikunjungi.append(cur.id_node)
            tujuan = self.hash_table.lookup(cur.tujuan_link)
            if tujuan is None or tujuan.terhapus:
                raise ValueError(f"Symlink rusak: '{cur.path_lengkap}' -> '{cur.tujuan_link}'")
            cur = tujuan
        return cur

    def mkdir(self, nama):
        self._validasi_nama_baru(nama)
        path_baru = self._path_anak(nama)
        folder = self._buat_node(nama=nama, path_lengkap=path_baru, tipe="FOLDER", induk=self.cwd)
        folder.isi_folder = BST()

        self.cwd.isi_folder.insert(folder)
        self.hash_table.insert(path_baru, folder)
        self.graph.add_edge(self.cwd, folder, "CONTAINS")
        return folder

    def touch(self, nama, ukuran):
        if ukuran < 0:
            raise ValueError("Ukuran tidak boleh negatif")
        self._validasi_nama_baru(nama)
        path_baru = self._path_anak(nama)
        berkas = self._buat_node(nama=nama, path_lengkap=path_baru, tipe="FILE", ukuran=ukuran, induk=self.cwd)

        self.cwd.isi_folder.insert(berkas)
        self.hash_table.insert(path_baru, berkas)
        self.btree.insert_file(berkas)
        self.graph.add_edge(self.cwd, berkas, "CONTAINS")
        return berkas

    def cd(self, path):
        abs_path = self._normalisasi_path(path)
        target = self.hash_table.lookup(abs_path)
        if target is None or target.terhapus:
            raise ValueError(f"Folder tidak ditemukan: {path}")

        if target.tipe == "SYMLINK":
            target = self._resolve_target_symlink(target)

        if target.tipe != "FOLDER":
            raise ValueError(f"Bukan folder: {path}")

        self.cwd = target
        return self.cwd

    def ls(self):
        return self.cwd.isi_folder.inorder()

    def stat(self, path):
        abs_path = self._normalisasi_path(path)
        node = self.hash_table.lookup(abs_path)
        if node is None or node.terhapus:
            raise ValueError(f"Path tidak ditemukan: {path}")

        broken = False
        if node.tipe == "SYMLINK":
            tujuan = self.hash_table.lookup(node.tujuan_link)
            broken = tujuan is None or tujuan.terhapus
        return node, broken

    def ln(self, target_path, nama):
        self._validasi_nama_baru(nama)
        abs_target = self._normalisasi_path(target_path)
        target = self.hash_table.lookup(abs_target)
        if target is None or target.terhapus:
            raise ValueError(f"Target tidak ditemukan: {target_path}")

        path_link = self._path_anak(nama)
        link_node = self._buat_node(
            nama=nama,
            path_lengkap=path_link,
            tipe="SYMLINK",
            induk=self.cwd,
            tujuan_link=target.path_lengkap,
        )

        self.cwd.isi_folder.insert(link_node)
        self.hash_table.insert(path_link, link_node)
        self.graph.add_edge(self.cwd, link_node, "CONTAINS")
        self.graph.add_edge(link_node, target, "SYMLINK")
        return link_node

    def tree(self, follow_links=False):
        return self.graph.traverse_tree(self.cwd, follow_links=follow_links)

    def find(self, min_size, max_size):
        if min_size < 0 or max_size < 0:
            raise ValueError("Ukuran tidak boleh negatif")
        if min_size > max_size:
            raise ValueError("Batas minimum tidak boleh lebih besar dari maksimum")
        return self.btree.find_range(min_size, max_size)

    def rm(self, nama):
        if not nama or nama in ("/", ".", "..") or "/" in nama:
            raise ValueError(f"Nama tidak valid untuk dihapus: '{nama}'")

        target = self.cwd.isi_folder.search(nama)
        if target is None or target.terhapus:
            raise ValueError(f"Item tidak ditemukan di folder aktif: {nama}")

        self.cwd.isi_folder.delete(nama)
        self._hapus_rekursif(target)
        return target

    def _hapus_rekursif(self, node):
        if node.tipe == "FOLDER" and node.isi_folder is not None:
            for anak in node.isi_folder.inorder():
                self._hapus_rekursif(anak)

        node.terhapus = True
        self.hash_table.delete(node.path_lengkap)
        if node.tipe == "FILE":
            self.btree.lazy_delete(node)
        self.graph.remove_node_edges(node)