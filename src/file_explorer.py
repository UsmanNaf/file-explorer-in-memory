from src.node import Node
from src.bst import BST
from src.btree import BTree
from src.graph import DirectedGraph
from src.hash_table import HashTable


class FileExplorer:
    def __init__(self, btree_order=3):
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
