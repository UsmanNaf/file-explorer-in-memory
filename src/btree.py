class Entry:
    def __init__(self, key, value=None, child=None):
        self.key = key          
        self.value = value      
        self.child = child      
        self.deleted = False    


class BTreeNode:
    def __init__(self, is_leaf, entries=None):
        self.is_leaf = is_leaf
        self.entries = entries if entries is not None else []


class BTree:
    def __init__(self, order=3):
        if order < 3:
            raise ValueError("Order B-Tree minimal 3")
        self.order = order
        self.root = BTreeNode(is_leaf=True)
        self.size = 0
        self.height = 1
        self.visited_count = 0  

    def reset_visited_count(self):
        self.visited_count = 0

    
    def get(self, key):
        node = self.root
        while not node.is_leaf:
            self.visited_count += 1
            i = self._child_index(node, key)
            node = node.entries[i].child

        self.visited_count += 1
        for entry in node.entries:
            if entry.key == key and not entry.deleted and not entry.value.terhapus:
                return entry.value
        return None

    
    def insert_file(self, file_node):
        """Helper agar FileExplorer cukup mengirim objek Node."""
        key = (file_node.ukuran, file_node.id_node)
        self.put(key, file_node)

    def put(self, key, value):
        path = []
        node = self.root
        while not node.is_leaf:
            self.visited_count += 1
            i = self._child_index(node, key)
            guide = node.entries[i]
            if key < guide.key:
                guide.key = key
            path.append(node)
            node = guide.child

        self.visited_count += 1
        for entry in node.entries:
            if entry.key == key:
                
                entry.value = value
                entry.deleted = False
                return

        node.entries.insert(self._insertion_point(node, key), Entry(key, value, None))
        self.size += 1

        while len(node.entries) == self.order:
            sibling = self._split(node)
            if not path:
                self.root = BTreeNode(False, [
                    Entry(node.entries[0].key, None, node),
                    Entry(sibling.entries[0].key, None, sibling),
                ])
                self.height += 1
                return
            parent = path.pop()
            position = next(i for i, entry in enumerate(parent.entries) if entry.child is node)
            parent.entries.insert(position + 1, Entry(sibling.entries[0].key, None, sibling))
            node = parent

    
    def find_range(self, min_size, max_size):
        """Mengembalikan list objek Node dengan ukuran inklusif [min_size, max_size]."""
        hasil = []
        self._find_range(self.root, min_size, max_size, hasil)
        return hasil

    def _find_range(self, node, min_size, max_size, hasil):
        if node is None:
            return

        self.visited_count += 1

        if node.is_leaf:
            for entry in node.entries:
                file_size = entry.key[0]
                if min_size <= file_size <= max_size:
                    if not entry.deleted and not entry.value.terhapus:
                        hasil.append(entry.value)
                elif file_size > max_size:
                    
                    break
            return

       
        for i in range(len(node.entries)):
            lower_bound = node.entries[i].key[0]
            
            upper_bound = node.entries[i + 1].key[0] if i + 1 < len(node.entries) else float('inf')

            if upper_bound < min_size:
                continue
            if lower_bound > max_size:
                break

            self._find_range(node.entries[i].child, min_size, max_size, hasil)

    def lazy_delete(self, file_node):
        """Menandai entry sebagai terhapus tanpa mengubah struktur pohon."""
        key = (file_node.ukuran, file_node.id_node)
        node = self.root
        while not node.is_leaf:
            i = self._child_index(node, key)
            node = node.entries[i].child

        for entry in node.entries:
            if entry.key == key:
                entry.deleted = True
                return True
        return False

    def _child_index(self, node, key):
        i = 0
        while i + 1 < len(node.entries) and node.entries[i + 1].key <= key:
            i += 1
        return i

    def _insertion_point(self, node, key):
        i = 0
        while i < len(node.entries) and node.entries[i].key < key:
            i += 1
        return i

    def _split(self, node):
        mid = self.order // 2
        sibling = BTreeNode(node.is_leaf, node.entries[mid:])
        node.entries = node.entries[:mid]
        return sibling
