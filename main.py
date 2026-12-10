import sys
from difflib import get_close_matches
from src import Node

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
        "rm <nama>                Hapus file atau symlink",
        "pwd / history / help     Folder aktif, riwayat perintah, bantuan",
        "exit                     Keluar",
    ]
    print("\n".join(daftar))


def main():
    order = baca_order(sys.argv)
    root = Node(0, "/", "/", "FOLDER")
    riwayat = []
    print(f"Virtual File Explorer siap (order={order}). Ketik 'help' untuk bantuan.")

    while True:
        try:
            baris = input(f"{root.path_lengkap}> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not baris:
            continue

        riwayat.append(baris)
        kata = baris.split()
        cmd = kata[0]

        if cmd == "exit":
            break
        elif cmd == "help":
            tampilkan_bantuan()
        elif cmd == "pwd":
            print(root.path_lengkap)
        elif cmd == "history":
            for i, item in enumerate(riwayat, start=1):
                print(f"{i}. {item}")
        elif cmd == "mkdir":
            if len(kata) < 2:
                print("Format: mkdir <nama>")
            else:
                print(f"mkdir {kata[1]}")
        elif cmd == "cd":
            if len(kata) < 2:
                print("Format: cd <path>")
            else:
                print(f"cd {kata[1]}")
        elif cmd == "ls":
            print("ls")
        elif cmd == "stat":
            if len(kata) < 2:
                print("Format: stat <path>")
            else:
                print(f"stat {kata[1]}")
        elif cmd == "rm":
            if len(kata) < 2:
                print("Format: rm <nama>")
            else:
                print(f"rm {kata[1]}")
        elif cmd == "touch":
            if len(kata) >= 4 and kata[2] == "--size":
                try:
                    ukuran = int(kata[3])
                    if ukuran < 0:
                        print("Ukuran tidak boleh negatif")
                    else:
                        print(f"touch {kata[1]} ukuran={ukuran}")
                except ValueError:
                    print("Ukuran harus berupa angka")
            else:
                print("Format: touch <nama> --size <n>")
        elif cmd == "ln":
            if len(kata) < 3:
                print("Format: ln <target> <nama>")
            else:
                print(f"ln {kata[1]} -> {kata[2]}")
        elif cmd == "tree":
            ikuti_link = "--follow-links" in kata
            print(f"tree follow_links={ikuti_link}")
        elif cmd == "find":
            if len(kata) >= 3 and kata[1] == "--size":
                rentang = pecah_rentang(kata[2])
                if rentang is None:
                    print("Format: find --size <min>..<max>")
                elif rentang[0] < 0 or rentang[1] < 0:
                    print("Ukuran tidak boleh negatif")
                elif rentang[0] > rentang[1]:
                    print("Batas minimum tidak boleh lebih besar dari maksimum")
                else:
                    print(f"find {rentang[0]}..{rentang[1]}")
            else:
                print("Format: find --size <min>..<max>")
        else:
            saran = get_close_matches(cmd, DAFTAR_PERINTAH, n=1)
            if saran:
                print(f"Perintah tidak dikenal: {cmd}. Maksud kamu '{saran[0]}'?")
            else:
                print(f"Perintah tidak dikenal: {cmd}")


if __name__ == "__main__":
    main()