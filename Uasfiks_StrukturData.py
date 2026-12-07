# ---------- Linked List, Stack, Queue ----------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def kosong(self):
        return self.head is None

    def peek(self):
        """Lihat data paling depan tanpa menghapusnya."""
        return None if self.head is None else self.head.data

    def panjang(self):
        jumlah, bantu = 0, self.head
        while bantu is not None:
            jumlah += 1
            bantu = bantu.next
        return jumlah

    def ke_list(self):
        hasil, bantu = [], self.head
        while bantu is not None:
            hasil.append(bantu.data)
            bantu = bantu.next
        return hasil

    def tambah_depan(self, data):
        node_baru = Node(data)
        node_baru.next = self.head
        self.head = node_baru

    def tambah_belakang(self, data):
        node_baru = Node(data)
        if self.head is None:
            self.head = node_baru
            return
        bantu = self.head
        while bantu.next is not None:
            bantu = bantu.next
        bantu.next = node_baru

    def hapus_depan(self):
        if self.head is None:
            return None
        data = self.head.data
        self.head = self.head.next
        return data

    def hapus_nomor(self, nomor):
        """Hapus node ke-nomor (mulai dari 1), kembalikan datanya atau None."""
        if self.head is None or nomor < 1:
            return None
        if nomor == 1:
            return self.hapus_depan()
        sebelum = self.head
        for _ in range(nomor - 2):
            sebelum = sebelum.next
            if sebelum is None:
                return None
        if sebelum.next is None:
            return None
        data = sebelum.next.data
        sebelum.next = sebelum.next.next
        return data


class Stack(LinkedList):  # head = top, LIFO: push dan pop sama-sama di depan
    def push(self, data):
        self.tambah_depan(data)

    def pop(self):
        return self.hapus_depan()


class Queue(LinkedList):  # head = front, FIFO: enqueue di rear, dequeue di front
    def __init__(self):
        super().__init__()
        self.rear = None

    def enqueue(self, data):
        node_baru = Node(data)
        if self.rear is None:
            self.head = self.rear = node_baru
        else:
            self.rear.next = node_baru
            self.rear = node_baru

    def dequeue(self):
        data = self.hapus_depan()
        if self.head is None:
            self.rear = None
        return data


# ---------- Data awal ----------
katalog = {
    "B001": {"judul": "Algoritma dan Pemrograman", "pengarang": "Rinaldi Munir", "tahun": 2016, "kategori": "Teknologi", "tersedia": True},
    "B002": {"judul": "Laskar Pelangi", "pengarang": "Andrea Hirata", "tahun": 2005, "kategori": "Novel", "tersedia": True},
    "B003": {"judul": "Struktur Data dengan Python", "pengarang": "Budi Raharjo", "tahun": 2019, "kategori": "Teknologi", "tersedia": False},
    "B004": {"judul": "Bumi Manusia", "pengarang": "Pramoedya Ananta Toer", "tahun": 1980, "kategori": "Novel", "tersedia": True},
    "B005": {"judul": "Basis Data", "pengarang": "Abdul Kadir", "tahun": 2014, "kategori": "Teknologi", "tersedia": True},
}
counter_id = len(katalog)

riwayat = LinkedList()
riwayat.tambah_belakang({"nama": "Budi", "id": "B003", "judul": "Struktur Data dengan Python"})
tong_sampah = Stack()  # Stack: buku yang dihapus, yang terakhir dihapus dipulihkan duluan
antrean = {}  # Maps: ID buku -> Queue reservasi


def input_id():
    return input("ID buku: ").upper().strip()


def jalankan_menu(judul, opsi, teks_kembali="Kembali"):
    """opsi: {"1": (teks, fungsi)}. Pilihan 0 otomatis keluar dari menu."""
    while True:
        print(f"\n=== {judul} ===")
        for kunci, (teks, _) in opsi.items():
            print(f"{kunci}. {teks}")
        print(f"0. {teks_kembali}")
        pilih = input("Pilih menu: ").strip()
        if pilih == "0":
            return
        if pilih in opsi:
            opsi[pilih][1]()
        else:
            print("Pilihan tidak valid.")


# ---------- Maps (Dictionary): katalog buku ----------
def tampilkan_buku(daftar_id):
    print(f"\n{'ID':<6}{'Judul':<40}{'Pengarang':<24}{'Tahun':<7}{'Kategori':<12}Status")
    for id_buku in daftar_id:
        buku = katalog[id_buku]
        status = "Tersedia" if buku["tersedia"] else "Dipinjam"
        print(f"{id_buku:<6}{buku['judul']:<40}{buku['pengarang']:<24}{buku['tahun']:<7}{buku['kategori']:<12}{status}")


def buat_indeks_pengarang():
    indeks = {}
    for id_buku, buku in katalog.items():
        indeks.setdefault(buku["pengarang"].lower(), []).append(id_buku)
    return indeks


def kategori_valid(kategori):
    # Nama kategori dan ID buku sama-sama jadi node di Tree, jadi tolak nama yang bisa bentrok:
    # "Perpustakaan" (root) dan pola ID buku (B001, B002, ...).
    if kategori == "" or kategori.lower() == "perpustakaan":
        return False
    return not (kategori[0].upper() == "B" and kategori[1:].isdecimal())


def tambah_buku():
    global counter_id
    judul = input("Judul: ").strip()
    pengarang = input("Pengarang: ").strip()
    tahun = input("Tahun: ").strip()
    kategori = input("Kategori (contoh: Teknologi): ").strip().title()

    if judul == "" or pengarang == "":
        return print("Judul dan pengarang tidak boleh kosong.")
    if not tahun.isdecimal():
        return print("Tahun harus angka.")
    if not kategori_valid(kategori):
        return print("Kategori tidak valid.")

    counter_id += 1  # counter hanya naik, jadi ID tidak pernah dipakai ulang
    id_baru = f"B{counter_id:03d}"
    katalog[id_baru] = {"judul": judul, "pengarang": pengarang, "tahun": int(tahun),
                        "kategori": kategori, "tersedia": True}
    print(f"Buku ditambahkan dengan ID {id_baru}.")


# ---------- Stack: tong sampah buku ----------
def hapus_buku():
    id_buku = input_id()
    if id_buku not in katalog:
        return print("ID buku tidak ditemukan.")
    if not katalog[id_buku]["tersedia"]:
        return print("Buku sedang dipinjam, tidak bisa dihapus.")

    data = katalog.pop(id_buku)
    tong_sampah.push({"id": id_buku, "data": data})  # push: taruh di tumpukan paling atas
    print("Buku dihapus dan dipindah ke tong sampah.")


def pulihkan_buku():
    item = tong_sampah.pop()  # pop: ambil yang paling atas = yang terakhir dihapus (LIFO)
    if item is None:
        return print("Tong sampah kosong.")
    katalog[item["id"]] = item["data"]  # ID aman dipakai lagi karena tidak pernah dipakai ulang
    print(f"Buku {item['id']} - {item['data']['judul']} dipulihkan.")


def lihat_tong_sampah():
    if tong_sampah.kosong():
        return print("Tong sampah kosong.")
    teratas = tong_sampah.peek()  # peek: lihat yang paling atas tanpa mengambilnya
    print(f"Isi tong sampah: {tong_sampah.panjang()} buku. "
          f"Berikutnya dipulihkan: {teratas['id']} - {teratas['data']['judul']}")
    for no, item in enumerate(tong_sampah.ke_list(), 1):
        print(f"{no}. {item['id']} - {item['data']['judul']}" + (" (teratas)" if no == 1 else ""))


def tampil_semua_buku():
    if len(katalog) == 0:
        return print("Katalog kosong.")
    tampilkan_buku(katalog)


def cari_id():
    id_cari = input_id()
    if id_cari in katalog:
        tampilkan_buku([id_cari])
    else:
        print("ID buku tidak ditemukan.")
    print("Langkah pencarian: 1 lookup (O(1) rata-rata)")


def cari_pengarang():
    nama = input("Nama pengarang: ").lower().strip()
    indeks = buat_indeks_pengarang()
    hasil = []
    if nama in indeks:
        hasil = indeks[nama]
    elif nama != "":
        for kunci in indeks:
            if nama in kunci:
                hasil = hasil + indeks[kunci]

    if len(hasil) == 0:
        print("Pengarang tidak ditemukan.")
    else:
        tampilkan_buku(hasil)


def menu_katalog():
    jalankan_menu("KATALOG BUKU (MAPS) DAN TONG SAMPAH (STACK)", {
        "1": ("Tampilkan semua buku", tampil_semua_buku),
        "2": ("Cari berdasarkan ID", cari_id),
        "3": ("Cari berdasarkan pengarang", cari_pengarang),
        "4": ("Tambah buku", tambah_buku),
        "5": ("Hapus buku (masuk tong sampah)", hapus_buku),
        "6": ("Pulihkan buku yang terakhir dihapus", pulihkan_buku),
        "7": ("Lihat tong sampah", lihat_tong_sampah),
    })


# ---------- Peminjaman ----------
def pinjam_buku():
    nama = input("Nama peminjam: ").strip()
    id_buku = input_id()
    if nama == "":
        return print("Nama peminjam tidak boleh kosong.")
    if id_buku not in katalog:
        return print("ID buku tidak ditemukan.")
    if not katalog[id_buku]["tersedia"]:
        return print("Buku sedang dipinjam. Silakan reservasi lewat menu Reservasi.")

    buku = katalog[id_buku]
    buku["tersedia"] = False
    riwayat.tambah_belakang({"nama": nama, "id": id_buku, "judul": buku["judul"]})
    print(f"{nama} meminjam {buku['judul']}.")


def kembalikan_buku():
    id_buku = input_id()
    if id_buku not in katalog:
        return print("ID buku tidak ditemukan.")
    buku = katalog[id_buku]
    if buku["tersedia"]:
        return print("Buku ini tidak sedang dipinjam.")

    if id_buku in antrean and not antrean[id_buku].kosong():
        penerima = antrean[id_buku].dequeue()  # dequeue: orang paling depan di antrean (FIFO)
        riwayat.tambah_belakang({"nama": penerima["nama"], "id": id_buku, "judul": buku["judul"]})
        print(f"Buku {buku['judul']} dikembalikan dan langsung dipinjam {penerima['nama']} (antrean pertama).")
    else:
        buku["tersedia"] = True
        print(f"Buku {buku['judul']} dikembalikan dan kini tersedia.")


# ---------- Queue: reservasi buku ----------
def antre_buku():
    nama = input("Nama: ").strip()
    id_buku = input_id()
    if nama == "":
        return print("Nama tidak boleh kosong.")
    if id_buku not in katalog:
        return print("ID buku tidak ditemukan.")
    if katalog[id_buku]["tersedia"]:
        return print("Buku tersedia, langsung pinjam lewat menu Pinjam Buku.")

    if id_buku not in antrean:
        antrean[id_buku] = Queue()
    for data in antrean[id_buku].ke_list():
        if data["nama"].lower() == nama.lower():
            return print("Kamu sudah ada di antrean buku ini.")

    antrean[id_buku].enqueue({"nama": nama})  # enqueue: masuk di belakang antrean
    print(f"{nama} masuk antrean nomor {antrean[id_buku].panjang()}.")


def lihat_antrean():
    ada_antrean = False
    for id_buku, q in antrean.items():
        if not q.kosong():
            ada_antrean = True
            print(f"\n{id_buku} - {katalog[id_buku]['judul']} (giliran berikutnya: {q.peek()['nama']})")
            for no, data in enumerate(q.ke_list(), 1):
                print(f"  {no}. {data['nama']}")
    if not ada_antrean:
        print("Belum ada antrean.")


def menu_reservasi():
    jalankan_menu("RESERVASI BUKU (QUEUE)", {
        "1": ("Antre untuk buku yang sedang dipinjam", antre_buku),
        "2": ("Lihat antrean", lihat_antrean),
    })


# ---------- Linked List: riwayat peminjaman ----------
def tampilkan_riwayat():
    daftar = riwayat.ke_list()
    if len(daftar) == 0:
        print("Riwayat masih kosong.")
        return False
    for no, data in enumerate(daftar, 1):
        print(f"{no}. {data['nama']} - {data['judul']} ({data['id']})")
    return True


def hapus_riwayat():
    if not tampilkan_riwayat():
        return
    nomor = input("Hapus nomor: ").strip()
    if not nomor.isdecimal():
        return print("Nomor harus angka.")
    data = riwayat.hapus_nomor(int(nomor))
    if data is None:
        print("Nomor tidak ditemukan.")
    else:
        print(f"Catatan {data['nama']} - {data['judul']} dihapus.")


def menu_riwayat():
    jalankan_menu("RIWAYAT PEMINJAMAN (LINKED LIST)", {
        "1": ("Tampilkan riwayat", tampilkan_riwayat),
        "2": ("Hapus catatan berdasarkan nomor", hapus_riwayat),
    })


# ---------- Tree: hierarki Perpustakaan > Kategori > Buku ----------
def buat_tree():
    """Maps: node -> daftar anak. Node yang tidak jadi kunci = leaf (buku)."""
    tree = {"Perpustakaan": []}
    for id_buku, buku in katalog.items():
        kategori = buku["kategori"]
        if kategori not in tree:
            tree[kategori] = []
            tree["Perpustakaan"].append(kategori)
        tree[kategori].append(id_buku)
    return tree


def tampilkan_tree(tree, nama_node="Perpustakaan", tingkat=0):
    """Traversal preorder (rekursi): cetak node dulu, lalu anak-anaknya."""
    label = nama_node
    if nama_node in katalog:
        label = nama_node + " - " + katalog[nama_node]["judul"]
    peran = ", root" if tingkat == 0 else (", leaf" if nama_node not in tree else "")
    print("  " * tingkat + "|-- " + label + f" (level {tingkat}{peran})")
    for anak in tree.get(nama_node, []):
        tampilkan_tree(tree, anak, tingkat + 1)


def lihat_tree():
    tree = buat_tree()
    print("\n=== HIERARKI KATEGORI BUKU (TREE) ===")
    tampilkan_tree(tree)
    jumlah_leaf = sum(1 for anak in tree.values() for node in anak if node not in tree)
    tinggi = max(level for _, level in bfs(tree, "Perpustakaan")[0])
    print(f"Root: Perpustakaan | Jumlah leaf: {jumlah_leaf} | Tinggi pohon: {tinggi}")


def menu_tree():
    jalankan_menu("TREE (HIERARKI KATEGORI)", {
        "1": ("Tampilkan Tree (root, leaf, tinggi)", lihat_tree),
    })


# ---------- Graph: data Tree yang sama dibaca sebagai graph berarah ----------
# Vertex = Perpustakaan/kategori/buku, edge = hubungan induk -> anak, disimpan sebagai adjacency list.
def bfs(graph, awal):
    """Telusur graph per level pakai Queue. Kembalikan (urutan, induk)."""
    dikunjungi = {awal}  # Set: cek "sudah dikunjungi?" tanpa mengulang node
    induk = {awal: None}  # Maps: node -> node asalnya (dipakai untuk menyusun jalur)
    level = {awal: 0}
    urutan = []
    antrian = Queue()
    antrian.enqueue(awal)

    while not antrian.kosong():
        sekarang = antrian.dequeue()
        urutan.append((sekarang, level[sekarang]))
        for tetangga in graph.get(sekarang, []):
            if tetangga not in dikunjungi:
                dikunjungi.add(tetangga)
                induk[tetangga] = sekarang
                level[tetangga] = level[sekarang] + 1
                antrian.enqueue(tetangga)
    return urutan, induk


def cari_node(teks, graph):
    teks = teks.strip()
    if teks == "":
        return "Perpustakaan"
    if teks.upper() in katalog:
        return teks.upper()
    for nama in graph:
        if nama.lower() == teks.lower():
            return nama
    return None


def lihat_graph():
    graph = buat_tree()
    edge = [(a, b) for a, anak in graph.items() for b in anak]
    vertex = set(graph) | {b for _, b in edge}  # Set: gabungan (union) node induk dan node anak
    derajat_masuk = {}
    for _, b in edge:
        derajat_masuk[b] = derajat_masuk.get(b, 0) + 1

    print("\n=== GRAPH BERARAH (adjacency list) ===")
    for node, tetangga in graph.items():
        print(f"{node} -> {tetangga}")
    print("Edge: " + ", ".join(f"{a}->{b}" for a, b in edge))
    print(f"Vertex (V) = {len(vertex)}, Edge (E) = {len(edge)}")
    print(f"E = V - 1 ({len(edge)} = {len(vertex) - 1}): ciri Tree, yaitu graph khusus.")

    lebar = max(len(node) for node in vertex) + 2
    print(f"\n{'Node':<{lebar}}Out  In")
    for node in sorted(vertex):
        print(f"{node:<{lebar}}{len(graph.get(node, [])):<5}{derajat_masuk.get(node, 0)}")
    print("Out = jumlah anak (leaf: 0), In = jumlah induk (root: 0).")


def jalankan_bfs():
    graph = buat_tree()
    awal = cari_node(input("Mulai dari (kategori/ID buku, kosong = Perpustakaan): "), graph)
    if awal is None:
        return print("Node tidak ditemukan.")

    per_level = {}
    for node, level in bfs(graph, awal)[0]:
        per_level.setdefault(level, []).append(node)

    print("\nBFS (per level), level = jumlah langkah dari titik awal:")
    for level, isi in per_level.items():
        print(f"  Level {level}: " + ", ".join(isi))
    if len(per_level) == 1:
        print("  (node ini tidak punya anak, jadi tidak ada yang ditelusuri lagi)")


def cari_jalur():
    graph = buat_tree()
    asal = cari_node(input("Dari (kosong = Perpustakaan): "), graph)
    tujuan = cari_node(input("Ke (kategori/ID buku): "), graph)
    if asal is None or tujuan is None:
        return print("Node tidak ditemukan.")

    induk = bfs(graph, asal)[1]
    if tujuan not in induk:
        return print("Tidak ada jalur (graph berarah, jalannya hanya turun ke anak).")
    jalur = []
    while tujuan is not None:  # telusuri balik dari tujuan lewat induk sampai titik awal
        jalur.append(tujuan)
        tujuan = induk[tujuan]
    print("Jalur: " + " -> ".join(reversed(jalur)))


def menu_graph():
    jalankan_menu("GRAPH (BERARAH, ADJACENCY LIST)", {
        "1": ("Adjacency list, edge, dan derajat node", lihat_graph),
        "2": ("BFS (telusur per level)", jalankan_bfs),
        "3": ("Cari jalur antar node", cari_jalur),
    })


if __name__ == "__main__":
    jalankan_menu("PERPUSTAKAAN MINI", {
        "1": ("Katalog Buku (Maps) dan Tong Sampah (Stack)", menu_katalog),
        "2": ("Pinjam Buku", pinjam_buku),
        "3": ("Kembalikan Buku", kembalikan_buku),
        "4": ("Reservasi Buku (Queue)", menu_reservasi),
        "5": ("Riwayat Peminjaman (Linked List)", menu_riwayat),
        "6": ("Tree (Hierarki Kategori)", menu_tree),
        "7": ("Graph (Relasi Kategori dan Buku)", menu_graph),
    }, teks_kembali="Keluar")
    print("Terima kasih telah menggunakan sistem!")