# Virtual File Explorer (In-Memory CLI)

Proyek akhir mata kuliah Algoritma dan Struktur Data (Semester 3). Program ini adalah pengelola berkas virtual berbasis baris perintah (CLI) yang berjalan penuh di memori utama menggunakan Python 3 tanpa membaca atau mengubah disk asli.

Seluruh struktur data inti ditulis mandiri memakai `list`, tanpa `dict` maupun `set` bawaan Python.

## Anggota Kelompok

* Raynar Usman Annafis (1519625013)
* Ahmad Fahmi Fadillah (1519625001)

Video demo: https://youtu.be/fe1XljMvrQs

## Struktur Data Kustom

* `src/hash_table.py` (`HashTable`): memetakan jalur lengkap ke objek `Node` dengan *chaining* dan *resize* otomatis saat *load factor* melewati 0,75.
* `src/bst.py` (`BST`): satu pohon per folder untuk menyimpan dan mengurutkan isi direktori berdasarkan nama.
* `src/btree.py` (`BTree`): indeks global ukuran berkas dengan orde yang bisa diatur (minimal 3, bawaan 16) dan kunci `(ukuran, id_node)` untuk pencarian rentang.
* `src/graph.py` (`DirectedGraph`): memodelkan relasi isi folder (*containment*) dan *symlink*, termasuk deteksi siklus (`[CYCLE DETECTED]`) serta tautan rusak (`[BROKEN LINK]`).

## Struktur Direktori

```
.
├── main.py
├── src/
│   ├── __init__.py
│   ├── node.py
│   ├── hash_table.py
│   ├── bst.py
│   ├── btree.py
│   ├── graph.py
│   └── file_explorer.py
├── tests/
│   └── test_structures.py
├── experiments/
│   └── run_experiments.py
├── AI_DISCLOSURE.md
└── README.md
```

## Cara Menjalankan

Program hanya membutuhkan Python 3 tanpa library tambahan.

Menjalankan CLI (orde B-Tree bawaan 16):

```
python main.py
```

Menjalankan CLI dengan orde B-Tree tertentu (minimal 3):

```
python main.py --order 3
```

Menjalankan eksperimen BST dan B-Tree:

```
python -m experiments.run_experiments
```

Menjalankan unit test:

```
python -m tests.test_structures
```

## Perintah CLI

| Perintah | Fungsi |
| ----- | ----- |
| `mkdir <nama>` | Membuat folder baru di direktori aktif (duplikat ditolak) |
| `touch <nama> --size <n>` | Membuat berkas baru dengan ukuran `n` byte (duplikat ditolak) |
| `cd <path>` | Berpindah direktori |
| `ls` | Menampilkan isi direktori aktif terurut berdasarkan nama |
| `stat <path>` | Melihat detail node melalui `HashTable` |
| `ln <target> <nama>` | Membuat tautan simbolik (*symlink*) |
| `tree [--follow-links]` | Menampilkan pohon direktori dan mengikuti *symlink* tanpa *infinite loop* |
| `find --size <min>..<max>` | Pencarian rentang ukuran inklusif pada `BTree` |
| `rm <nama>` | Menghapus berkas atau *symlink* lalu memperbarui indeks (*lazy delete* di B-Tree) |
| `pwd`, `history`, `help`, `exit` | Menampilkan folder aktif, riwayat perintah, bantuan, atau keluar |

## Catatan Penggunaan AI

Seluruh catatan penggunaan alat bantu AI beserta tautan sesi percakapan didokumentasikan secara terpisah pada berkas `AI_DISCLOSURE.md`.
