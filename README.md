Sistem Struktur Folder Digital Menggunakan Tree

Proyek ini dibuat untuk memenuhi tugas mata kuliah Struktur Data dan Algoritma (SDA) di Program Studi Teknik Informatika, UIN Syarif Hidayatullah Jakarta (2026).

Secara sederhana, program ini mensimulasikan cara kerja folder di komputer kita. Kalau file atau folder cuma ditumpuk dalam satu daftar lurus (seperti Array atau Linked List biasa), kita bakal kesulitan mengatur folder di dalam folder. Karena itu, proyek ini menggunakan struktur data N-ary Tree agar setiap folder bisa punya banyak sub-folder secara bertingkat (hierarkis).

Dosen Pengampu: Viva Arifin MMSI.
Kelas: 3A.TI
Anggota Kelompok 5:
Agitsna Nurazkia Kamilah (1251420040)

Aida Husna Awaliyah (1251420035)

Nafisyatul Nur Azahra (1251420001)

Nazwa Azzahra Riandini (1251420100)

Zahratunnida Ayudi (1251420032)



Program ini dibangun menggunakan Python dan mendukung beberapa operasi dasar pengelolaan folder:

Inisialisasi Root: Membuat folder utama sebagai titik awal direktori.

Tambah Sub-folder (insert_subfolder): Menambahkan folder baru di dalam folder induk tertentu, lengkap dengan pengecekan agar tidak ada nama ganda di dalam induk yang sama.

Validasi Nama Folder: Menolak nama folder kosong atau yang mengandung karakter ilegal (/ \ : * ? " < > |).

Identifikasi Peran Folder: Otomatis mengenali apakah sebuah folder berperan sebagai Root (akar), Parent / Child (induk sekaligus anak), atau Child / Leaf (folder ujung yang belum punya sub-folder).

Pencarian Folder (search_folder): Mencari lokasi folder berdasarkan nama atau path-nya secara rekursif (DFS).

Tampilan Hierarki: Menampilkan seluruh susunan folder secara rapi dan berjenjang di terminal.

Traversal (Penelusuran Pohon): Mendukung tiga metode penelusuran: Preorder, Inorder (anak pertama → node → sisa anak), dan Postorder.

🌳 Contoh Struktur Folder

Saat dijalankan, program mensimulasikan struktur direktori seperti ini:

Folder Utama (Root) [/Folder Utama]
├── Akademik (Parent / Child) [/Folder Utama/Akademik]
│   ├── Tugas (Child / Leaf) [/Folder Utama/Akademik/Tugas]
│   └── Materi (Child / Leaf) [/Folder Utama/Akademik/Materi]
├── Penelitian (Child / Leaf) [/Folder Utama/Penelitian]
├── Administrasi (Child / Leaf) [/Folder Utama/Administrasi]
└── Pribadi (Child / Leaf) [/Folder Utama/Pribadi]

Hasil Traversal:

Preorder: ['Folder Utama', 'Akademik', 'Tugas', 'Materi', 'Penelitian', 'Administrasi', 'Pribadi']

Inorder: ['Tugas', 'Akademik', 'Materi', 'Folder Utama', 'Penelitian', 'Administrasi', 'Pribadi']

Postorder: ['Tugas', 'Materi', 'Akademik', 'Penelitian', 'Administrasi', 'Pribadi', 'Folder Utama']

🛠️ Teknologi & Persyaratan

Bahasa: Python 3.x

Library Bawaan: datetime (mencatat waktu pembuatan folder) dan re (validasi nama folder).

Tidak perlu install library tambahan.

🚀 Cara Menjalankan Program

Clone repository ini:

git clone https://github.com/username/nama-repository.git

Masuk ke folder proyek:

cd nama-repository

Jalankan file Python:

python main.py

(Sesuaikan main.py dengan nama file Python di repository kamu).

Gambaran Performa (Big-O):

Kalau jumlah total folder adalah $n$, tinggi pohon adalah $h$, dan panjang nama folder adalah $m$:

Buat Root & Validasi Nama: Waktu $O(m)$, Memori $O(1)$

Pencarian Folder: Waktu $O(n)$ (pada kondisi terburuk), Memori $O(h)$

Tambah Sub-folder: Waktu $O(n)$, Memori $O(h)$

Tampilan Hierarki & Traversal: Waktu $O(n)$, Memori $O(n)$

Rencana Pengembangan Selanjutnya:

Menambahkan Dictionary (Hash Map) sebagai indeks supaya pencarian folder bisa jauh lebih cepat, dari $O(n)$ menjadi $O(1)$ rata-rata.

Mengubah penelusuran rekursif menjadi iteratif menggunakan Stack agar aman saat menangani struktur folder yang sangat dalam.

Menambahkan fitur rename dan hapus folder (delete) di menu interaktif terminal atau antarmuka grafis (GUI).
