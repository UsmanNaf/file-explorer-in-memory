from src import Node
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
        else:
            print(f"Perintah tidak dikenal: {cmd}")
            
if __name__ == "__main__":
    main()