import sys
from difflib import get_close_matches
from src import FileExplorer

DAFTAR_PERINTAH = [
    "mkdir", "touch", "cd", "ls", "stat", "ln",
    "tree", "find", "rm", "pwd", "history", "help", "exit",
]


def baca_order(argv):
    if "--order" not in argv:
        return 16
    idx = argv.index("--order")
    if idx + 1 >= len(argv):
        print("Order tidak valid, memakai default 16")
        return 16
    try:
        nilai = int(argv[idx + 1])
    except ValueError:
        print("Order tidak valid, memakai default 16")
        return 16
    if nilai < 3:
        print("Order minimal 3, memakai default 16")
        return 16
    return nilai


def pecah_rentang(teks):
    if ".." not in teks:
        return None
    bagian = teks.split("..")
    if len(bagian) != 2:
        return None
    try:
        return int(bagian[0]), int(bagian[1])
    except ValueError:
        return None


def tampilkan_bantuan():
    daftar = [
        "mkdir <nama>             Buat folder",
        "touch <nama> --size <n>  Buat file dengan ukuran n",
        "cd <path>                Pindah folder",
        "ls                       Tampilkan isi folder urut nama",
        "stat <path>              Cek detail node lewat HashTable",
        "ln <target> <nama>       Buat symlink",
        "tree [--follow-links]    Tampilkan pohon folder",
        "find --size <min>..<max> Cari file berdasarkan rentang ukuran",
        "rm <nama>                Hapus file, symlink, atau folder",
        "pwd / history / help     Folder aktif, riwayat perintah, bantuan",
        "exit                     Keluar",
    ]
    print("\n".join(daftar))


def main():
    order = baca_order(sys.argv)
    explorer = FileExplorer(btree_order=order)
    riwayat = []
    print(f"Virtual File Explorer siap (order={order}). Ketik 'help' untuk bantuan.")

    while True:
        try:
            baris = input(f"{explorer.cwd.path_lengkap}> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not baris:
            continue

        riwayat.append(baris)
        kata = baris.split()
        cmd = kata[0]

        try:
            if cmd == "exit":
                break
            elif cmd == "help":
                tampilkan_bantuan()
            elif cmd == "pwd":
                print(explorer.cwd.path_lengkap)
            elif cmd == "history":
                for i, item in enumerate(riwayat, start=1):
                    print(f"{i}. {item}")
            elif cmd == "mkdir":
                if len(kata) != 2:
                    print("Format: mkdir <nama>")
                else:
                    node = explorer.mkdir(kata[1])
                    print(f"Folder dibuat: {node.path_lengkap}")
            elif cmd == "cd":
                if len(kata) != 2:
                    print("Format: cd <path>")
                else:
                    explorer.cd(kata[1])
            elif cmd == "ls":
                if len(kata) != 1:
                    print("Format: ls")
                else:
                    isi = explorer.ls()
                    if not isi:
                        print("(kosong)")
                    else:
                        for item in isi:
                            if item.tipe == "FOLDER":
                                print(f"{item.nama}/")
                            elif item.tipe == "FILE":
                                print(f"{item.nama} ({item.ukuran} B)")
                            else:
                                print(f"{item.nama} -> {item.tujuan_link}")
            elif cmd == "stat":
                if len(kata) != 2:
                    print("Format: stat <path>")
                else:
                    node, broken = explorer.stat(kata[1])
                    print(node.info())
                    if node.induk is not None:
                        print(f"  induk : {node.induk.path_lengkap}")
                    if node.tipe == "SYMLINK":
                        status = " [BROKEN LINK]" if broken else ""
                        print(f"  target: {node.tujuan_link}{status}")
            elif cmd == "rm":
                if len(kata) != 2:
                    print("Format: rm <nama>")
                else:
                    node = explorer.rm(kata[1])
                    print(f"Dihapus: {node.path_lengkap}")
            elif cmd == "touch":
                if len(kata) == 4 and kata[2] == "--size":
                    try:
                        ukuran = int(kata[3])
                    except ValueError:
                        print("Ukuran harus berupa angka")
                    else:
                        node = explorer.touch(kata[1], ukuran)
                        print(f"File dibuat: {node.path_lengkap} ({node.ukuran} B)")
                else:
                    print("Format: touch <nama> --size <n>")
            elif cmd == "ln":
                if len(kata) != 3:
                    print("Format: ln <target> <nama>")
                else:
                    node = explorer.ln(kata[1], kata[2])
                    print(f"Symlink dibuat: {node.path_lengkap} -> {node.tujuan_link}")
            elif cmd == "tree":
                if len(kata) == 1:
                    for baris_tree in explorer.tree(follow_links=False):
                        print(baris_tree)
                elif len(kata) == 2 and kata[1] == "--follow-links":
                    for baris_tree in explorer.tree(follow_links=True):
                        print(baris_tree)
                else:
                    print("Format: tree [--follow-links]")
            elif cmd == "find":
                if len(kata) == 3 and kata[1] == "--size":
                    rentang = pecah_rentang(kata[2])
                    if rentang is None:
                        print("Format: find --size <min>..<max>")
                    else:
                        hasil = explorer.find(rentang[0], rentang[1])
                        if not hasil:
                            print("Tidak ada file dalam rentang ukuran tersebut")
                        else:
                            for berkas in hasil:
                                print(berkas.info())
                else:
                    print("Format: find --size <min>..<max>")
            else:
                saran = get_close_matches(cmd, DAFTAR_PERINTAH, n=1)
                if saran:
                    print(f"Perintah tidak dikenal: {cmd}. Maksud kamu '{saran[0]}'?")
                else:
                    print(f"Perintah tidak dikenal: {cmd}")
        except ValueError as err:
            print(err)


if __name__ == "__main__":
    main()