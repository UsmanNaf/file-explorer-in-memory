class BSTNode:
    def __init__(self, file_node):
        self.key = file_node.nama      # Key pembanding (nama file/folder)
        self.value = file_node         # Referensi ke objek Node milik rekan Anda
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.visited_count = 0         # Counter node yang dikunjungi untuk Eksperimen 1

    def reset_visited_count(self):
        self.visited_count = 0

    # --- 1. INSERT ---
    def insert(self, file_node):
        """Memasukkan objek Node ke BST. Mengembalikan False jika nama duplikat."""
        self.root, inserted = self._insert(self.root, file_node)
        return inserted

    def _insert(self, current, file_node):
        if current is None:
            return BSTNode(file_node), True

        self.visited_count += 1
        if file_node.nama < current.key:
            current.left, inserted = self._insert(current.left, file_node)
        elif file_node.nama > current.key:
            current.right, inserted = self._insert(current.right, file_node)
        else:
            # Nama duplikat ditolak sesuai spesifikasi command mkdir/touch
            return current, False

        return current, inserted

    # --- 2. SEARCH ---
    def search(self, nama):
        """Mencari objek Node berdasarkan nama. Mengembalikan objek Node atau None."""
        return self._search(self.root, nama)

    def _search(self, current, nama):
        if current is None:
            return None

        self.visited_count += 1
        if nama == current.key:
            return current.value
        elif nama < current.key:
            return self._search(current.left, nama)
        else:
            return self._search(current.right, nama)

    # --- 3. DELETE (3 Kasus Standar) ---
    def delete(self, nama):
        """Menghapus node berdasarkan nama (untuk command rm)."""
        self.root, deleted = self._delete(self.root, nama)
        return deleted

    def _delete(self, current, nama):
        if current is None:
            return None, False

        self.visited_count += 1
        if nama < current.key:
            current.left, deleted = self._delete(current.left, nama)
        elif nama > current.key:
            current.right, deleted = self._delete(current.right, nama)
        else:
            # Node ditemukan! Tangani 3 kasus:
            # Kasus 1 & 2: Tidak punya anak atau hanya punya 1 anak
            if current.left is None:
                return current.right, True
            elif current.right is None:
                return current.left, True

            # Kasus 3: Punya 2 anak -> Cari In-Order Successor (terkecil di subtree kanan)
            successor = self._find_min(current.right)
            current.key = successor.key
            current.value = successor.value
            current.right, _ = self._delete(current.right, successor.key)
            return current, True

        return current, deleted

    def _find_min(self, current):
        while current.left is not None:
            self.visited_count += 1
            current = current.left
        return current

    # --- 4. IN-ORDER TRAVERSAL ---
    def inorder(self):
        """Mengembalikan list objek Node terurut berdasarkan nama (untuk command ls)."""
        hasil = []
        self._inorder(self.root, hasil)
        return hasil

    def _inorder(self, current, hasil):
        if current is None:
            return
        self._inorder(current.left, hasil)
        hasil.append(current.value)
        self._inorder(current.right, hasil)

    # --- 5. GET HEIGHT (Untuk Eksperimen 1) ---
    def get_height(self):
        """Menghitung tinggi pohon BST."""
        return self._get_height(self.root)

    def _get_height(self, current):
        if current is None:
            return 0
        left_height = self._get_height(current.left)
        right_height = self._get_height(current.right)
        return 1 + max(left_height, right_height)

