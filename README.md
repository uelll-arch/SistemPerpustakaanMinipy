# 📚 Sistem Perpustakaan Mini

> Program perpustakaan berbasis terminal, dibangun dari tujuh struktur data yang saling terhubung.

Mini Project UAS **Struktur Data** · Informatika · Matana University

---

## ✦ Tentang Proyek

Sistem Perpustakaan Mini adalah aplikasi command-line yang ditulis dengan Python murni, tanpa library tambahan. Program ini mengelola katalog buku, peminjaman dan pengembalian, antrean reservasi, serta riwayat peminjaman. Setiap fiturnya sengaja dibangun di atas satu struktur data tertentu, supaya cara kerja masing-masing struktur data terlihat langsung dalam penggunaan sehari-hari.

---

## ✦ Fitur

* **Katalog buku:** lihat semua buku, cari berdasarkan ID atau nama pengarang, tambah buku baru, dan hapus buku
* **Tong sampah:** buku yang dihapus bisa dipulihkan, yang terakhir dihapus dipulihkan lebih dulu
* **Peminjaman dan pengembalian:** status buku otomatis berubah antara Tersedia dan Dipinjam
* **Reservasi:** antre untuk buku yang sedang dipinjam, dan saat buku dikembalikan, orang pertama di antrean langsung meminjamnya
* **Riwayat peminjaman:** tampilkan seluruh catatan atau hapus berdasarkan nomor
* **Hierarki kategori:** tampilan pohon Perpustakaan → Kategori → Buku, lengkap dengan root, leaf, level, dan tinggi pohon
* **Relasi graph:** adjacency list, derajat node, penelusuran BFS per level, dan pencarian jalur antar node

---

## ✦ Struktur Data yang Dipakai

| Struktur Data | Dipakai untuk | Di dalam kode |
|---|---|---|
| Map / Dictionary | Katalog buku, indeks pengarang, antrean tiap buku | `katalog`, `antrean`, `buat_indeks_pengarang()` |
| Set | Menandai node yang sudah dikunjungi, menggabungkan vertex | `dikunjungi`, `vertex` |
| Stack (LIFO) | Tong sampah buku | `Stack`, `tong_sampah` |
| Queue (FIFO) | Reservasi buku dan antrean BFS | `Queue`, `antrean` |
| Linked List | Riwayat peminjaman, fondasi Stack dan Queue | `Node`, `LinkedList`, `riwayat` |
| Tree | Hierarki Perpustakaan → Kategori → Buku | `buat_tree()`, `tampilkan_tree()` |
| Graph (BFS) | Relasi antar node dan pencarian jalur | `bfs()`, `lihat_graph()`, `cari_jalur()` |

Stack dan Queue tidak memakai `list` bawaan Python. Keduanya dibangun di atas kelas `LinkedList` buatan sendiri.

## ✦ Menu Utama

```
=== PERPUSTAKAAN MINI ===
1. Katalog Buku (Maps) dan Tong Sampah (Stack)
2. Pinjam Buku
3. Kembalikan Buku
4. Reservasi Buku (Queue)
5. Riwayat Peminjaman (Linked List)
6. Tree (Hierarki Kategori)
7. Graph (Relasi Kategori dan Buku)
0. Keluar
```