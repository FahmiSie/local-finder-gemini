import os
import sys
from google import genai
from google.genai import Client

# 1. Cek Keberadaan API Key
if "GEMINI_API_KEY" not in os.environ:
    print("\n[EROR] API Key Gemini tidak ditemukan di memori terminal kamu!")
    sys.exit(1)

client = Client()

def scan_local_folder(folder_path):
    """Fungsi scan dengan filter ketat dan pembatas jumlah file"""
    if not os.path.exists(folder_path):
        return f"Error: Folder {folder_path} tidak ditemukan."
    
    # Ditambah `.next`, `dist`, `build` karena kamu mungkin ada project Next.js/Frontend
    ignore_folders = {
        '.git', 'node_modules', 'vendor', 'venv', '.venv', 
        '__pycache__', '.next', 'dist', 'build', '.out'
    }
    
    structure = []
    
    for root, dirs, files in os.walk(folder_path):
        # Lewati folder sampah
        dirs[:] = [d for d in dirs if d not in ignore_folders]
        
        # LOG DEBUG: Cetak folder yang sedang discan agar kamu tahu mana yang berat
        if files:
            print(f" -> Membaca: ...{root[-40:]} ({len(files)} file)")
            
        for file in files:
            relative_path = os.path.relpath(os.path.join(root, file), folder_path)
            structure.append(relative_path)
            
            # PENGAMAN UTAMA: Jika file sudah tembus 1.500 baris, stop scanning!
            if len(structure) >= 1500:
                structure.append("\n[PERINGATAN: Struktur terlalu panjang, dipotong untuk menghemat kuota API]")
                break
        if len(structure) >= 1500:
            break
            
    return "\n".join(structure)

# --- KONFIGURASI JALUR FOLDER ---
target_folder = r"C:\Users\ASUS\Desktop\Tugas Kelas 11\Produktif" 

print(f"Memindai folder: {target_folder}...")
folder_content = scan_local_folder(target_folder)

# --- PERINTAH PENCARIAN ---
prompt_tanya = "Dari daftar file berikut, cari tahu file mana saja yang berkaitan dengan coding PHP atau database MariaDB, dan jelaskan struktur foldernya singkat:"

full_prompt = f"""
{prompt_tanya}

Berikut adalah daftar struktur file di folder lokalku:
{folder_content}
"""

# Cek panjang teks sebelum dikirim (Pengaman Token)
print(f"\nTotal karakter yang akan dikirim: {len(full_prompt)} karakter.")

# --- JALUR ALTERNATIF: EKSPOR KE TEXT FILE ---
print("\n[INFO] Mengalihkan output ke file karena server API sedang sibuk...")
output_file = "daftar_isi_folder.txt"

with open(output_file, "w", encoding="utf-8") as f:
    f.write(full_prompt)

print(f" Sukses! Semua struktur file telah disimpan di: {output_file}")
print("Silakan buka file tersebut, copy isinya, atau langsung upload file .txt tersebut ke web Gemini (gemini.google.com)!")

## if you want to show in the powershell u use, use this way (change from "mengirim data ke gemini" to:)
# print("Mengirimkan data ke Gemini...")

# try:
#     response = client.models.generate_content(
#         model='models/gemini-2.5-flash',
#         contents=full_prompt,
#     )
#     print("\n=== Jawaban Gemini ===")
#     print(response.text)

# except Exception as e:
#     print(f"\n[EROR] Terjadi kesalahan saat memanggil API: {e}")
