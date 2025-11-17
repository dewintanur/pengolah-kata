import tkinter as tk
from tkinter import ttk, messagebox
from collections import Counter

# === Artikel dari Soal ===
artikel = """
Dalam kehidupan suatu negara, pendidikan memegang peranan yang amat
penting untuk menjamin kelangsungan hidup negara dan bangsa, karena pendidikan
merupakan wahana untuk meningkatkan dan mengembangkan kualitas sumber daya
manusia. Seiring dengan perkembangan teknologi komputer dan teknologi informasi,
sekolah-sekolah di Indonesia sudah waktunya mengembangkan Sistem Informasi
manajemennya agar mampu mengikuti perubahan jaman.
SISKO mampu memberikan kemudahan pihak pengelola menjalankan
kegiatannya dan meningkatkan kredibilitas dan akuntabilitas sekolah dimata siswa,
orang tua siswa, dan masyakat umumnya.Penerapan teknologi informasi untuk
menunjang proses pendidikan telah menjadi kebutuhan bagi lembaga pendidikan di
Indonesia. Pemanfaatan teknologi informasi ini sangat dibutuhkan untuk
meningkatkan efisiensi dan produktivitas bagi manajemen pendidikan. Keberhasilan
dalam peningkatan efisiensi dan produktivitas bagi manajemen pendidikan akan ikut
menentukan kelangsungan hidup lembaga pendidikan itu sendiri. Dengan kata lain
menunda penerapan teknologi informasi dalam lembaga pendidikan berarti menunda
kelancaran pendidikan dalam menghadapi persaingan global.
Pemanfaatan teknologi informasi diperuntukkan bagi peningkatan kinerja
lembaga pendidikan dalam upayanya meningkatkan kualitas Sumber Daya Manusia
Indonesia. Guru dan pengurus sekolah tidak lagi disibukkan oleh pekerjaan-pekerjaan
operasional, yang sesungguhnya dapat digantikan oleh komputer. Dengan demikian
dapat memberikan keuntungan dalam efisien waktu dan tenaga.
Penghematan waktu dan kecepatan penyajian informasi akibat penerapan
teknologi informasi tersebut akan memberikan kesempatan kepada guru dan pengurus
sekolah untuk meningkatkan kualitas komunikasi dan pembinaan kepada siswa.
Dengan demikian siswa akan merasa lebih dimanusiakan dalam upaya
mengembangkan kepribadian dan pengetahuannya.
Sebagai contoh yang paling utama adalah sistem penjadwalan yang harus
dilakukan setiap awal semester. Biasanya membutuhkan waktu lama untuk menyusun penjadwalan, Dengan SISKO dapat selesai dalam waktu singkat. Untuk
mempermudah bagian administrasi kurikulum sekolah, SISKO menyediakan fasilitas
istimewa yang merupakan inti dari sistem kurikulum sekolah yaitu membantu dalam
pembuatan penjadwalan mata pelajaran sekolah yang dapat diproses tidak lebih lama
dari 10 menit. Administrator hanya akan memasukkan kondisi dari masing-masing
guru yang akan mengajar baik itu dalam 1 minggu seorang guru dapat mengajar berapa
jam, selain itu dapat juga melakukan pemesanan tempat dan penempatan hari libur
masing-masing guru dalam 1 minggu masa mengajar. Setelah semua kondisi
dimasukkan, sistem akan memproses semua data tersebut sehingga menghasilkan
jadwal yang optimal dan dapat langsung dipakai karena sistem akan mendeteksi
sehingga tidak akan ada jadwal yang bertumpukan satu dengan yang lainnya.
Setelah semua kondisi dimasukkan, sistem akan memproses semua data
tersebut sehingga menghasilkan jadwal yang optimal dan dapat langsung dipakai
karena sistem akan mendeteksi sehingga tidak akan ada jadwal yang bertumpukan satu
dengan yang lainnya. Setelah permasalahan penjadwalan dapat ditangani dengan baik,
hal yang tidak kalah pentingnya adalah memasukkan data siswa.
Program SISKO telah menyediakan fasilitas untuk penanganan penilaian
siswa yang secara langsung memasukkan nilai ke dalam raport dan siap dicetak. Untuk
sistem penilaian siswa, yang dapat melakukan pengisian hanya Guru yang mengajar
mata pelajaran. Sistem penilaian telah disesuaikan dengan KBK sehingga masingmasing guru dapat memasukkan deskripsi narasi dari mata pelajaran. Untuk
menampilkan data penilaian dapat disesuaikan kembali dengan kebijaksanaan dari
masing-masing lembaga pendidikan apakah ingin menampilkan data nilai akhir siswa
maupun menampilkan data nilai siswa setiap kali mengadakan test ataupun tugas
tertentu.
Selain Modul untuk penjadwalan dan Modul Penilaian siswa, SISKO juga
memberikan fasilitas untuk bagian administrasi keuangan sekolah dalam hal
pembayaran SPP siswa. Bagian administrasi dapat langsung mengecek siapa siswa
yang mempunyai tunggakan SPP dan untuk detail histori pembayaran SPP dari
masing-masing siswa dapat dicetak seperti mencetak buku tabungan di bank sehingga
mempermudah pekerjaan pihak administrasi keuangan. Administrasi keuangan dapat
langsung melakukan pengaturan data pembayaran masing-masing siswa sesuai
dengan kebutuhan dan dapat diubah sewaktu-waktu apabila ada kenaikan pembayaran SPP. Apabila siswa tersebut akan melakukan pembayaran, petugas dapat langsung
memasukkan data. Hal sama juga dapat dilakukan untuk Data pembayaran
Sumbangan Sukarela dan Tabungan Karyawisata.
"""

def cari_kata():
    kata = entry_cari.get().strip().lower()
    if kata == "":
        messagebox.showwarning("Peringatan", "Masukkan kata yang ingin dicari.")
        return

    teks = text_artikel.get("1.0", tk.END).lower()
    jumlah = teks.split().count(kata)

    hasil.delete("1.0", tk.END)
    hasil.insert(tk.END, f"Kata: '{kata}' ditemukan sebanyak {jumlah} kali.\n")


def ganti_kata():
    kata_lama = entry_lama.get().strip()
    kata_baru = entry_baru.get().strip()

    if kata_lama == "" or kata_baru == "":
        messagebox.showwarning("Peringatan", "Masukkan kata lama dan kata baru.")
        return

    teks = text_artikel.get("1.0", tk.END)
    teks_baru = teks.replace(kata_lama, kata_baru)

    text_artikel.delete("1.0", tk.END)
    text_artikel.insert(tk.END, teks_baru)

    hasil.delete("1.0", tk.END)
    hasil.insert(tk.END, f"Berhasil mengganti '{kata_lama}' menjadi '{kata_baru}'.\n")

def urutkan_kata():
    teks = bersihkan_teks()
    kata_list = sorted(teks)

    hasil.delete("1.0", tk.END)
    hasil.insert(tk.END, "Kata terurut A–Z:\n\n")
    for k in kata_list:
        hasil.insert(tk.END, f"- {k}\n")


def frekuensi_kata():
    teks = bersihkan_teks()
    hitung = Counter(teks)
    hasil.delete("1.0", tk.END)
    hasil.insert(tk.END, "Frekuensi Kata (A–Z):\n\n")

    for kata in sorted(hitung):
        hasil.insert(tk.END, f"{kata} : {hitung[kata]}x\n")


def bersihkan_teks():
    teks = text_artikel.get("1.0", tk.END).lower()
    for simbol in ",.:\n":
        teks = teks.replace(simbol, " ")
    return [k for k in teks.split(" ") if k.strip() != ""]

# gui
root = tk.Tk()
root.title("Aplikasi Pengolah Artikel - TRASPAC")
root.geometry("900x750")
root.configure(bg="#eef2f7")

style = ttk.Style()
style.theme_use("clam")

style.configure("TButton", padding=8, relief="flat", background="#4a90e2", foreground="white")
style.map("TButton", background=[("active", "#357ABD")])


judul = ttk.Label(root, text="Aplikasi Pengolah Artikel",
                  font=("Segoe UI", 16, "bold"))
judul.pack(pady=10)


frame1 = ttk.LabelFrame(root, text="Artikel")
frame1.pack(fill="both", expand=True, padx=20, pady=10)

text_artikel = tk.Text(frame1, wrap="word", height=10, font=("Segoe UI", 11))
text_artikel.pack(fill="both", expand=True, padx=10, pady=10)
text_artikel.insert(tk.END, artikel)


frame2 = ttk.LabelFrame(root, text="Fitur Pengolahan")
frame2.pack(fill="x", padx=20, pady=10)

ttk.Label(frame2, text="Cari kata:").grid(row=0, column=0, padx=5, pady=5)
entry_cari = ttk.Entry(frame2, width=30)
entry_cari.grid(row=0, column=1, padx=5)
ttk.Button(frame2, text="Cari", command=cari_kata).grid(row=0, column=2, padx=5)

ttk.Label(frame2, text="Kata lama:").grid(row=1, column=0, padx=5, pady=5)
entry_lama = ttk.Entry(frame2, width=30)
entry_lama.grid(row=1, column=1, padx=5)

ttk.Label(frame2, text="Kata baru:").grid(row=2, column=0, padx=5, pady=5)
entry_baru = ttk.Entry(frame2, width=30)
entry_baru.grid(row=2, column=1, padx=5)

ttk.Button(frame2, text="Ganti", command=ganti_kata).grid(row=1, column=2, rowspan=2, padx=5)


ttk.Button(frame2, text="Urutkan Kata A–Z", command=urutkan_kata).grid(row=3, column=0, columnspan=3, pady=10)

ttk.Button(frame2, text="Frekuensi Kata", command=frekuensi_kata).grid(row=4, column=0, columnspan=3, pady=5)


frame3 = ttk.LabelFrame(root, text="Hasil")
frame3.pack(fill="both", expand=True, padx=20, pady=10)

hasil = tk.Text(frame3, wrap="word", height=10, font=("Segoe UI", 11))
hasil.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()
