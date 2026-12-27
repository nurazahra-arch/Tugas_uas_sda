# Sistem Struktur Folder Digital Menggunakan N-ary Tree

Proyek ini dibuat untuk memenuhi tugas mata kuliah **Struktur Data dan Algoritma (SDA)** pada Program Studi Teknik Informatika, UIN Syarif Hidayatullah Jakarta (2026).

Program ini mensimulasikan pengelolaan folder di komputer. Folder disusun menggunakan struktur data **N-ary Tree**, sehingga setiap folder dapat memiliki banyak sub-folder secara hierarkis.

## Informasi Mata Kuliah

- **Dosen Pengampu:** Viva Arifin MMSI.
- **Kelas:** 3A.TI

## Anggota Kelompok 5

| Nama | NIM |
| --- | --- |
| Agitsna Nurazkia Kamilah | 1251420040 |
| Aida Husna Awaliyah | 1251420035 |
| Nafisyatul Nur Azahra | 1251420001 |
| Nazwa Azzahra Riandini | 1251420100 |
| Zahratunnida Ayudi | 1251420032 |

## Fitur Program

Program dibangun menggunakan Python dan mendukung operasi berikut:

- **Inisialisasi root** — membuat folder utama sebagai titik awal direktori.
- **Tambah sub-folder** — menambahkan folder baru ke induk tertentu dengan pengecekan nama ganda.
- **Validasi nama folder** — menolak nama kosong atau nama yang mengandung karakter ilegal `/ \ : * ? " < > |`.
- **Identifikasi peran folder** — membedakan root, parent/child, dan leaf.
- **Pencarian folder** — mencari folder berdasarkan nama atau path secara rekursif menggunakan DFS.
- **Tampilan hierarki** — menampilkan struktur folder secara berjenjang di terminal.
- **Traversal pohon** — mendukung metode preorder, inorder, dan postorder.

## Struktur Folder

Contoh struktur yang digunakan saat program dijalankan:

```text
Dokumen [Root] (/Dokumen)
  |-- Akademik [Parent/Child] (/Dokumen/Akademik)
    |-- Tugas [Leaf] (/Dokumen/Akademik/Tugas)
    |-- Materi [Leaf] (/Dokumen/Akademik/Materi)
  |-- Penelitian [Leaf] (/Dokumen/Penelitian)
  |-- Administrasi [Leaf] (/Dokumen/Administrasi)
  |-- Pribadi [Leaf] (/Dokumen/Pribadi)
```

## Cara Menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan perintah berikut dari direktori proyek:

```bash
python "Sistem-Folder-Digital.py"
```

## Contoh Hasil Traversal

```text
Preorder : ['Dokumen', 'Akademik', 'Tugas', 'Materi', 'Penelitian', 'Administrasi', 'Pribadi']
Inorder  : ['Tugas', 'Akademik', 'Materi', 'Dokumen', 'Penelitian', 'Administrasi', 'Pribadi']
Postorder: ['Tugas', 'Materi', 'Akademik', 'Penelitian', 'Administrasi', 'Pribadi', 'Dokumen']
```

## Analisis Kompleksitas

Jika jumlah total folder adalah `n`, tinggi pohon adalah `h`, dan panjang nama folder adalah `m`:

| Operasi | Waktu | Memori |
| --- | --- | --- |
| Buat root dan validasi nama | `O(m)` | `O(1)` |
| Cari folder | `O(n)` pada kasus terburuk | `O(h)` |
| Tambah sub-folder | `O(n)` pada kasus terburuk | `O(h)` |
| Tampilan hierarki dan traversal | `O(n)` | `O(n)` |

## Rencana Pengembangan

- Menambahkan dictionary/hash map sebagai indeks pencarian agar pencarian menjadi rata-rata `O(1)`.
- Mengubah penelusuran rekursif menjadi iteratif menggunakan stack untuk struktur folder yang sangat dalam.
- Menambahkan fitur rename dan hapus folder pada terminal atau antarmuka grafis (GUI).
