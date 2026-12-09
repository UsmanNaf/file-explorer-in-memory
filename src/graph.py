class DirectedGraph:
    def __init__(self):
        # Menggunakan list bersarang (bukan dict/map) sesuai aturan studi kasus
        # Indeks luar merepresentasikan id_node asal
        self.adjacent = []
        self.nodes = []

    def _ensure_capacity(self, id_node):
        while len(self.adjacent) <= id_node:
            self.adjacent.append([])
            self.nodes.append(None)

    def add_node(self, node):
        """Mendaftarkan objek Node ke dalam graph berdasarkan id_node."""
        self._ensure_capacity(node.id_node)
        self.nodes[node.id_node] = node

    def add_edge(self, start_node, end_node, edge_type):
        """
        Menambahkan directed edge dari start_node ke end_node.
        edge_type: 'CONTAINS' (parent -> child) atau 'SYMLINK' (link -> target)
        """
        self.add_node(start_node)
        self.add_node(end_node)

        # Cegah duplikasi edge yang persis sama
        for target, tipe in self.adjacent[start_node.id_node]:
            if target.id_node == end_node.id_node and tipe == edge_type:
                return

        self.adjacent[start_node.id_node].append((end_node, edge_type))

    def remove_node_edges(self, target_node):
        """
        Menghapus edge keluar milik target_node dan edge masuk bertipe CONTAINS
        saat command rm dijalankan. Edge SYMLINK dibiarkan agar terdeteksi sebagai broken link.
        """
        if target_node.id_node < len(self.adjacent):
            self.adjacent[target_node.id_node] = []

        for i in range(len(self.adjacent)):
            filtered = []
            for neighbor, edge_type in self.adjacent[i]:
                if neighbor.id_node == target_node.id_node and edge_type == "CONTAINS":
                    continue
                filtered.append((neighbor, edge_type))
            self.adjacent[i] = filtered

    def traverse_tree(self, start_node, follow_links=False):
        """
        Menghasilkan daftar baris string untuk command 'tree' dan 'tree --follow-links'.
        Menggunakan DFS dengan path_visited (backtracking) untuk mencegah infinite loop.
        """
        hasil = [f"{start_node.nama}/" if start_node.tipe == "FOLDER" else start_node.nama]
        path_visited = [start_node.id_node]
        self._dfs_tree(start_node, "", follow_links, path_visited, hasil)
        return hasil

    def _dfs_tree(self, current_node, prefix, follow_links, path_visited, hasil):
        if current_node.id_node >= len(self.adjacent):
            return

        # Ambil semua edge CONTAINS dan urutkan berdasarkan nama agar tampilan rapi
        children_edges = [
            (target, tipe)
            for target, tipe in self.adjacent[current_node.id_node]
            if tipe == "CONTAINS" and not target.terhapus
        ]
        children_edges.sort(key=lambda item: item[0].nama)

        for idx, (child, _) in enumerate(children_edges):
            is_last = idx == len(children_edges) - 1
            connector = "└── " if is_last else "├── "
            next_prefix = prefix + ("    " if is_last else "│   ")

            if child.tipe == "FOLDER":
                hasil.append(f"{prefix}{connector}{child.nama}/")
                path_visited.append(child.id_node)
                self._dfs_tree(child, next_prefix, follow_links, path_visited, hasil)
                path_visited.pop()  # Backtrack saat keluar cabang

            elif child.tipe == "FILE":
                hasil.append(f"{prefix}{connector}{child.nama}")

            elif child.tipe == "SYMLINK":
                target_node = self._get_symlink_target(child)

                # Cek apakah target symlink sudah dihapus (broken link)
                if target_node is None or target_node.terhapus:
                    hasil.append(f"{prefix}{connector}{child.nama} -> {child.tujuan_link} [BROKEN LINK]")
                elif not follow_links:
                    hasil.append(f"{prefix}{connector}{child.nama} -> {child.tujuan_link}")
                else:
                    # Mode --follow-links aktif: cek cycle di jalur saat ini
                    if target_node.id_node in path_visited:
                        hasil.append(f"{prefix}{connector}{child.nama} -> {child.tujuan_link} [CYCLE DETECTED]")
                    else:
                        hasil.append(f"{prefix}{connector}{child.nama} -> {child.tujuan_link}")
                        if target_node.tipe == "FOLDER":
                            path_visited.append(target_node.id_node)
                            self._dfs_tree(target_node, next_prefix, follow_links, path_visited, hasil)
                            path_visited.pop()

    def _get_symlink_target(self, link_node):
        """Mencari node tujuan dari edge bertipe SYMLINK milik link_node."""
        if link_node.id_node >= len(self.adjacent):
            return None
        for target, tipe in self.adjacent[link_node.id_node]:
            if tipe == "SYMLINK":
                return target
        return None
