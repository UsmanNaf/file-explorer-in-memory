from src import Node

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


def main():
    root = Node(0, "/", "/", "folder")
    print(root.info())

    while True:
        try:
            baris = input(f"{root.path_lengkap}> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not baris:
            continue

        kata = baris.split()
        cmd = kata[0]

        if cmd == "exit":
            break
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
            if len(kata) >= 4 and kata[2] == " size":
                try:
                    ukuran = int(kata[3])
                    if ukuran < 0:
                        print("Ukuran tidak boleh negatif")
                    else:
                        print(f"touch {kata[1]} ukuran={ukuran}")
                except ValueError:
                    print("Ukuran harus berupa angka")
            else:
                print("Format: touch <nama>  size <n>")
        elif cmd == "ln":
            if len(kata) < 3:
                print("Format: ln <target> <nama>")
            else:
                print(f"ln {kata[1]} -> {kata[2]}")
        elif cmd == "tree":
            ikuti_link = "--follow-links" in kata
            print(f"tree follow_links={ikuti_link}")
        elif cmd == "find":
            if len(kata) >= 3 and kata[1] == " size":
                rentang = pecah_rentang(kata[2])
                if rentang is None:
                    print("Format: find size <min>..<max>")
                elif rentang[0] > rentang[1]:
                    print("Batas minimum tidak boleh lebih besar dari maksimum")
                else:
                    print(f"find {rentang[0]}..{rentang[1]}")
            else:
                print("Format: find size <min>..<max>")
        else:
            print(f"Perintah tidak dikenal: {cmd}")


if __name__ == "__main__":
    main()