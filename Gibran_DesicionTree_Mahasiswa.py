#Achmad Gibran - 202412003

import os

def clear_screen():
    # Menghapus teks lama di terminal agar dashboard terlihat bersih
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    # Database Mahasiswa (Data asli + update Gibran)
    data_mahasiswa = [
        {"nama": "Andi",    "hadir": "Tinggi", "tugas": "Lengkap"},
        {"nama": "Budi",    "hadir": "Rendah", "tugas": "Tidak Lengkap"},
        {"nama": "Citra",   "hadir": "Tinggi", "tugas": "Tidak Lengkap"},
        {"nama": "Deni",    "hadir": "Rendah", "tugas": "Lengkap"},
        {"nama": "Gibran",  "hadir": "Tinggi", "tugas": "Lengkap"}
    ]

    # Kode Warna ANSI
    CYAN, GREEN, RED, YELLOW, BOLD, RESET = "\033[96m", "\033[92m", "\033[91m", "\033[93m", "\033[1m", "\033[0m"

    clear_screen()
    print(f"{CYAN}{BOLD}>>> MONITORING AKADEMIK MAHASISWA 2026 <<<{RESET}\n")

    count_aktif = 0
    count_disiplin = 0

    # --- FORMAT OUTPUT: INDIVIDUAL STATUS CARDS ---
    for i, mhs in enumerate(data_mahasiswa, 1):
        # 1. Logika Decision Tree (Manual)
        if mhs["hadir"] == "Tinggi":
            status_label = f"{GREEN}AKTIF{RESET}"
            count_aktif += 1
        else:
            status_label = f"{RED}NON-AKTIF{RESET}"

        # 2. Logika Tambahan: Predikat Disiplin
        is_disiplin = mhs["hadir"] == "Tinggi" and mhs["tugas"] == "Lengkap"
        
        if is_disiplin:
            keterangan = f"{YELLOW}Mahasiswa Disiplin ★{RESET}"
            count_disiplin += 1
        else:
            keterangan = "Perlu Pembinaan Kinerja"

        # --- Visualisasi Card (Menggunakan alignment :< untuk kerapihan) ---
        print(f"{BOLD}ID#{i:03d} | {mhs['nama'].upper()}{RESET}")
        print(f"  ├─ {'Status':<11} : {status_label}")
        print(f"  ├─ {'Presensi':<11} : {mhs['hadir']}")
        print(f"  ├─ {'Tugas':<11} : {mhs['tugas']}")
        print(f"  └─ {'Keterangan':<11} : {keterangan}")
        print(f"{'┄'*48}")

    # --- REKAPITULASI AKHIR ---
    total = len(data_mahasiswa)
    rasio = (count_aktif / total) * 100

    print(f"\n{BOLD}RINGKASAN EVALUASI:{RESET}")
    print(f" {CYAN}●{RESET} Total Partisipan      : {total}")
    print(f" {CYAN}●{RESET} Mahasiswa Aktif       : {count_aktif}")
    print(f" {CYAN}●{RESET} Predikat Disiplin     : {count_disiplin}")
    print(f" {CYAN}●{RESET} Skor Kelulusan Kelas  : {GREEN if rasio >= 60 else RED}{rasio:.1f}%{RESET}")
    
    print(f"\n{BOLD}{'='*48}{RESET}")
    if rasio >= 60:
        print(f"{GREEN}{'HASIL: LULUS EVALUASI':^48}{RESET}")
    else:
        print(f"{RED}{'HASIL: DI BAWAH STANDAR':^48}{RESET}")
    print(f"{BOLD}{'='*48}{RESET}")

if __name__ == "__main__":
    main()