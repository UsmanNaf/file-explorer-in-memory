from src.node import Node
from src.hash_table import HashTable
from src.bst import BST
from src.btree import BTree
from src.graph import DirectedGraph


def tes_node():
    folder = Node(0, "/", "/", "FOLDER")
    berkas = Node(1, "tugas.txt", "/tugas.txt", "FILE", ukuran=250, induk=folder)

    assert folder.id_node == 0
    assert folder.isi_folder is None
    assert folder.terhapus is False
    assert berkas.induk is folder
    assert berkas.ukuran == 250
    assert "tugas.txt" in berkas.info()


def tes_hash_table():
    ht = HashTable(kapasitas=4)
    ht.insert("/ab", "nilai_ab")
    ht.insert("/ba", "nilai_ba")
    ht.insert("/c", 3)


    ht.insert("/ab", "nilai_baru")
    assert ht.lookup("/ab") == "nilai_baru"
    assert ht.lookup("/ba") == "nilai_ba"
    assert ht.lookup("/tidak-ada") is None
    assert ht.jumlah == 3
    assert ht.kapasitas == 4

    for i in range(10):
        ht.insert(f"/file_{i}", i)

    assert ht.kapasitas >= 16
    assert ht.jumlah == 13
    assert ht.delete("/file_3") is True
    assert ht.lookup("/file_3") is None
    assert ht.delete("/tidak-ada") is False
    assert ht.jumlah == 12


def tes_bst():
    pohon = BST()
    nama_awal = ["delta", "beta", "zeta", "alpha", "gamma", "epsilon", "eta"]
    for idx, nama in enumerate(nama_awal):
        assert pohon.insert(Node(idx, nama, f"/{nama}", "FILE")) is True

    assert pohon.insert(Node(99, "beta", "/beta", "FILE")) is False
    assert [n.nama for n in pohon.inorder()] == sorted(nama_awal)
    assert pohon.search("gamma").nama == "gamma"
    assert pohon.search("omega") is None

    # Uji 3 kasus delete: daun (alpha), 1 anak (zeta setelah eta dihapus), 2 anak (delta)
    assert pohon.delete("alpha") is True
    assert pohon.delete("eta") is True
    assert pohon.delete("zeta") is True
    assert pohon.delete("delta") is True
    assert pohon.delete("tidak-ada") is False
    assert [n.nama for n in pohon.inorder()] == ["beta", "epsilon", "gamma"]


def tes_btree():
    try:
        BTree(order=2)
        assert False, "Order kurang dari 3 seharusnya ditolak"
    except ValueError:
        pass

    for order in (3, 16, 128):
        bt = BTree(order=order)
        daftar = [
            Node(i, f"f{i}.txt", f"/f{i}.txt", "FILE", ukuran=(i % 20) * 100)
            for i in range(1, 61)
        ]
        for berkas in daftar:
            bt.insert_file(berkas)

        hasil = bt.find_range(300, 600)
        expected_ids = sorted(n.id_node for n in daftar if 300 <= n.ukuran <= 600)
        assert sorted(n.id_node for n in hasil) == expected_ids

        target = hasil[0]
        assert bt.lazy_delete(target) is True
        hasil_setelah_hapus = bt.find_range(300, 600)
        assert target.id_node not in [n.id_node for n in hasil_setelah_hapus]


def tes_graph():
    g = DirectedGraph()
    root = Node(0, "/", "/", "FOLDER")
    sub = Node(1, "docs", "/docs", "FOLDER", induk=root)
    berkas = Node(2, "a.txt", "/docs/a.txt", "FILE", ukuran=100, induk=sub)
    link_loop = Node(3, "balik", "/docs/balik", "SYMLINK", induk=sub, tujuan_link="/")
    link_rusak = Node(4, "patah", "/docs/patah", "SYMLINK", induk=sub, tujuan_link="/docs/a.txt")

    g.add_edge(root, sub, "CONTAINS")
    g.add_edge(sub, berkas, "CONTAINS")
    g.add_edge(sub, link_loop, "CONTAINS")
    g.add_edge(sub, link_rusak, "CONTAINS")
    g.add_edge(link_loop, root, "SYMLINK")
    g.add_edge(link_rusak, berkas, "SYMLINK")

    tampilan_biasa = "\n".join(g.traverse_tree(root, follow_links=False))
    assert "[CYCLE DETECTED]" not in tampilan_biasa

    tampilan_follow = "\n".join(g.traverse_tree(root, follow_links=True))
    assert "[CYCLE DETECTED]" in tampilan_follow

    berkas.terhapus = True
    g.remove_node_edges(berkas)
    tampilan_broken = "\n".join(g.traverse_tree(root, follow_links=True))
    assert "[BROKEN LINK]" in tampilan_broken


if __name__ == "__main__":
    tes_node()
    tes_hash_table()
    tes_bst()
    tes_btree()
    tes_graph()
    print("Semua unit test struktur data lulus.")