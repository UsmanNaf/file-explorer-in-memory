import random
import sys
import time

from src.node import Node
from src.bst import BST
from src.btree import BTree

sys.setrecursionlimit(3000)


def eksperimen_bst(jumlah_file=1000, jumlah_cari=200):
    daftar_urut = [f"file_{i:04d}.txt" for i in range(jumlah_file)]
    daftar_acak = daftar_urut[:]
    rng = random.Random(42)
    rng.shuffle(daftar_acak)
    sampel_cari = rng.sample(daftar_urut, jumlah_cari)

    print("Eksperimen 1: BST (1.000 file terurut vs acak)")
    print(f"{'Skenario':<18} | {'Tinggi':>6} | {'Insert (ms)':>11} | {'Cari 200x (ms)':>14} | {'Rata Kunjungan':>14}")

    for label, daftar in [("Terurut (Sorted)", daftar_urut), ("Acak (Random)", daftar_acak)]:
        pohon = BST()
        mulai = time.perf_counter()
        for i, nama in enumerate(daftar):
            pohon.insert(Node(i, nama, f"/{nama}", "FILE"))
        waktu_insert = (time.perf_counter() - mulai) * 1000

        pohon.reset_visited_count()
        mulai = time.perf_counter()
        for nama in sampel_cari:
            assert pohon.search(nama) is not None
        waktu_cari = (time.perf_counter() - mulai) * 1000

        rata_kunjungan = pohon.visited_count / len(sampel_cari)
        print(
            f"{label:<18} | {pohon.get_height():>6} | {waktu_insert:>11.2f} | "
            f"{waktu_cari:>14.2f} | {rata_kunjungan:>14.1f}"
        )


def eksperimen_btree(jumlah_file=1000, min_ukuran=20000, max_ukuran=40000):
    rng = random.Random(42)
    daftar_file = [
        Node(i, f"data_{i}.bin", f"/data_{i}.bin", "FILE", ukuran=rng.randint(1, 100000))
        for i in range(jumlah_file)
    ]

    print()
    print(f"Eksperimen 2: B-Tree ({jumlah_file} file, range {min_ukuran}..{max_ukuran})")
    print(f"{'Order':>6} | {'Tinggi':>6} | {'Insert (ms)':>11} | {'Range (ms)':>10} | {'Node Dikunjungi':>15} | {'Ketemu':>6}")

    for order in (3, 16, 128):
        bt = BTree(order=order)
        mulai = time.perf_counter()
        for berkas in daftar_file:
            bt.insert_file(berkas)
        waktu_insert = (time.perf_counter() - mulai) * 1000

        bt.reset_visited_count()
        mulai = time.perf_counter()
        hasil = bt.find_range(min_ukuran, max_ukuran)
        waktu_range = (time.perf_counter() - mulai) * 1000

        print(
            f"{order:>6} | {bt.height:>6} | {waktu_insert:>11.2f} | "
            f"{waktu_range:>10.2f} | {bt.visited_count:>15} | {len(hasil):>6}"
        )


if __name__ == "__main__":
    eksperimen_bst()
    eksperimen_btree()