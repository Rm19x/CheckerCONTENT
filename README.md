#  Mr.Rm19 Checker Content 

![Python](https://img.shields.io/badge/Python-3.8%2B-gold?)

**Mr.Rm19 Checker Content**  aplikasi desktop  untuk melakukan verifikasi konten pada URL/sitemap secara massal (*bulk*) dengan performa tinggi menggunakan fitur *multi-threading*.


---
<img src="https://raw.githubusercontent.com/Rm19x/CheckerCONTENT/refs/heads/main/scren.png">

##  Fitur Utama

-  **Multi-Threading Cepat**: Kecepatan pengecekan hingga 100 thread sekaligus tanpa membuat aplikasi *freeze* (*Anti-Lag*).
-  **Statistik Real-Time**: Pemantauan langsung jumlah **Total**, **Valid (Match)**, **Tidak Match**, dan **Gagal/Error**.
-  **Penyimpanan Otomatis**: Semua URL yang cocok (*MATCH*) otomatis tersimpan rapi ke file `found.txt`.
-  **Bypass SSL Check**: Mengabaikan sertifikat SSL bergaransi untuk memeriksa domain HTTP/HTTPS tanpa hambatan.

---





##  Cara Menggunakan Aplikasi

1. **Buka Aplikasi**: Jalankan file `main.exe` atau `python main.py ( source code )`.
2. **Pilih File List**: Klik tombol **Browse...** lalu pilih file `.txt` yang berisi daftar domain (contoh: `list.txt`).
3. **Masukkan Path/Sitemap**: Isi path target yang ingin dicek (contoh: `ramdanganteng.xml / .html / .php `).
4. **Masukkan Konten Target**: Tentukan kata/frasa yang ingin dicari di dalam halaman tersebut (contoh: `ramdanganteng`).
5. **Atur Kecepatan (Threads)**: Sesuaikan jumlah thread (default: `10`).
6. **Mulai Pengecekan**: Klik **START CHECKING**.
7. **Lihat Hasil**:
   - Hasil pengecekan akan ditampilkan pada **Output Log**.
   - Ringkasan dapat dilihat pada indikator **Live Statistics**.
   - Seluruh URL valid tersimpan di file `found.txt`.

---

##  Format File List Domain (`list.txt`)

Isi file list domain dalam bentuk satu domain per baris:
```text
example.com
google.in
google.co.in
google.com
```

---

##  Author & Credits

- **Developer**: Mr.Rm19
