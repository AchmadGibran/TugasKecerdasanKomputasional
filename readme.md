## 🎓 Identitas Mahasiswa
*   **Nama:** Achmad Gibran
*   **NIM:** 202412003
*   **Prodi:** Teknik Informatika


# 📑 Laporan Tugas Praktik Coding: Decision Tree Python

Dokumen ini berisi penjelasan detail mengenai implementasi logika pemrograman dan fitur tambahan yang telah diterapkan pada sistem evaluasi akademik mahasiswa.

---

## 🛠️ Detail Implementasi Program

### 1. Penjelasan Data & Logika Decision Tree (IF-ELSE)
| Kategori | Penjelasan & Dokumentasi |
| :--- | :--- |
| **Dataset** | Program memproses data utama: **Andi, Budi, Citra, Deni**, serta penambahan **1 Data Baru: Gibran**. |
| **Dokumentasi** | ![Screenshot Array Data](gambar/array.png) |
| **Logika Utama** | Menggunakan percabangan `IF-ELSE` untuk menentukan status (Aktif/Tidak Aktif) berdasarkan tingkat kehadiran. |
| **Penjelasan Teknis** | Jika Kehadiran "Tinggi" maka Status "Aktif". Jika Kehadiran "Rendah" maka Status "Tidak Aktif". |

---

### 2. Output Program (Visualisasi Data)
| Kategori | Penjelasan & Dokumentasi |
| :--- | :--- |
| **Tampilan** | Output program dikreasikan menggunakan format **Individual Status Card** agar informasi lebih terstruktur. |
| **Dokumentasi** | ![Screenshot Output Program](gambar/output.png) |
| **Detail Keterangan** | Menampilkan Nama, Kehadiran, Tugas, Status, dan Keterangan khusus (Mahasiswa Disiplin). |
| **Penjelasan Teknis** | Menjalankan logika pengecekan ganda: Jika kehadiran Tinggi **DAN** tugas Lengkap, maka muncul keterangan disiplin. |

---

### 3. Penjelasan Fitur & Menu Tambahan
| Kategori | Penjelasan & Dokumentasi |
| :--- | :--- |
| **Fitur Unggulan** | **Sistem Analisis & Estetika Dashboard**: Program mengintegrasikan fungsi cerdas untuk validasi data kolektif dan pengalaman visual pengguna. |
| **Dokumentasi** | ![Ringkasan Evaluasi](gambar/FiturTambahan.png) |
| **Detail Fitur** | 1. **Dashboard Statistik**: Rekapitulasi otomatis total partisipan dan jumlah mahasiswa aktif.<br>2. **Analisis Skor Kelas**: Perhitungan persentase keaktifan kelas secara kolektif (misal: 60.0%).<br>3. **Keputusan Final**: Logika penentu hasil akhir kelulusan kelas (Lulus/Tidak Lulus).<br>4. **Manajemen Visual**: Implementasi warna ANSI dan fitur *clear screen* (`os.system`) agar terminal tetap rapi. |

---

