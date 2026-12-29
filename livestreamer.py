#!/usr/bin/env python3
"""
LiveStreamer 1.0.30.1 (Plive) - penjadwal live YouTube + pengirim video loop via ffmpeg.
GUI: Tkinter (ringan). Streaming: ffmpeg -c copy (video dikirim asli, tanpa encode).

Baru di 1.0.30.1:
- Perbaikan video terbalik / miring di YouTube: video yang punya metadata rotasi (rekaman HP) sekarang
  di-encode tegak sekali (disimpan di cache) sebelum dikirim.

Baru di 1.0.30:
- Potong awal video acak (Sesi Stream & Mode Acak Harian): centang, isi Min-Maks detik. Tiap live video
  dimulai dari detik acak di rentang itu (tidak berulang sebelum semua pilihan terpakai) dan, bila
  'Selesai saat video habis' dicentang, live berakhir di ujung video. File master tidak diubah.
  'Tetap full durasi' = bagian depan yang dilewati dipindah ke belakang (panjang video tetap sama).

Baru di 1.0.29:
- Build: ffmpeg & ffprobe benar-benar dimasukkan ke installer (.github/workflows/release.yml).

Baru di 1.0.27:
- Aktifkan Jadwal / Stop Jadwal / Stop Live / Stop All membuka daftar centang channel: bisa satu, beberapa,
  atau semua. Klik kanan baris judul channel = aksi untuk channel itu saja. Judul channel menampilkan ON/OFF.

Baru di 1.0.26:
- ffmpeg & ffprobe sudah ada di dalam installer, tidak diunduh lagi saat pasang.

Baru di 1.0.25:
- Pengaturan Channel: tab Live Abadi & Konten Live bisa digulir, 'Deskripsi per negara' tidak terpotong lagi.

Baru di 1.0.24:
- 1 jam jadwal = 1 live: 'Live Sekarang' tidak lagi menambah live kedua di jam yang sama, dan jadwal
  tidak menyalakan lagi jam yang sudah dimulai manual.
- Panel SEDANG LIVE menampilkan jam jadwal dan judul yang benar-benar dipakai.

Baru di 1.0.23:
- Jam tayang tepat: media disiapkan 15 menit sebelum jadwal (config "prep_minutes"), event YouTube & stream
  baru dimulai pada jamnya. Zona waktu PC ditampilkan di kanan atas.
- Acak video & thumbnail: tidak berulang sebelum semua terpakai, file baru di folder langsung ikut,
  jatah lama dibuang bila sumber media diganti.

Baru di 1.0.22:
- Video vertikal selalu diperbesar & dipotong (pilihan bingkai hitam / blur dihapus).

Baru di 1.0.21:
- Extend otomatis: saat durasi habis, bila penonton >= batas, live diperpanjang N menit (maks 2 putaran);
  bila penonton turun di bawah batas selama perpanjangan, live diakhiri.
- Video vertikal 9:16 (master yang sudah vertikal dipakai apa adanya): di-encode sekali ke folder cache (vertikaldari<nama>.mp4), lalu live memakai file itu.
- Edit satu baris jam hanya menampilkan & mengubah jam itu (klik kanan > 'Edit Semua Jam' untuk semuanya).

Baru di 1.0.20:
- Saklar dipisah: centang sidebar (LIVE ABADI PER CHANNEL) HANYA untuk Live Abadi; tombol 'Aktifkan Jadwal'
  untuk jadwal mingguan + Mode Acak Harian (klik kanan > 'Nonaktifkan Jadwal' untuk mematikan). Data lama:
  saklar jadwal mengikuti saklar lama channel itu.
- Tabel: 'Jadwal OFF' bila belum diaktifkan, 'Terlewat HH:MM' untuk jam yang sudah lewat; log peringatan
  saat jam jadwal tiba tapi jadwal belum aktif.

Baru di 1.0.14:
- Kolom "Judul per negara" & "Deskripsi per negara" (format ### 🇺🇸 USA + blok ``` + spintax, sama
  dengan Live Abadi) di Sesi Stream, Mode Acak Harian, dan Live Abadi. Dipakai sebagai CADANGAN: bila
  Google Translate error (HTTP 429 dsb) untuk suatu bahasa, teks manual negara itu langsung dipakai. Negara yang
  ditulis manual tetapi tidak dicentang di daftar bahasa tetap dipasang. Bisa dipakai tanpa auto translate.

Baru di 1.0.13:
- Auto Translate dibuat seperti Live Abadi: judul & deskripsi diterjemahkan saat live berjalan, tetapi
  dipasang ke YouTube SETELAH live selesai (VOD). Selama live/upcoming YouTube menerima lalu membuang
  terjemahan, jadi dulu hasilnya sering kosong. Sekarang: tunggu status complete -> update
  (defaultLanguage + defaultAudioLanguage diisi, terjemahan lama digabung) -> dibaca ulang sebagai bukti
  ("TERSIMPAN di YouTube" di log). Belum tersimpan = cek ulang 20d, 1m, 3m, 10m, 30m, 1j (maks 4x update,
  berhenti bila kuota habis).

Baru di 1.0.10:
- Auto Live PER CHANNEL di sidebar: satu centang untuk tiap channel (5 channel = 5 pengaturan sendiri-sendiri),
  tiap perubahan minta konfirmasi manual dengan ringkasan isinya (jadwal / acak harian / live abadi).
  Channel yang baru ditambahkan mulai dari OFF sampai dicentang.
- Tombol 'Start Sekarang' diganti 'Aktifkan Jadwal': memastikan jadwal channel berjalan di jam yang diatur
  (menyalakan Auto Live channel itu bila OFF) dan menampilkan jam live berikutnya - TIDAK langsung live.
  Live langsung tetap ada di klik kanan > 'Live Sekarang', dengan konfirmasi.

Baru di 0.6.0 (tampilan):
- Rombak total UI: tema gelap, sidebar (akun, channel, backup, Auto Live, CPU/RAM), kartu ringkasan
  (Live sekarang / Menunggu / Selesai / Error), tabel jadwal baru, panel log yang bisa digeser ukurannya.
- Semua dialog ikut tema; dialog Sesi sekarang bisa digulir & tombol Simpan/Batal selalu terlihat
  (sebelumnya terpotong di layar kecil). Dialog ditengahkan di jendela induk.
- Tidak ada perubahan logika streaming / jadwal / backup.

Baru di 0.5.16:
- Jatah acak DI AWAL: tiap jadwal hari ini langsung dapat stream key, video & thumbnail (tanpa ulang),
  terlihat di tabel (kolom Stream Key & Video) dan di log "Rencana acak". Live memakai jatah itu.
- Pengaturan Sesi Stream (judul, video, thumbnail, deskripsi, dst) diingat per channel: "Tambah" selalu
  terisi pengaturan terakhir, meski semua jadwal sudah dihapus.
- Bar bawah menampilkan CPU / RAM sistem dan jam; kolom "Aksi" (tombol \u25b8) di tiap baris membuka menu
  Edit / Duplikasi / Hapus / Aktifkan Jadwal / Live Sekarang / Stop Live.
- Durasi acak: isi Durasi (minimal) + Durasi maksimal -> tiap live memilih durasi acak di antara keduanya.
- End stream acak: live berakhir 0 s/d N menit LEBIH AWAL dari durasinya (N diatur di Sesi Stream).
- Video & thumbnail dari folder (lokal / Google Drive) dibagi acak tanpa pengulangan (shuffle-bag):
  tiap jadwal dapat file berbeda sampai semua terpakai, baru diacak ulang bila jadwal > jumlah file.
- Stream key dibagikan acak tanpa pengulangan antar live (bukan selalu key pertama).

Baru di 0.5.15:
- Mode Acak Harian punya tab "Konten Live": Judul, Deskripsi, Video, Thumbnail (+pratinjau), Kategori,
  Tags, Privasi, Durasi, Live serentak diisi langsung di situ (kolom kosong = ikut sesi yang dicentang
  'Ikut Mode Acak Harian'). Bila tidak ada sesi yang dicentang, Mode Acak Harian jalan sendiri dari tab ini.
- Auto Translate Multi Bahasa (judul & deskripsi) di Sesi Stream, Mode Acak Harian, dan Live Abadi:
  pilih bahasa (Pilih Semua / Populer / RPM Tinggi), terjemahan dipasang ke live lewat YouTube
  localizations setelah live nyala (tidak menunda start). Penerjemah: Google Translate (tanpa API key).
- Tabel & log berwarna: LIVE hijau, menunggu kuning, selesai abu-abu, error merah, baris selang-seling;
  baris Mode Acak Harian (tanpa sesi) tampil di tabel lengkap dengan jam acaknya.

Baru di 0.5.14:
- Mode GDriveFolder: bila video yang terpilih ditolak Google (kuota habis), otomatis mencoba video
  lain di folder yang sama, dan lebih dulu memakai video yang sudah ada di cache.

Baru di 0.5.13:
- Jalur cadangan Drive lewat LOGIN AKUN CHANNEL: bila link publik ditolak Google (kuota unduhan
  habis), unduhan otomatis pindah ke Drive API memakai akun yang login, lalu lanjut dari byte
  terakhir. Aktifkan sekali: "Login / Tes" > tambah izin Google Drive (+ aktifkan Google Drive API
  di Google Cloud project yang sama). Link publik tetap jalur utama.
- Perbaikan: unduhan yang dibatalkan / thread mati sekarang dihidupkan lagi otomatis.

Baru di 0.5.12:
- Permintaan ke Drive memakai User-Agent browser dan, untuk unduhan dari awal, GET biasa tanpa
  header Range (sama seperti browser / aplikasi AdaLive). Range hanya dipakai saat melanjutkan.

Baru di 0.5.11:
- Penolakan Drive sekarang dijelaskan PERSIS (kuota habis / file tidak publik / halaman lain, lengkap
  dengan judul halaman Google), dan halaman konfirmasi virus-scan file besar dilewati otomatis.
- Cara cepat bila Drive menolak: taruh videonya di folder cache (nama bebas, ukuran harus sama
  persis dengan file Drive) -> dipakai otomatis, unduhan dihentikan.

Baru di 0.5.10:
- Video Google Drive DIUNDUH PENUH dulu ke folder cache (bisa dilanjutkan, coba lagi tanpa batas
  bila Drive menolak), baru live mulai dan berjalan dari file lokal. Selama live tidak ada koneksi
  ke Drive sama sekali. Mau langsung main sambil mengunduh: "drive_wait_full": false di config.json.

Baru di 0.5.9 (live anti-putus dari Google Drive):
- Video Drive tetap langsung main (tanpa menunggu unduh), tapi DISIMPAN juga ke folder cache di
  latar belakang. Begitu lengkap, setiap putaran loop dibaca dari disk -> tidak lagi membebani
  kuota unduhan Google (penyebab "Drive menolak" / "Stream ends prematurely").
- Bila Drive menolak sementara: koneksi ke ffmpeg TIDAK ditutup, aplikasi mencoba lagi tanpa batas.
- Bila ffmpeg berhenti tak terduga (internet / RTMP putus): otomatis dijalankan ulang dengan key
  yang sama. Live hanya berhenti bila di-Stop manual / durasi jadwal habis / aplikasi dimatikan.
- Matikan cache dengan "drive_cache": false di config.json.

Baru di 0.5.8:
- Tombol "Hapus Akun..." di baris atas: menghapus 1 akun/channel LENGKAP (semua API, token,
  pengaturan channel, jadwal/sesi channel itu). Ada konfirmasi dan cadangan otomatis dulu.
  Menghapus 1 API saja tetap lewat "API YouTube..." > Hapus.

Baru di 0.5.7:
- 1 channel bisa punya BANYAK API YouTube (Client ID + Secret). Tombol "API YouTube...":
  daftar API milik channel itu saja (channel A dan B tidak pernah tercampur), tiap API punya
  token sendiri. Tampil: nama, Client ID, token, perkiraan kuota hari ini, status tes.
- Kuota API habis (quotaExceeded) -> otomatis pindah ke API berikutnya di channel yang sama
  (tanpa menghentikan live). Urutan di daftar = prioritas. Kuota reset tengah malam Pacific.
- Tombol Tambah, Login / Tes, Tes Semua, Naik/Turun, Hapus, Hapus yang rusak, Ubah Nama,
  Tandai Aktif. Client ID yang sama di channel berbeda tidak lagi digabung/berbagi token.
- Backup / Import ikut menyimpan semua API tambahan.

Baru di 0.5.6:
- Google Drive TIDAK PERLU login / izin Drive lagi. Video & thumbnail dibaca dari link
  Drive yang dibagikan "Siapa saja yang memiliki link" (Anyone with the link), dari akun
  Drive mana pun. Login Google sekarang hanya untuk YouTube (tidak ada lagi "Service
  unavailable" gara-gara Drive). Folder acak: folder harus di-share publik juga.
  Mau kembali ke cara lama (Drive lewat API + login): "drive_public": false di config.json.

Baru di 0.5.5:
- Video dari Google Drive sekarang DI-STREAM LANGSUNG (tidak diunduh dulu, tidak ada cache
  video, tanpa encode): ffmpeg membaca video lewat proxy lokal 127.0.0.1 yang meneruskan
  request ke Drive API dengan token yang selalu diperbarui, jadi live cepat mulai dan hemat disk.
  Mau kembali ke mode unduh + cache: isi "drive_direct": false di config.json.
  (Thumbnail tetap diunduh, ukurannya kecil.)

Baru di 0.5.4:
- Login Google mode SALIN-TEMPEL (seperti panel YTmads): klik Login / Tes, salin link
  ke browser mana pun (boleh di PC sendiri), pilih akun, lalu salin URL hasil redirect
  (http://localhost:8099/?code=...) dan tempel di kotak dialog. Kalau browser-nya ada di
  mesin yang sama dengan app, kode ditangkap otomatis.
- Halaman login Google selalu minta PILIH AKUN (select_account), jadi tidak lagi otomatis
  memakai akun Workspace/kantor yang salah ("Service unavailable")

Baru di 0.5.3:
- Tambah Akun: kolom "Nama Channel" (label akun, contoh: SAD). Nama dipakai di daftar akun,
  log, dan kolom Channel sesi baru. Tombol "Ubah Nama..." untuk akun yang sudah ada

Baru di 0.5.2:
- Baris Live Abadi hanya tampil kalau sudah diaktifkan (diatur lewat tombol "Live Abadi...");
  menekan Hapus pada baris Live Abadi = mematikannya
- Akun ganda (file client_secret yang sama terdaftar 2x) otomatis digabung
- Cadangan otomatis sebelum Hapus / Import: folder 'backup' (15 terakhir)

Baru di 0.5.1:
- Pilih banyak baris (Ctrl+klik, Shift+klik, Ctrl+A) lalu Hapus / Duplikasi sekaligus
- Klik kanan di daftar: menu Edit, Duplikasi, Hapus, Start, Stop, Pilih Semua
- Login / Tes: pilihan "YouTube saja" (tanpa izin Google Drive) untuk akun yang
  menampilkan "Service unavailable" saat login

Baru di 0.5:
- Tambah Akun: 2 opsi - (1) pilih file client_secret.json, atau (2) paste Client ID + Client Secret
  (file JSON dibuat otomatis di folder 'secrets')
- Login / Tes cukup SEKALI. Token tersimpan; kalau sudah login, tidak perlu tes lagi
- Export Backup / Import Backup LENGKAP (1 file JSON): jadwal, pengaturan channel, akun,
  client secret, dan token login. Pindah server = Import Backup lalu Start, tanpa login ulang
- Backup otomatis terbaru di folder 'backup' (plive-backup-latest.json)
- Link login Google dicatat di log (kalau browser di server tidak terbuka, copy link-nya)

Baru di 0.4:
- Stream Key: pilihan OTOMATIS (centang -> aplikasi membuat N key lewat API & menyimpannya)
  atau MANUAL (isi sendiri / pakai key yang sudah tersimpan)
- Live serentak: 1 sesi bisa menyalakan N live sekaligus di jam mulai (tiap live 1 key berbeda)
- Live Abadi: bisa diatur Jam mulai + Hari seperti sesi biasa
- Pratinjau thumbnail (File / Folder acak / Google Drive) di dialog sesi & Live Abadi
- Upload thumbnail diulang otomatis kalau gagal + petunjuk penyebab di log

Baru di 0.3:
- Ikon Plive (jendela, taskbar, shortcut)
- Pengaturan Channel (per akun): Stream Key, Mode Acak Harian, Live Abadi
- Stream Key: daftar key per channel, dipakai acak (key yang sedang dipakai dilewati)
- Mode Acak Harian: jam dasar + geser + acak menit, jumlah event/hari acak Min-Max
- Live Abadi: 1 live nonstop tambahan, jalan terus & otomatis nyala lagi kalau putus
- Tombol START / STOP Auto Live (mengatur semua jadwal otomatis)
- Beberapa live dari sesi yang sama boleh jalan bersamaan (untuk mode acak harian)

Baru di 0.2:
- Spintax {a|b|c} (bisa bersarang) di Judul, Deskripsi, Tags
- Semua tombol keyboard (Ctrl+A/C/V/X/Z, Delete, dll) + klik kanan, juga di layout non-Latin
- Video & thumbnail bisa dari Google Drive (file / folder), di-cache lokal
"""
import os
import sys
import re
import json
import hashlib
import time
import random
import queue
import shutil
import threading
import subprocess
import uuid
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import datetime as dt
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog

# ----------------------------------------------------------------- tema & komponen tampilan (0.6)
import tkinter.font as tkfont

P = {   # palet warna (tema gelap)
    "bg": "#0d1117", "side": "#10161e", "surface": "#161c26", "surface2": "#1d2531", "raised": "#273141",
    "border": "#2a3442", "text": "#e6ebf2", "muted": "#8b98ab", "faint": "#5d6a7d",
    "accent": "#6d7dff", "accent_hv": "#8591ff", "accent_dn": "#5767ea", "on_accent": "#ffffff",
    "ok": "#34d399", "warn": "#fbbf24", "info": "#63a4ff", "danger": "#f87171",
    "sel": "#26335c", "stripe": "#19212c",
}
MUTED, FAINT, DANGER, SUCCESS, WARN = P["muted"], P["faint"], P["danger"], P["ok"], P["warn"]
UI_FONT = "TkDefaultFont"
MONO_FONT = "TkFixedFont"


def blend(c1, c2, t):
    """Campur dua warna hex (#rrggbb): t=0 -> c1, t=1 -> c2. Dipakai untuk latar ikon yang lembut."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def F(size=10, bold=False, mono=False):
    """Tuple font sesuai tema (family dipilih saat apply_theme)."""
    return (MONO_FONT if mono else UI_FONT, size, "bold" if bold else "normal")


def apply_theme(root):
    """Pasang tema gelap ke seluruh ttk + widget tk klasik (Text, Menu, Listbox, Toplevel)."""
    global UI_FONT, MONO_FONT
    fams = set(tkfont.families(root))
    UI_FONT = next((f for f in ("Segoe UI Variable Text", "Segoe UI", "Inter", "SF Pro Text", "Helvetica Neue",
                                "Noto Sans", "DejaVu Sans") if f in fams), UI_FONT)
    MONO_FONT = next((f for f in ("Cascadia Mono", "Consolas", "Menlo", "DejaVu Sans Mono", "Courier New")
                      if f in fams), MONO_FONT)
    for name in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont", "TkCaptionFont", "TkTooltipFont"):
        try:
            tkfont.nametofont(name).configure(family=UI_FONT, size=10)
        except tk.TclError:
            pass
    try:
        tkfont.nametofont("TkFixedFont").configure(family=MONO_FONT, size=10)
    except tk.TclError:
        pass
    root.configure(bg=P["bg"])
    s = ttk.Style(root)
    s.theme_use("clam")
    bg, sf, s2, rs, bd = P["bg"], P["surface"], P["surface2"], P["raised"], P["border"]
    tx, mu, ac = P["text"], P["muted"], P["accent"]
    s.configure(".", background=bg, foreground=tx, fieldbackground=s2, bordercolor=bd, lightcolor=bd,
                darkcolor=bd, troughcolor=s2, focuscolor=bg, selectbackground=P["sel"],
                selectforeground=tx, insertcolor=tx, font=F(10))
    s.map(".", foreground=[("disabled", P["faint"])])

    # --- frame & label
    s.configure("TFrame", background=bg)
    for name, col in (("Side", P["side"]), ("Card", sf), ("Surface2", s2), ("Foot", P["side"])):
        s.configure(f"{name}.TFrame", background=col)
        s.configure(f"{name}.TLabel", background=col, foreground=tx)
        s.configure(f"{name}Muted.TLabel", background=col, foreground=mu, font=F(9))
    s.configure("TLabel", background=bg, foreground=tx)
    s.configure("Title.TLabel", font=F(19, True))
    s.configure("H2.TLabel", font=F(11, True))
    s.configure("Muted.TLabel", foreground=mu)
    s.configure("Cap.TLabel", background=P["side"], foreground=P["faint"], font=F(8, True))
    s.configure("CardCap.TLabel", background=sf, foreground=mu, font=F(8, True))
    s.configure("StatNum.TLabel", background=sf, foreground=tx, font=F(24, True))
    s.configure("Clock.TLabel", font=F(20, True, mono=True))
    s.configure("TSeparator", background=bd)
    s.configure("TLabelframe", background=bg, bordercolor=bd, relief="solid", borderwidth=1)
    s.configure("TLabelframe.Label", background=bg, foreground=mu, font=F(9, True))

    # --- tombol
    pad = (14, 7)
    s.configure("TButton", background=s2, foreground=tx, bordercolor=bd, lightcolor=s2, darkcolor=s2,
                padding=pad, relief="flat", borderwidth=1, anchor="center", width=0)
    s.map("TButton", background=[("disabled", sf), ("pressed", P["border"]), ("active", rs)],
          bordercolor=[("focus", ac), ("active", P["faint"])],
          lightcolor=[("active", rs), ("pressed", P["border"])], darkcolor=[("active", rs), ("pressed", P["border"])],
          foreground=[("disabled", P["faint"])])

    def btn(name, base, hover, down, fg, border=None, **kw):
        s.configure(name, background=base, foreground=fg, bordercolor=border or base, lightcolor=base,
                    darkcolor=base, padding=kw.pop("padding", pad), **kw)
        s.map(name, background=[("disabled", sf), ("pressed", down), ("active", hover)],
              bordercolor=[("disabled", sf), ("pressed", down), ("active", hover)],
              lightcolor=[("pressed", down), ("active", hover)], darkcolor=[("pressed", down), ("active", hover)],
              foreground=[("disabled", P["faint"])])
    btn("Accent.TButton", ac, P["accent_hv"], P["accent_dn"], P["on_accent"], font=F(10, True))
    btn("Go.TButton", "#1f9d6e", "#25b07d", "#188259", "#ffffff", font=F(10, True), padding=(14, 9))
    btn("Stop.TButton", "#c2434f", "#d4505c", "#a53540", "#ffffff", font=F(10, True), padding=(14, 9))
    btn("Danger.TButton", s2, "#3a2229", "#4a2a33", P["danger"], border=bd)
    btn("Tool.TButton", bg, s2, rs, tx, padding=(11, 6))
    btn("ToolDanger.TButton", bg, "#3a2229", "#4a2a33", P["danger"], padding=(11, 6))
    btn("Nav.TButton", P["side"], s2, rs, "#c5cfdd", anchor="w", padding=(12, 3))
    btn("NavDanger.TButton", P["side"], "#3a2229", "#4a2a33", P["danger"], anchor="w", padding=(12, 3))
    btn("Mini.TButton", s2, rs, P["border"], mu, padding=(10, 3), font=F(9))

    # --- input
    for w in ("TEntry", "TCombobox", "TSpinbox"):
        s.configure(w, fieldbackground=s2, background=s2, foreground=tx, bordercolor=bd, lightcolor=bd,
                    darkcolor=bd, insertcolor=tx, padding=(8, 6), arrowcolor=mu, arrowsize=14,
                    selectbackground=P["sel"], selectforeground=tx)
        s.map(w, bordercolor=[("focus", ac), ("hover", P["faint"])],
              lightcolor=[("focus", ac)], darkcolor=[("focus", ac)],
              fieldbackground=[("readonly", s2), ("disabled", sf)],
              foreground=[("disabled", P["faint"]), ("readonly", tx)],
              selectbackground=[("readonly", s2), ("!focus", s2)], selectforeground=[("readonly", tx)],
              arrowcolor=[("disabled", P["faint"]), ("active", tx)])
    s.configure("TSpinbox", arrowsize=12)
    root.option_add("*TCombobox*Listbox.background", s2)
    root.option_add("*TCombobox*Listbox.foreground", tx)
    root.option_add("*TCombobox*Listbox.selectBackground", ac)
    root.option_add("*TCombobox*Listbox.selectForeground", "#ffffff")
    root.option_add("*TCombobox*Listbox.font", F(10))
    root.option_add("*TCombobox*Listbox.borderWidth", 0)

    # --- check / radio
    for w in ("TCheckbutton", "TRadiobutton"):
        s.configure(w, background=bg, foreground=tx, indicatorbackground=s2, indicatorforeground="#ffffff",
                    upperbordercolor=P["faint"], lowerbordercolor=P["faint"], indicatormargin=(0, 0, 6, 0),
                    padding=(2, 3))
        s.map(w, background=[("active", bg)], indicatorbackground=[("selected", ac), ("pressed", rs)],
              upperbordercolor=[("selected", ac)], lowerbordercolor=[("selected", ac)],
              foreground=[("disabled", P["faint"])])

    s.configure("Side.TCheckbutton", background=P["side"], foreground="#c5cfdd", indicatorbackground=s2,
                indicatorforeground="#ffffff", upperbordercolor=P["faint"], lowerbordercolor=P["faint"],
                indicatormargin=(0, 0, 6, 0), padding=(2, 4))
    s.map("Side.TCheckbutton", background=[("active", P["side"])], foreground=[("selected", tx), ("active", tx)],
          indicatorbackground=[("selected", P["ok"]), ("pressed", rs)],
          upperbordercolor=[("selected", P["ok"])], lowerbordercolor=[("selected", P["ok"])])

    # --- notebook
    s.configure("TNotebook", background=bg, borderwidth=0, tabmargins=(0, 0, 0, 0))
    s.configure("TNotebook.Tab", background=bg, foreground=mu, padding=(18, 9), borderwidth=0,
                lightcolor=bg, darkcolor=bg, bordercolor=bg, font=F(10, True))
    s.map("TNotebook.Tab", background=[("selected", sf), ("active", s2)],
          foreground=[("selected", tx), ("active", tx)],
          lightcolor=[("selected", sf)], darkcolor=[("selected", sf)], bordercolor=[("selected", sf)])

    # --- treeview
    s.configure("Treeview", background=sf, fieldbackground=sf, foreground=tx, rowheight=36, borderwidth=0,
                bordercolor=sf, lightcolor=sf, darkcolor=sf, font=F(10))
    s.map("Treeview", background=[("selected", P["sel"])], foreground=[("selected", "#ffffff")])
    s.configure("Treeview.Heading", background=s2, foreground=mu, relief="flat", padding=(10, 9),
                font=F(9, True), borderwidth=0, bordercolor=s2, lightcolor=s2, darkcolor=s2)
    s.map("Treeview.Heading", background=[("active", rs)], foreground=[("active", tx)])
    s.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])

    # --- scrollbar tipis tanpa panah
    for o, n in (("vertical", "Vertical"), ("horizontal", "Horizontal")):
        s.layout(f"{n}.TScrollbar", [(f"{n}.Scrollbar.trough", {"sticky": "nswe", "children": [
            (f"{n}.Scrollbar.thumb", {"expand": "1", "sticky": "nswe"})]})])
    s.configure("TScrollbar", background=rs, troughcolor=bg, bordercolor=bg, lightcolor=rs, darkcolor=rs,
                gripcount=0, relief="flat", borderwidth=0, width=11)
    s.map("TScrollbar", background=[("pressed", P["faint"]), ("active", P["faint"])],
          lightcolor=[("pressed", P["faint"]), ("active", P["faint"])],
          darkcolor=[("pressed", P["faint"]), ("active", P["faint"])])
    s.configure("Card.Vertical.TScrollbar", troughcolor=sf, bordercolor=sf)

    # --- progress (meter CPU / RAM)
    for name, col in (("Meter", ac), ("MeterWarn", P["warn"]), ("MeterHot", P["danger"])):
        s.configure(f"{name}.Horizontal.TProgressbar", background=col, troughcolor=s2, bordercolor=P["side"],
                    lightcolor=col, darkcolor=col, thickness=5)
    s.configure("TPanedwindow", background=bg)
    s.configure("Sash", sashthickness=8, gripcount=0, background=bg, bordercolor=bg, lightcolor=bg, darkcolor=bg)

    # --- widget tk klasik
    o = root.option_add
    o("*Toplevel.background", bg)
    o("*Text.background", s2)
    o("*Text.foreground", tx)
    o("*Text.insertBackground", tx)
    o("*Text.selectBackground", P["sel"])
    o("*Text.selectForeground", "#ffffff")
    o("*Text.relief", "flat")
    o("*Text.borderWidth", 0)
    o("*Text.highlightThickness", 1)
    o("*Text.highlightBackground", bd)
    o("*Text.highlightColor", ac)
    o("*Text.padX", 8)
    o("*Text.padY", 6)
    o("*Text.font", F(10))
    o("*Listbox.background", s2)
    o("*Listbox.foreground", tx)
    o("*Listbox.selectBackground", ac)
    o("*Listbox.selectForeground", "#ffffff")
    o("*Listbox.relief", "flat")
    o("*Listbox.highlightThickness", 1)
    o("*Listbox.highlightBackground", bd)
    o("*Menu.background", s2)
    o("*Menu.foreground", tx)
    o("*Menu.activeBackground", ac)
    o("*Menu.activeForeground", "#ffffff")
    o("*Menu.disabledForeground", P["faint"])
    o("*Menu.relief", "flat")
    o("*Menu.borderWidth", 1)
    o("*Menu.font", F(10))
    # roda mouse untuk ScrollFrame (satu handler global)
    root.bind_all("<MouseWheel>", _wheel, add="+")
    root.bind_all("<Button-4>", _wheel, add="+")
    root.bind_all("<Button-5>", _wheel, add="+")


class ScrolledText(tk.Text):
    """Pengganti tkinter.scrolledtext.ScrolledText: sama API-nya, tapi scrollbar ttk bertema."""

    def __init__(self, master=None, **kw):
        self.frame = ttk.Frame(master)
        self.vbar = ttk.Scrollbar(self.frame, orient="vertical")
        self.vbar.pack(side="right", fill="y", padx=(2, 0))
        kw["yscrollcommand"] = self._yset
        tk.Text.__init__(self, self.frame, **kw)
        tk.Text.pack(self, side="left", fill="both", expand=True)
        self.vbar["command"] = self.yview
        self._bar_on = True
        methods = (vars(tk.Pack).keys() | vars(tk.Grid).keys() | vars(tk.Place).keys()).difference(vars(tk.Text).keys())
        for m in methods:
            if m[0] != "_" and m not in ("config", "configure"):
                setattr(self, m, getattr(self.frame, m))

    def _yset(self, lo, hi):
        """Scrollbar hanya tampil kalau isi melebihi tinggi kotak."""
        need = not (float(lo) <= 0.0 and float(hi) >= 1.0)
        if need != self._bar_on:
            self._bar_on = need
            if need:
                self.tk.call("pack", "configure", self.vbar._w, "-side", "right", "-fill", "y", "-padx", (2, 0), "-before", self._w)
            else:
                self.vbar.pack_forget()
        self.vbar.set(lo, hi)

    def __str__(self):
        return str(self.frame)


_SCROLLERS = []


def _wheel(e):
    """Roda mouse menggulir ScrollFrame di bawah pointer (kecuali pointer ada di kotak teks/daftar)."""
    try:
        w = e.widget.winfo_containing(e.x_root, e.y_root)
    except Exception:
        return
    if w is None or w.winfo_class() in ("Text", "Listbox", "Treeview", "TCombobox", "TSpinbox"):
        return
    for sc in list(_SCROLLERS):
        try:
            if not sc.winfo_exists():
                _SCROLLERS.remove(sc)
                continue
            p = w
            while p is not None and p is not sc:
                p = p.master
            if p is sc:
                n = -1 if (getattr(e, "num", 0) == 4 or getattr(e, "delta", 0) > 0) else 1
                sc.canvas.yview_scroll(n * 2, "units")
                return
        except Exception:
            pass


class ScrollFrame(ttk.Frame):
    """Area gulir vertikal: letakkan isi di .body. Dipakai agar dialog panjang tidak melebihi layar."""

    def __init__(self, parent, bg=None, pad=(20, 16), body_style="TFrame"):
        super().__init__(parent, style=body_style)
        self.canvas = tk.Canvas(self, highlightthickness=0, bd=0, bg=bg or P["bg"])
        self.vbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vbar.set)
        self.vbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.body = ttk.Frame(self.canvas, padding=pad, style=body_style)
        self._win = self.canvas.create_window((0, 0), window=self.body, anchor="nw")
        self.body.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self._win, width=e.width))
        _SCROLLERS.append(self)


def center_window(win):
    try:
        win.update_idletasks()
        par = win.master.winfo_toplevel() if win.master else None
        w, h = win.winfo_width(), win.winfo_height()
        if w < 50:
            w, h = win.winfo_reqwidth(), win.winfo_reqheight()
        if par is not None and par.winfo_viewable():
            x = par.winfo_rootx() + (par.winfo_width() - w) // 2
            y = par.winfo_rooty() + (par.winfo_height() - h) // 2
        else:
            x, y = (win.winfo_screenwidth() - w) // 2, (win.winfo_screenheight() - h) // 3
        x = max(0, min(x, win.winfo_screenwidth() - w - 10))
        y = max(0, min(y, win.winfo_screenheight() - h - 60))
        win.geometry(f"+{x}+{y}")
    except Exception:
        pass


def fit_dialog(win, min_w=0, scroll=None, footer=None):
    """Ukuran dialog = isi, tapi dibatasi layar (sisakan ruang taskbar), lalu ditengahkan di jendela induk."""
    try:
        win.update_idletasks()
        sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
        if scroll is not None:
            w = scroll.body.winfo_reqwidth() + 28
            h = scroll.body.winfo_reqheight() + (footer.winfo_reqheight() if footer is not None else 0) + 4
        else:
            w, h = win.winfo_reqwidth(), win.winfo_reqheight()
        w = max(w, min_w)
        w, h = min(w, sw - 60), min(h, sh - 110)
        win.geometry(f"{w}x{h}")
        win.minsize(min(w, 520), min(h, 360))
        center_window(win)
    except Exception:
        pass


class StatCard(tk.Frame):
    """Kartu angka ringkas (Live sekarang, Menunggu, dst)."""

    def __init__(self, parent, caption, color):
        super().__init__(parent, bg=P["surface"], highlightthickness=1, highlightbackground=P["border"])
        tk.Frame(self, bg=color, width=4).pack(side="left", fill="y")
        box = ttk.Frame(self, style="Card.TFrame", padding=(14, 10, 14, 10))
        box.pack(side="left", fill="both", expand=True)
        ttk.Label(box, text=caption, style="CardCap.TLabel").pack(anchor="w")
        self.num = ttk.Label(box, text="0", style="StatNum.TLabel", foreground=color)
        self.num.pack(anchor="w", pady=(2, 0))
        self.sub = ttk.Label(box, text="", style="CardMuted.TLabel")
        self.sub.pack(anchor="w")

    def set(self, value, sub=""):
        self.num.config(text=str(value))
        self.sub.config(text=sub)


HARI_ID = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN_ID = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def date_id(d):
    return f"{HARI_ID[d.weekday()]}, {d.day} {BULAN_ID[d.month - 1]} {d.year}"

APP_NAME = "LiveStreamer 1.0.30.1"
BASE_DIR = os.path.dirname(os.path.abspath(sys.argv[0]))
# Hasil build PyInstaller (--add-data / --add-binary) ada di sys._MEIPASS (folder _internal);
# data pengguna (sessions.json, tokens, cache, dst) tetap di samping exe.
RES_DIR = getattr(sys, "_MEIPASS", BASE_DIR)


def _res_path(name):
    """Cari file bawaan aplikasi: folder exe dulu, lalu folder resource PyInstaller."""
    for d in (BASE_DIR, RES_DIR):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    return os.path.join(BASE_DIR, name)


DATA_FILE = os.path.join(BASE_DIR, "sessions.json")
CONF_FILE = os.path.join(BASE_DIR, "config.json")
TOKEN_DIR = os.path.join(BASE_DIR, "tokens")
SECRETS_DIR = os.path.join(BASE_DIR, "secrets")
BACKUP_DIR = os.path.join(BASE_DIR, "backup")
CACHE_DIR = os.path.join(BASE_DIR, "cache")
ICON_FILE = _res_path("plive.ico")
os.makedirs(TOKEN_DIR, exist_ok=True)
os.makedirs(SECRETS_DIR, exist_ok=True)
def _conf_drive_direct():
    try:
        return bool(json.load(open(CONF_FILE, encoding="utf-8")).get("drive_direct", True))
    except Exception:
        return True


def _conf_flag(key):
    try:
        return bool(json.load(open(CONF_FILE, encoding="utf-8")).get(key, True))
    except Exception:
        return True


DRIVE_PUBLIC = _conf_flag("drive_public")  # True = Drive dibaca lewat link publik, tanpa login Drive
DRIVE_DIRECT = _conf_drive_direct()  # True = video Drive di-stream langsung (tanpa unduh)
CACHE_MAX_GB = 30  # cache Drive otomatis dipangkas (file terlama dulu) bila melebihi ini

os.environ["OAUTHLIB_RELAX_TOKEN_SCOPE"] = "1"
SCOPES = ["https://www.googleapis.com/auth/youtube",
          "https://www.googleapis.com/auth/drive.readonly"]
ALL_CH = "Semua channel"   # nilai filter channel di tabel utama = tampilkan semua
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
CATEGORIES = {
    "Film & Animasi": "1", "Otomotif": "2", "Musik": "10", "Hewan": "15",
    "Olahraga": "17", "Gaming": "20", "Orang & Blog": "22", "Komedi": "23",
    "Hiburan": "24", "Howto & Gaya": "26", "Edukasi": "27", "Sains & Teknologi": "28",
}
VIDEO_EXT = (".mp4", ".mkv", ".mov", ".flv", ".ts")
IMG_EXT = (".png", ".jpg", ".jpeg")
MEDIA_MODES = ["File", "RandomFromFolder", "GDriveFile", "GDriveFolder"]
FOLLOW = "(ikut sesi)"   # pilihan 'ikuti sesi' di tab Konten Live (Mode Acak Harian)
LANGS = [
    ("Afrikaans", "af"), ("Albanian", "sq"), ("Amharic", "am"), ("Arabic", "ar"), ("Armenian", "hy"),
    ("Azerbaijani", "az"), ("Basque", "eu"), ("Belarusian", "be"), ("Bengali", "bn"), ("Bulgarian", "bg"),
    ("Catalan", "ca"), ("Chinese", "zh"), ("Croatian", "hr"), ("Czech", "cs"), ("Danish", "da"),
    ("Dutch", "nl"), ("English", "en"), ("Estonian", "et"), ("Finnish", "fi"), ("French", "fr"),
    ("Galician", "gl"), ("Georgian", "ka"), ("German", "de"), ("Greek", "el"), ("Gujarati", "gu"),
    ("Hebrew", "he"), ("Hindi", "hi"), ("Hungarian", "hu"), ("Icelandic", "is"), ("Indonesian", "id"),
    ("Irish", "ga"), ("Italian", "it"), ("Japanese", "ja"), ("Kannada", "kn"), ("Kazakh", "kk"),
    ("Khmer", "km"), ("Korean", "ko"), ("Latvian", "lv"), ("Lithuanian", "lt"), ("Macedonian", "mk"),
    ("Malay", "ms"), ("Malayalam", "ml"), ("Maltese", "mt"), ("Marathi", "mr"), ("Mongolian", "mn"),
    ("Nepali", "ne"), ("Norwegian", "no"), ("Persian", "fa"), ("Polish", "pl"), ("Portuguese", "pt"),
    ("Romanian", "ro"), ("Russian", "ru"), ("Serbian", "sr"), ("Slovak", "sk"), ("Slovenian", "sl"),
    ("Spanish", "es"), ("Swahili", "sw"), ("Swedish", "sv"), ("Tamil", "ta"), ("Telugu", "te"),
    ("Thai", "th"), ("Turkish", "tr"), ("Ukrainian", "uk"), ("Urdu", "ur"), ("Uzbek", "uz"),
    ("Vietnamese", "vi"), ("Welsh", "cy"),
]
LANG_LABEL = {c: f"{n} ({c})" for n, c in LANGS}
LANG_POPULAR = ["en", "es", "pt", "fr", "de", "ru", "ja", "ko", "ar", "hi", "id", "tr", "it", "vi", "th", "zh"]
LANG_RPM = ["en", "de", "no", "sv", "da", "nl", "fi", "fr", "ja", "ko", "it", "es"]
YT_LANG_ALIAS = {"zh": ["zh-CN", "zh-Hans", "zh-TW"], "he": ["iw"], "id": ["id", "in"]}   # kode lain di YouTube
GTX_LANG = {"zh": "zh-CN"}   # kode Google Translate yang berbeda
CONF = {}  # diisi App (sama dengan App.conf) supaya thread runner bisa baca pengaturan channel

log_q = queue.Queue()
ui_q = queue.Queue()


def log(msg, sid=None):
    ts = dt.datetime.now().strftime("%H:%M:%S")
    prefix = f"[{sid[:6]}] " if sid else ""
    log_q.put(f"[{ts}] {prefix}{msg}")


# ----------------------------------------------------------------- spintax
_SPIN_RE = re.compile(r"\{([^{}]*)\}")


def spin(text):
    """Spintax: {a|b|c}, bisa bersarang {a|{b|c}}. Kurung tanpa '|' dibiarkan apa adanya."""
    if not text:
        return text
    OPEN, CLOSE = "\x00", "\x01"
    while True:
        m = _SPIN_RE.search(text)
        if not m:
            break
        body = m.group(1)
        rep = random.choice(body.split("|")) if "|" in body else OPEN + body + CLOSE
        text = text[:m.start()] + rep + text[m.end():]
    return text.replace(OPEN, "{").replace(CLOSE, "}")


# ----------------------------------------------------------------- keyboard
def install_edit_keys(root):
    """Ctrl+A/C/V/X/Z/Y, Delete, klik kanan di semua kolom; tetap jalan di layout non-Latin."""
    classes = ("Entry", "TEntry", "TCombobox", "Spinbox", "TSpinbox", "Text")

    def select_all(e):
        w = e.widget
        try:
            if w.winfo_class() == "Text":
                w.tag_add("sel", "1.0", "end-1c")
                w.mark_set("insert", "end-1c")
            else:
                w.select_range(0, "end")
                w.icursor("end")
        except tk.TclError:
            pass
        return "break"

    def layout_fix(e):
        # Layout non-Latin (mis. Rusia/Arab): keysym bukan a/c/v/x, jadi pakai keycode Windows.
        if os.name != "nt" or e.keysym.lower() in ("a", "c", "v", "x", "z", "y"):
            return None
        if e.keycode == 65:
            return select_all(e)
        ev = {67: "<<Copy>>", 86: "<<Paste>>", 88: "<<Cut>>", 90: "<<Undo>>", 89: "<<Redo>>"}.get(e.keycode)
        if ev:
            e.widget.event_generate(ev)
            return "break"
        return None

    def popup(e):
        w = e.widget
        w.focus_set()
        try:
            ro = str(w.cget("state")) in ("readonly", "disabled")
        except tk.TclError:
            ro = False
        st = "disabled" if ro else "normal"
        m = tk.Menu(w, tearoff=0)
        m.add_command(label="Potong (Ctrl+X)", state=st, command=lambda: w.event_generate("<<Cut>>"))
        m.add_command(label="Salin (Ctrl+C)", command=lambda: w.event_generate("<<Copy>>"))
        m.add_command(label="Tempel (Ctrl+V)", state=st, command=lambda: w.event_generate("<<Paste>>"))

        def delete():
            try:
                w.delete("sel.first", "sel.last")
            except tk.TclError:
                pass
        m.add_command(label="Hapus (Delete)", state=st, command=delete)
        m.add_separator()
        m.add_command(label="Pilih Semua (Ctrl+A)",
                      command=lambda: select_all(type("E", (), {"widget": w})()))
        try:
            m.tk_popup(e.x_root, e.y_root)
        finally:
            m.grab_release()

    for cls in classes:
        root.bind_class(cls, "<Control-a>", select_all)
        root.bind_class(cls, "<Control-A>", select_all)
        root.bind_class(cls, "<Control-Key>", layout_fix)
        root.bind_class(cls, "<Button-3>", popup)


# ----------------------------------------------------------------- helpers
def find_ffmpeg():
    local = _res_path("ffmpeg.exe" if os.name == "nt" else "ffmpeg")
    if os.path.exists(local):
        return local
    return shutil.which("ffmpeg")


def probe_codecs(video):
    """Cek codec video/audio asli (tanpa mengubah file). None jika ffprobe tidak ada."""
    name = "ffprobe.exe" if os.name == "nt" else "ffprobe"
    probe = _res_path(name)
    if not os.path.exists(probe):
        probe = shutil.which("ffprobe")
    if not probe:
        return None
    try:
        out = subprocess.run(
            [probe, "-v", "error", "-show_entries", "stream=codec_type,codec_name",
             "-of", "json", video],
            capture_output=True, text=True, timeout=30,
            creationflags=0x08000000 if os.name == "nt" else 0).stdout
        return {s["codec_type"]: s["codec_name"] for s in json.loads(out)["streams"]}
    except Exception:
        return None


# ----------------------------------------------------------------- video vertikal (encode sekali, simpan di cache)
VERT_STYLES = [("", "Asli (tanpa encode)"), ("crop", "Vertikal 9:16 (diperbesar & dipotong, layar penuh)")]
# video horizontal diperbesar sampai layar 9:16 penuh, sisi kiri-kanan dipotong
VERT_FILTER = "[0:v:0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v]"
_VERT_LOCKS = {}                 # file sumber -> kunci, supaya 1 video tidak di-encode 2x bersamaan
_VERT_GUARD = threading.Lock()


def _probe_video(video):
    """(lebar, tinggi, codec, durasi detik) video pertama; nol / '' bila ffprobe tidak ada."""
    name = "ffprobe.exe" if os.name == "nt" else "ffprobe"
    probe = _res_path(name)
    if not os.path.exists(probe):
        probe = shutil.which("ffprobe")
    try:
        out = subprocess.run(
            [probe, "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height,codec_name:format=duration", "-of", "json", video],
            capture_output=True, text=True, timeout=30,
            creationflags=0x08000000 if os.name == "nt" else 0).stdout
        j = json.loads(out)
        st = j["streams"][0]
        return st.get("width", 0), st.get("height", 0), st.get("codec_name", ""), float(j["format"].get("duration") or 0)
    except Exception:
        return 0, 0, "", 0.0


def video_rotation(video):
    """Derajat rotasi dari metadata video (0 = tegak / ffprobe tidak ada)."""
    name = "ffprobe.exe" if os.name == "nt" else "ffprobe"
    probe = _res_path(name)
    if not os.path.exists(probe):
        probe = shutil.which("ffprobe")
    try:
        out = subprocess.run(
            [probe, "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream_side_data=rotation:stream_tags=rotate", "-of", "json", video],
            capture_output=True, text=True, timeout=30,
            creationflags=0x08000000 if os.name == "nt" else 0).stdout
        st = json.loads(out)["streams"][0]
        for d in st.get("side_data_list", []):
            if "rotation" in d:
                return int(float(d["rotation"])) % 360
        return int(float(st.get("tags", {}).get("rotate", 0))) % 360
    except Exception:
        return 0


def make_vertical(video, style, sid=None, stopped=None, background=False):
    """Path video vertikal 1080x1920 untuk `video`. Bila belum ada di cache: encode dulu (sekali saja)."""
    ffmpeg = find_ffmpeg()
    if not ffmpeg:
        raise RuntimeError("ffmpeg tidak ditemukan")
    # "rotate" = hanya ditegakkan (ukuran tetap); selain itu (termasuk pilihan lama) = potong penuh 9:16
    style = "rotate" if style == "rotate" else "crop"
    is_url = video.startswith("http://")
    ident = _CACHE_OF_URL.get(video, video) if is_url else os.path.abspath(video)
    name = urllib.parse.unquote(os.path.basename(video))
    in_cache = os.path.dirname(ident) == os.path.abspath(CACHE_DIR)
    if in_cache and not is_url:
        name = re.sub(r"^[A-Za-z0-9_-]{28,}?_", "", name)      # buang ID Drive di depan nama file cache
    stem = ("tegakdari" if style == "rotate" else "vertikaldari") + os.path.splitext(name)[0]
    w, h, codec, dur = _probe_video(video)
    if style == "crop" and h > w > 0 and codec == "h264" and not video_rotation(video):
        log("Video sudah vertikal, dipakai apa adanya (tanpa encode)", sid)
        return video

    with _VERT_GUARD:
        lock = _VERT_LOCKS.setdefault((ident, style), threading.Lock())
    while not lock.acquire(timeout=1):
        if stopped and stopped():
            raise RuntimeError("Dibatalkan")
    try:
        os.makedirs(CACHE_DIR, exist_ok=True)
        size = mtime = None
        if os.path.isfile(ident):
            size = os.path.getsize(ident)
            mtime = None if in_cache else int(os.path.getmtime(ident))   # mtime file cache berubah tiap dipakai
        want = {"src": ident, "style": style, "size": size, "mtime": mtime}
        tag = hashlib.md5(f"{ident}|{style}".encode("utf-8")).hexdigest()[:6]
        out = None
        for cand in (stem, f"{stem}_{tag}"):          # nama sama dari folder lain -> diberi akhiran
            p = os.path.join(CACHE_DIR, cand + ".mp4")
            try:
                meta = json.load(open(p + ".json", encoding="utf-8"))
            except Exception:
                meta = None
            if os.path.isfile(p) and meta and meta["src"] == ident and meta["style"] == style \
                    and (size is None or meta.get("size") in (None, size)) \
                    and (mtime is None or meta.get("mtime") in (None, mtime)):
                os.utime(p, None)
                return p
            mine = not meta or meta.get("src") == ident      # hasil gaya lama boleh ditimpa
            if not os.path.isfile(p) or (mine and p not in IN_USE):
                out = p
                break
        if not out:
            raise RuntimeError("File vertikal lama sedang dipakai live lain, coba lagi setelah live itu selesai")

        prune_cache(size or 0)
        part = out[:-4] + ".part.mp4"
        cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-nostats", "-progress", "pipe:1", "-y",
               "-i", video, "-filter_complex",
               VERT_FILTER if style == "crop" else "[0:v:0]scale=trunc(iw/2)*2:trunc(ih/2)*2[v]",
               "-map", "[v]", "-map", "0:a:0?",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "6000k", "-bufsize", "12000k",
               "-pix_fmt", "yuv420p", "-force_key_frames", "expr:gte(t,n_forced*2)",
               "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-movflags", "+faststart", part]
        flags = 0
        if os.name == "nt":
            flags = 0x08000000 | (0x00004000 if background else 0)   # tanpa jendela; latar = prioritas rendah
        log(f"Video vertikal: encode {name} -> {os.path.basename(out)} (sekali saja, bisa beberapa menit)", sid)
        proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                errors="replace", creationflags=flags)
        errs, last = [], 0
        for line in proc.stdout:
            line = line.strip()
            if stopped and stopped():
                proc.terminate()
                break
            m = re.match(r"out_time_us=(\d+)", line)
            if m and dur:
                pct = min(100, int(int(m.group(1)) / 1e6 / dur * 100))
                if pct >= last + 20:
                    last = pct - pct % 20
                    log(f"Video vertikal: {name} {last}%", sid)
            elif line and not re.match(r"^\w+=", line):
                errs = (errs + [line])[-3:]
        code = proc.wait()
        if code or (stopped and stopped()):
            try:
                os.remove(part)
            except OSError:
                pass
            if stopped and stopped():
                raise RuntimeError("Dibatalkan")
            raise RuntimeError("Encode video vertikal gagal: " + (" | ".join(errs) or f"kode {code}"))
        os.replace(part, out)
        with open(out + ".json", "w", encoding="utf-8") as fh:
            json.dump(want, fh)
        log(f"Video vertikal siap: {os.path.basename(out)}", sid)
        return out
    finally:
        lock.release()


VERT_QUEUE = queue.Queue()       # (video, gaya) yang di-encode di latar, satu per satu
_VERT_SEEN = set()


def vertical_worker():
    while True:
        video, style = VERT_QUEUE.get()
        try:
            make_vertical(video, style, background=True)
        except Exception as e:
            log(f"Video vertikal (latar) gagal untuk {os.path.basename(video)}: {e}")


BAG_FILE = os.path.join(BASE_DIR, "bags.json")
_BAG_LOCK = threading.Lock()
_BAGS = None


def _bags_load():
    global _BAGS
    if _BAGS is None:
        try:
            _BAGS = json.load(open(BAG_FILE, encoding="utf-8"))
        except Exception:
            _BAGS = {}
    return _BAGS


def _bags_save():
    try:
        tmp = BAG_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(_BAGS, fh)
        os.replace(tmp, BAG_FILE)
    except Exception:
        pass


def bag_pick(name, items, ok=None, consume=True):
    """Shuffle-bag: ambil 1 item acak TANPA pengulangan sampai semua item terpakai, lalu kocok ulang.
    ok(item) -> False berarti item tidak boleh dipilih sekarang (mis. key sedang dipakai); item itu dilewati
    dan tetap tersisa di kantong. Return None bila tidak ada yang boleh."""
    items = list(items)
    if not items:
        return None
    with _BAG_LOCK:
        bags = _bags_load()
        rest = [i for i in bags.get(name, []) if i in items]
        known = bags.get(name + "#all")
        if known is not None and rest:
            for i in items:                  # file baru di folder langsung ikut putaran ini
                if i not in known:
                    rest.insert(random.randint(0, len(rest)), i)
                    bags[name] = rest
        bags[name + "#all"] = items
        for attempt in (0, 1):
            for i in rest:
                if ok is None or ok(i):
                    if consume:
                        rest.remove(i)
                        bags[name] = rest
                        bags[name + "#last"] = i      # putaran baru tidak diawali file yang barusan dipakai
                        _bags_save()
                    return i
            if attempt == 0:
                last = bags.get(name + "#last")
                rest = items[:]
                random.shuffle(rest)
                if len(rest) > 1 and rest[0] == last:
                    rest.append(rest.pop(0))
        return None


def bag_consume(name, item):
    """Tandai item sudah terpakai (dipakai saat pilihan pertama ditolak lalu diganti yang lain)."""
    with _BAG_LOCK:
        bags = _bags_load()
        if item in bags.get(name, []):
            bags[name].remove(item)
            _bags_save()


def bag_mark_last(name, item):
    with _BAG_LOCK:
        _bags_load()[name + "#last"] = item


def local_files(src, exts):
    if not os.path.isdir(src):
        return []
    return [os.path.join(src, f) for f in sorted(os.listdir(src)) if f.lower().endswith(exts)]


def local_bag(src, exts):
    return "L|" + os.path.abspath(src) + "|" + ",".join(exts[:2])


def pick_file(mode, src, exts, bag=False, pick=None):
    if mode.startswith("File"):
        return src if os.path.isfile(src) else None
    if pick and os.path.isfile(pick):
        return pick                      # sudah dijatah di rencana acak jadwal
    files = local_files(src, exts)
    if not files:
        return None
    if bag:
        got = bag_pick(local_bag(src, exts), files)
        if got:
            return got
    return random.choice(files)


def pick_title(s):
    """Judul = teks (boleh beberapa baris, tiap baris bisa spintax). Satu baris dipilih acak."""
    if s.get("_title"):  # judul yang sudah digenerate untuk slot jam ini
        return s["_title"]
    if s.get("title_mode") == "RandomFromFile":  # kompatibilitas sesi lama
        try:
            with open(s["title_src"], encoding="utf-8-sig") as f:
                text = f.read()
        except Exception as e:
            log(f"Gagal baca file judul: {e}", s.get("id"))
            text = ""
    else:
        text = s.get("title_src", "")
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    t = random.choice(lines) if lines else "Live Stream"
    return spin(t).strip()[:100] or "Live Stream"


def build_tags(text):
    tags, total = [], 0
    for t in spin(text).replace("\n", ",").split(","):
        t = t.strip()
        if t and total + len(t) + 1 <= 480:
            tags.append(t)
            total += len(t) + 1
    return tags[:30]


# ----------------------------------------------------------------- auto translate
_TR_CACHE = {}


def _chunk_text(text, n):
    """Pecah teks per baris menjadi potongan <= n karakter (untuk 1 request terjemahan)."""
    chunks, cur = [], ""
    for line in text.split("\n"):
        while len(line) > n:
            cut = max(line.rfind(" ", 0, n), n // 2)
            piece, line = line[:cut], line[cut:].lstrip()
            if cur:
                chunks.append(cur)
                cur = ""
            chunks.append(piece)
        if cur and len(cur) + len(line) + 1 > n:
            chunks.append(cur)
            cur = line
        else:
            cur = f"{cur}\n{line}" if cur else line
    if cur:
        chunks.append(cur)
    return chunks


def _gtx(text, tl, sl):
    q = urllib.parse.urlencode({"client": "gtx", "sl": sl, "tl": tl, "dt": "t", "q": text})
    req = urllib.request.Request("https://translate.googleapis.com/translate_a/single?" + q,
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        data = json.loads(r.read().decode("utf-8"))
    return "".join(seg[0] for seg in data[0] if seg and seg[0])


def translate_text(text, tl, sl="auto"):
    """Terjemahkan teks (boleh banyak baris) ke bahasa tl lewat Google Translate. Error -> exception."""
    text = (text or "").strip()
    if not text:
        return ""
    tl = GTX_LANG.get(tl, tl)
    key = (text, tl, sl)
    if key in _TR_CACHE:
        return _TR_CACHE[key]
    out = []
    for chunk in _chunk_text(text, 1200):
        last = None
        for att in range(3):
            try:
                out.append(_gtx(chunk, tl, sl))
                break
            except Exception as e:
                last = e
                time.sleep(1.5 * (att + 1))
        else:
            raise last
    res = "\n".join(out).strip()
    _TR_CACHE[key] = res
    return res


def _cut_bytes(text, n):
    return text.encode("utf-8")[:n].decode("utf-8", "ignore")


# ----------------------------------------------------------------- judul/deskripsi per negara (manual)
# Cadangan kalau Google Translate error: blok manual per negara dipakai langsung (format sama dengan Live Abadi):
#   ### 🇺🇸 USA
#   ```text
#   {A|B} | {C|D}
#   ```
MANUAL_NAME_LANG = {"usa": "en","united states": "en","uk": "en-GB","united kingdom": "en-GB","canada": "en-CA","australia": "en-AU","new zealand": "en-NZ","ireland": "en-IE","india": "en","singapore": "en","philippines": "en","south africa": "en","russia": "ru","россия": "ru","germany": "de","deutschland": "de","france": "fr","spain": "es","italy": "it","portugal": "pt","brazil": "pt-BR","mexico": "es","netherlands": "nl","belgium": "nl","poland": "pl","ukraine": "uk","turkey": "tr","türkiye": "tr","japan": "ja","south korea": "ko","korea": "ko","china": "zh-CN","taiwan": "zh-TW","vietnam": "vi","thailand": "th","indonesia": "id","malaysia": "ms","arabic": "ar","saudi arabia": "ar","egypt": "ar","uae": "ar","hindi": "hi","filipino": "fil","tagalog": "fil","switzerland": "de","swiss": "de","sweden": "sv","norway": "no","denmark": "da","finland": "fi","czech republic": "cs","czechia": "cs","czech": "cs","greece": "el","romania": "ro","hungary": "hu","israel": "he","afrikaans": "af","amharic": "am","azerbaijani": "az","belarusian": "be","bulgarian": "bg","bengali": "bn","bosnian": "bs","catalan": "ca","estonian": "et","basque": "eu","persian": "fa","farsi": "fa","galician": "gl","gujarati": "gu","hebrew": "he","croatian": "hr","armenian": "hy","icelandic": "is","georgian": "ka","kazakh": "kk","khmer": "km","kannada": "kn","kyrgyz": "ky","lao": "lo","lithuanian": "lt","latvian": "lv","macedonian": "mk","malayalam": "ml","mongolian": "mn","marathi": "mr","burmese": "my","myanmar": "my","nepali": "ne","punjabi": "pa","serbian": "sr","sinhala": "si","slovak": "sk","slovenian": "sl","albanian": "sq","swahili": "sw","tamil": "ta","telugu": "te","urdu": "ur","uzbek": "uz","zulu": "zu","welsh": "cy","irish": "ga","mexican spanish": "es-MX","latin america": "es-419","canadian french": "fr-CA","hong kong": "zh-TW"}
MANUAL_FLAG_LANG = {"RU":"ru","US":"en","GB":"en-GB","CA":"en-CA","AU":"en-AU","NZ":"en-NZ","IE":"en-IE","IN":"hi","SG":"en","PH":"en","ZA":"en","DE":"de","FR":"fr","ES":"es","IT":"it","PT":"pt","BR":"pt-BR","MX":"es","JP":"ja","KR":"ko","CN":"zh-CN","TW":"zh-TW","ID":"id","MY":"ms","VN":"vi","TH":"th","TR":"tr","UA":"uk","PL":"pl","NL":"nl","SE":"sv","NO":"no","DK":"da","FI":"fi","SA":"ar","EG":"ar","AE":"ar","CH":"de","HK":"zh-TW"}

STUDIO_CODES = set("en en-GB id ms de fr fr-CA es es-MX es-419 pt pt-BR it nl ja ko zh-CN zh-TW zh-Hans zh-Hant ru vi th tr "
                   "pl uk ar hi fil cs da fi sv no af am az be bg bn bs ca el et eu fa gl gu he hr hu hy is ka kk km kn ky "
                   "lo lt lv mk ml mn mr my ne pa ro si sk sl sq sr sw ta te ur uz zu cy iw".split())
_LOC_FIX = {"en-us": "en", "en-au": "en", "en-ca": "en", "en-nz": "en", "en-ie": "en", "en-in": "en", "en-sg": "en",
            "en-ph": "en", "en-za": "en", "en-gb": "en-GB", "pt-pt": "pt", "pt-br": "pt-BR", "es-mx": "es-MX",
            "zh": "zh-CN", "zh-cn": "zh-CN", "zh-tw": "zh-TW", "fr-ca": "fr-CA", "iw": "he"}


def norm_loc_code(code):
    """en-AU/CA/NZ/IE digabung ke English, UK tetap en-GB (sama dengan Live Abadi)."""
    k = (code or "id").strip().replace("_", "-")
    low = k.lower()
    if low in _LOC_FIX:
        return _LOC_FIX[low]
    parts = low.split("-")
    return parts[0] + "-" + parts[1].upper() if len(parts) >= 2 else low


def _header_lang(header):
    h = re.sub(r"^\s*#+\s*", "", header or "").strip()
    m = re.match(r"^([\U0001F1E6-\U0001F1FF]{2})", h)
    if m:
        iso = "".join(chr(ord(c) - 0x1F1E6 + 65) for c in m.group(1))
        if iso in MANUAL_FLAG_LANG:
            return MANUAL_FLAG_LANG[iso]
    name = re.sub(r"^[\U0001F1E6-\U0001F1FF]{2}\s*", "", h).strip().lower()
    return MANUAL_NAME_LANG.get(name)


def parse_country_blocks(text):
    """'### 🇩🇪 Germany' + blok ``` -> [{'name','lang','text'}]. Header yang bahasanya tidak dikenal dilewati."""
    text = (text or "").strip()
    out = []
    if not text:
        return out
    for m in re.finditer(r"(?:^|\n)\s*(?:#{1,6}\s*)?([^\n`]+?)\s*\n\s*```[^\n]*\n([\s\S]*?)\n\s*```", text):
        header, body = m.group(1).strip(), m.group(2).strip()
        lang = _header_lang(header)
        if body and lang:
            name = re.sub(r"^[\U0001F1E6-\U0001F1FF]{2}\s*", "", re.sub(r"^\s*#+\s*", "", header)).strip()
            out.append({"name": name or lang, "lang": lang, "text": body})
    return out


def manual_localizations(man_t, man_d, supported, default):
    """Spin + pasangkan judul & deskripsi per negara. Return {kode_youtube: {title, description}}, daftar dilewati."""
    def yt_ok(code):
        return (code in supported) if supported else (code in STUDIO_CODES)

    tb, db = parse_country_blocks(man_t), parse_country_blocks(man_d)
    res, skipped = {}, []
    for blk in (tb or db):
        code = norm_loc_code(blk["lang"])
        if not yt_ok(code):
            alt = next((c for c in YT_LANG_ALIAS.get(code, []) if yt_ok(c)), None)
            code = alt
        if not code:
            skipped.append(blk["name"])
            continue
        if code == default or code in res:
            continue
        other = db if tb else tb
        pair = next((x for x in other if x["name"] == blk["name"]), None) or \
            next((x for x in other if norm_loc_code(x["lang"]) == norm_loc_code(blk["lang"])), None)
        t = spin(blk["text"]).strip() if tb else spin(pair["text"]).strip() if pair else ""
        d = (spin(pair["text"]).strip() if pair else "") if tb else spin(blk["text"]).strip()
        if not t:
            continue
        res[code] = {"title": t[:100], "description": _cut_bytes(d or t, 4900)}
    return res, skipped



def build_localizations(yt, title, desc, langs, src, sid=None, man_t="", man_d=""):
    """Terjemahkan judul & deskripsi ke daftar bahasa. Return (defaultLanguage, {kode_youtube: {title, description}}).
    Hanya bahasa yang dikenal YouTube (i18nLanguages) yang dipakai.
    Teks manual per negara (man_t / man_d) = cadangan: dipakai bila terjemahan otomatis gagal, dan untuk
    negara yang ditulis manual tetapi tidak dicentang di daftar bahasa."""
    supported = None
    try:
        items = yt.i18nLanguages().list(part="snippet", hl="en_US").execute().get("items", [])
        supported = {i["snippet"]["hl"] for i in items} or None
    except Exception as e:
        log(f"Auto translate: daftar bahasa YouTube tidak terbaca ({e}), lanjut tanpa filter", sid)

    def yt_code(code):
        return next((c for c in [code] + YT_LANG_ALIAS.get(code, []) if supported is None or c in supported), None)

    default = yt_code(src) or src
    targets, skipped = {}, []
    for code in langs:
        if code == src:
            continue
        yc = yt_code(code)
        if yc is None:
            skipped.append(code)
        elif yc != default:
            targets[yc] = code
    if skipped:
        log("Auto translate: bahasa tidak didukung YouTube, dilewati: " + ", ".join(skipped), sid)
    sl = GTX_LANG.get(src, src)

    manual, m_skip = {}, []
    if (man_t or "").strip() or (man_d or "").strip():
        manual, m_skip = manual_localizations(man_t, man_d, supported, default)
        log(f"Teks manual per negara: {len(manual)} bahasa terbaca"
            + (f" (dilewati: {', '.join(m_skip)})" if m_skip else ""), sid)

    def one(item):
        yc, code = item
        m = manual.get(yc) or {}
        t = d = ""
        if code:
            try:
                t = translate_text(title, code, sl)
                d = translate_text(desc, code, sl) if desc.strip() else ""
            except Exception as e:
                if m:
                    log(f"Auto translate {code} gagal ({str(e)[:80]}) -> pakai teks manual {yc}", sid)
                else:
                    log(f"Auto translate {code} gagal: {e}", sid)
        if not t:
            t = m.get("title", "")
        if not d:
            d = m.get("description", "")
        if not t:
            return yc, None
        return yc, {"title": t[:100], "description": _cut_bytes(d, 4900)}

    jobs = dict(targets)
    for yc in manual:
        jobs.setdefault(yc, None)      # negara manual yang tidak dicentang: pakai teks manual saja
    loc = {}
    with ThreadPoolExecutor(max_workers=5) as ex:
        for yc, v in ex.map(one, list(jobs.items())):
            if v:
                loc[yc] = v
    return default, loc


def tr_active(d):
    """Terjemahan aktif bila Auto Translate dicentang + ada bahasa, atau ada teks manual per negara."""
    return bool((d.get("tr_on") and d.get("tr_langs")) or (d.get("tr_title") or "").strip()
                or (d.get("tr_desc") or "").strip())


def new_session():
    return {
        "id": uuid.uuid4().hex, "channel": "", "api": "",
        "title_mode": "Manual", "title_src": "",
        "video_mode": "RandomFromFolder", "video_src": "",
        "thumb_mode": "RandomFromFolder", "thumb_src": "",
        "desc": "", "category": "Film & Animasi", "tags": "",
        "days": list(DAYS), "start": "12:00", "hours": 1, "minutes": 0,
        "nonstop": False, "privacy": "public", "last_run": "", "daily": False,
        "copies": 1, "tr_on": False, "tr_src": "id", "tr_langs": [], "tr_title": "", "tr_desc": "",
        "hours_max": 0, "minutes_max": 0, "end_early": 0, "end_early_min": 0,
        "min_ev": 0, "max_ev": 0, "shift": 0, "per_hour": 1, "jitter": 0,   # acak jadwal per sesi
        "vertical": "",                                   # "" asli, "crop" = vertikal 9:16
        "ext_on": False, "ext_minutes": 10, "ext_min_viewers": 2, "ext_rounds": 2,   # extend otomatis
        "trim_on": False, "trim_min": 10, "trim_max": 20,  # potong awal video: mulai di detik acak Min..Maks
        "trim_stop": True, "trim_exact": False,            # selesai saat video habis / tepat per detik (encode)
        "trim_full": False,                                # bagian depan dipindah ke belakang (durasi utuh)
    }


# ----------------------------------------------------------------- pengaturan channel
def to_int(v, default=0):
    try:
        return int(str(v).strip())
    except Exception:
        return default


def default_chan():
    return {
        "keys": "", "keys_auto": False, "keys_count": 5,
        "auto_on": bool(CONF.get("auto_on", True)),   # centang sidebar per channel = LIVE ABADI
        "sched_on": bool(CONF.get("auto_on", True)),  # tombol Aktifkan Jadwal = jadwal mingguan + acak harian
        "rounds": {"on": False, "min": 8, "max": 12},  # putaran live per hari (jadwal mingguan)
        "daily": {"on": False, "hours": "", "min_ev": 8, "max_ev": 10,
                  "shift": 5, "per_hour": 1, "jitter": 15,
                  # tab 'Konten Live' (kosong / "(ikut sesi)" = ikut sesi yang dicentang Ikut Mode Acak Harian)
                  "c_title": "", "c_desc": "", "c_video_mode": "RandomFromFolder", "c_video_src": "",
                  "c_thumb_mode": "RandomFromFolder", "c_thumb_src": "", "c_category": FOLLOW,
                  "c_tags": "", "c_privacy": FOLLOW, "c_dur_on": False, "c_hours": 1, "c_minutes": 0,
                  "c_nonstop": False, "c_copies": 0,
                  "c_hours_max": 0, "c_minutes_max": 0, "c_end_early_min": 0, "c_end_early": 0,
                  "c_trim_on": False, "c_trim_min": 10, "c_trim_max": 20, "c_trim_stop": True, "c_trim_exact": False, "c_trim_full": False,
                  "tr_on": False, "tr_src": "id", "tr_langs": [], "tr_title": "", "tr_desc": ""},
        "eternal": {"on": False, "title": "", "desc": "", "tr_on": False, "tr_src": "id", "tr_langs": [],
                    "tr_title": "", "tr_desc": "",
                    "video_mode": "GDriveFile", "video_src": "",
                    "thumb_mode": "GDriveFile", "thumb_src": "",
                    "category": "Musik", "tags": "", "privacy": "public",
                    "start": "", "days": list(DAYS)},
    }


def get_chan(api):
    """Pengaturan channel (per akun) + nilai default untuk field yang belum ada."""
    base = default_chan()
    saved = (CONF.get("chan") or {}).get(api) or {}
    for k, v in base.items():
        if isinstance(v, dict):
            v.update(saved.get(k) or {})
        elif k in saved:
            base[k] = saved[k]
    if "sched_on" not in saved:
        base["sched_on"] = base["auto_on"]      # data lama: jadwal ikut saklar lama
    return base


def chan_aid(api):
    return hashlib.md5((api or "").encode("utf-8")).hexdigest()[:8]


def chan_name(api):
    """Nama channel yang diisi user (label akun); kalau kosong pakai nama file client_secret."""
    label = ((CONF.get("names") or {}).get(api) or "").strip()
    return label or os.path.splitext(os.path.basename(api or ""))[0] or "-"


# ----------------------------------------------------------------- API YouTube per channel
QUOTA_DAILY = 10000   # kuota default YouTube Data API per project per hari (perkiraan)
QLOCK = threading.Lock()
_QSAVE = {"t": 0.0}
_YT_CREDS = {}


def pacific_now():
    """Waktu Pacific (kuota YouTube reset tiap tengah malam Pacific). Return (datetime, offset_jam)."""
    u = dt.datetime.now(dt.timezone.utc)

    def nth_sunday(y, m, n):
        d = dt.datetime(y, m, 1, tzinfo=dt.timezone.utc)
        return d + dt.timedelta(days=(6 - d.weekday()) % 7, weeks=n - 1)

    start = nth_sunday(u.year, 3, 2).replace(hour=10)
    end = nth_sunday(u.year, 11, 1).replace(hour=9)
    off = -7 if start <= u < end else -8
    return u + dt.timedelta(hours=off), off


def pt_day():
    return pacific_now()[0].strftime("%Y-%m-%d")


def reset_text():
    """Jam (waktu lokal) kuota harian di-reset."""
    p, off = pacific_now()
    nxt = (p + dt.timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    return (nxt - dt.timedelta(hours=off)).astimezone().strftime("%H:%M")


def _q(path):
    allq = CONF.setdefault("quota", {})
    q = allq.get(path)
    d = pt_day()
    if not q or q.get("day") != d:
        q = allq[path] = {"day": d, "used": 0, "full": False}
    return q


def _save_quiet(force=False):
    if not SAVE_CONF:
        return
    if force or time.time() - _QSAVE["t"] > 30:
        _QSAVE["t"] = time.time()
        try:
            SAVE_CONF()
        except Exception:
            pass


def quota_note(path, units):
    with QLOCK:
        _q(path)["used"] += units
    _save_quiet()


def quota_mark_full(path):
    with QLOCK:
        q = _q(path)
        newly = not q["full"]
        q["full"] = True
    if newly:
        _save_quiet(True)
    return newly


def quota_is_full(path):
    with QLOCK:
        return bool(_q(path)["full"])


def quota_clear(path):
    with QLOCK:
        _q(path)["full"] = False
    _save_quiet(True)


def pool(chan):
    """Daftar API (file client_secret) milik channel ini, urutan = prioritas."""
    lst = (CONF.get("apis") or {}).get(chan)
    return list(lst) if lst is not None else [chan]


def materialize_pool(chan):
    CONF.setdefault("apis", {})[chan] = pool(chan)
    return CONF["apis"][chan]


def api_label(path, chan=None):
    n = ((CONF.get("api_names") or {}).get(path) or "").strip()
    if n:
        return n
    if chan is None:
        chan = next((c for c, l in (CONF.get("apis") or {}).items() if path in l), path)
    lst = pool(chan)
    return f"API {lst.index(path) + 1}" if path in lst else os.path.basename(path)


def secret_cid(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            d = json.load(f)
        return (d.get("installed") or d.get("web") or {}).get("client_id", "")
    except Exception:
        return ""


def pick_api(chan, exclude=()):
    """API pertama (urut prioritas) yang sudah login dan kuotanya belum penuh."""
    for p in pool(chan):
        if p in exclude or quota_is_full(p):
            continue
        if token_state(p).startswith("sudah login"):
            return p
    return None


def first_cred(chan):
    return pick_api(chan) or (pool(chan) or [chan])[0]


def explain_pool(chan):
    lst = pool(chan)
    if not lst:
        return "Channel ini belum punya API. Klik 'API YouTube...' lalu Tambah API."
    parts = []
    for p in lst:
        if quota_is_full(p):
            parts.append(f"{api_label(p, chan)}: kuota habis")
        else:
            parts.append(f"{api_label(p, chan)}: {token_state(p)}")
    return ("Tidak ada API yang bisa dipakai (" + "; ".join(parts) + f"). Kuota reset sekitar jam {reset_text()}. "
            "Klik 'API YouTube...' untuk Login / Tes atau menambah API cadangan.")


def set_api_status(path, ok, msg, ch_id=None):
    with QLOCK:
        st = CONF.setdefault("api_status", {})
        old = st.get(path) or {}
        st[path] = {"ok": bool(ok), "msg": msg, "at": time.strftime("%d/%m %H:%M"),
                    "ch": ch_id if ch_id is not None else old.get("ch", "")}
    _save_quiet(True)


def api_error_text(path, e):
    s = str(e)
    low = s.lower()
    if "quotaexceeded" in low or "dailylimitexceeded" in low:
        quota_mark_full(path)
        return "Kuota habis (reset sekitar jam " + reset_text() + ")"
    if "invalid_grant" in low or "revoked" in low or "token has been expired" in low:
        return "Token kedaluwarsa / dicabut - klik Login / Tes lagi"
    if "invalid_client" in low or "unauthorized_client" in low:
        return "Client ID / Secret salah atau sudah dihapus di Google Cloud - hapus API ini"
    if "accessnotconfigured" in low or "has not been used" in low or "is disabled" in low:
        return "YouTube Data API v3 belum diaktifkan di project Google Cloud ini"
    if "belum login" in low or "izin belum" in low:
        return "Belum login - klik Login / Tes"
    return s.replace("\n", " ")[:150]


def verify_api(path):
    """Tes 1 API (1 unit kuota): True bila token & API berfungsi. Hasil disimpan sebagai status."""
    from googleapiclient.discovery import build
    try:
        creds = get_creds(path, False, False)
        yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
        items = yt.channels().list(part="snippet", mine=True).execute().get("items", [])
        quota_note(path, 1)
        if not items:
            set_api_status(path, False, "Login OK tapi akun ini tidak punya channel YouTube", "")
            return False
        names = ", ".join(i["snippet"]["title"] for i in items)
        set_api_status(path, True, "OK - " + names, items[0]["id"])
        return True
    except Exception as e:
        set_api_status(path, False, api_error_text(path, e))
        return False


def remove_api(chan, path):
    """Hapus 1 API dari channel (token + salinan secret di folder 'secrets' ikut dihapus)."""
    lst = [p for p in pool(chan) if p != path]
    CONF.setdefault("apis", {})[chan] = lst
    for k in ("quota", "api_status", "api_names"):
        (CONF.get(k) or {}).pop(path, None)
    _YT_CREDS.pop(path, None)
    shared = any(path in l for c, l in (CONF.get("apis") or {}).items() if c != chan) or path in CONF.get("accounts", []) and path != chan
    try:
        os.remove(os.path.join(TOKEN_DIR, os.path.basename(path) + ".token.json"))
    except OSError:
        pass
    inside = os.path.abspath(os.path.dirname(os.path.abspath(path))) == os.path.abspath(SECRETS_DIR)
    if inside and not shared:
        try:
            os.remove(path)
        except OSError:
            pass
    _save_quiet(True)


def _pool_http(chan, first):
    """Transport HTTP untuk YouTube: hitung kuota, dan kalau kuota API habis (403 quotaExceeded)
    request yang sama langsung diulang dengan API berikutnya milik channel yang sama."""
    import httplib2

    class PoolHttp(httplib2.Http):
        def __init__(self):
            super().__init__()
            self.first = first

        def _raw(self, *a, **k):
            return httplib2.Http.request(self, *a, **k)

        def request(self, uri, method="GET", body=None, headers=None, **kw):
            if "googleapis.com/youtube" not in uri:
                return self._raw(uri, method, body, headers, **kw)
            hdrs = dict(headers or {})
            tried = set()
            use = self.first if not quota_is_full(self.first) else (pick_api(chan) or self.first)
            while True:
                if use != self.first:
                    try:
                        tok = _yt_token(use)
                    except Exception as e:
                        log(f"API {api_label(use, chan)} tidak bisa dipakai: {e}")
                        tried.add(use)
                        use = pick_api(chan, tried)
                        if not use:
                            return self._raw(uri, method, body, headers, **kw)
                        continue
                    for k in [k for k in hdrs if k.lower() == "authorization"]:
                        del hdrs[k]
                    hdrs["Authorization"] = "Bearer " + tok
                resp, content = self._raw(uri, method, body, hdrs, **kw)
                if resp.status < 400:
                    quota_note(use, 1 if str(method).upper() == "GET" else 50)
                    return resp, content
                if resp.status == 403 and (b"quotaExceeded" in content or b"dailyLimitExceeded" in content):
                    quota_mark_full(use)
                    tried.add(use)
                    nxt = pick_api(chan, tried)
                    if nxt:
                        log(f"Kuota {api_label(use, chan)} habis -> pindah ke {api_label(nxt, chan)}")
                        use = nxt
                        continue
                return resp, content

    return PoolHttp()


def _yt_token(path):
    from google.auth.transport.requests import Request
    with _TOK_LOCK:
        c = _YT_CREDS.get(path)
        if c is None:
            c = _YT_CREDS[path] = get_creds(path, False, False)
        if not c.valid:
            c.refresh(Request())
        return c.token


def parse_keys(text):
    keys = []
    for line in (text or "").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and line not in keys:
            keys.append(line)
    return keys


def slot_tag(t):
    return t.replace(":", "")


def parse_times(text):
    """Daftar jam mulai (satu per baris / pisah koma, spasi, titik koma) -> (list 'HH:MM' unik terurut, token salah).
    '24:11' dianggap 00:11."""
    good, bad = [], []
    for tok in re.split(r"[\s,;]+", (text or "").strip()):
        if not tok:
            continue
        m = re.fullmatch(r"(\d{1,2})[:.](\d{2})", tok)
        if m and int(m.group(1)) <= 24 and int(m.group(2)) < 60 and not (int(m.group(1)) == 24 and int(m.group(2)) > 59):
            t = f"{int(m.group(1)) % 24:02d}:{int(m.group(2)):02d}"
            if t not in good:
                good.append(t)
        else:
            bad.append(tok)
    return sorted(good), bad


def parse_hours(text):
    """Daftar jam dasar (satu per baris / pisah koma) -> list menit-dari-tengah-malam."""
    out = []
    for part in re.split(r"[\n,;]+", text or ""):
        m = re.fullmatch(r"\s*(\d{1,2})[:.](\d{2})\s*", part)
        if m and int(m.group(1)) < 24 and int(m.group(2)) < 60:
            t = int(m.group(1)) * 60 + int(m.group(2))
            if t not in out:
                out.append(t)
    return out


def gen_daily_times(d, src=None):
    """Susun jadwal acak 1 hari: jam dasar +/- acak menit, +geser tiap event, lalu
    jumlah event hari itu diacak antara Min dan Max. Hasil: list 'HH:MM' terurut."""
    per = max(1, to_int(d.get("per_hour"), 1))
    shift = max(0, to_int(d.get("shift"), 0))
    jit = max(0, to_int(d.get("jitter"), 0))
    cand = set()
    for base in parse_hours(d.get("hours")):
        b = base + (random.randint(-jit, jit) if jit else 0)
        for k in range(per):
            t = b + k * shift
            if 0 <= t < 1440:
                cand.add(t)
                if src is not None:
                    src[f"{t // 60:02d}:{t % 60:02d}"] = f"{base // 60:02d}:{base % 60:02d}"
    cand = sorted(cand)
    lo = max(0, to_int(d.get("min_ev"), 0))
    hi = max(lo, to_int(d.get("max_ev"), lo))
    n = random.randint(lo, hi)
    if n < len(cand):
        cand = sorted(random.sample(cand, n))
    return [f"{t // 60:02d}:{t % 60:02d}" for t in cand]


def sess_randomized(s):
    """True bila sesi memakai pengaturan acak jadwal (event/hari, geser, event per jam dasar, acak menit)."""
    return bool(to_int(s.get("min_ev"), 0) or to_int(s.get("max_ev"), 0) or to_int(s.get("jitter"), 0)
                or to_int(s.get("per_hour"), 1) > 1)


def gen_session_times(s, src=None):
    """Jadwal 1 hari untuk sesi: jam mulai = jam dasar, lalu diacak seperti Mode Acak Harian.
    Max event 0 & Min 0 = tidak dibatasi (semua jam tayang)."""
    base = parse_times(s.get("start"))[0]
    lo, hi = max(0, to_int(s.get("min_ev"), 0)), max(0, to_int(s.get("max_ev"), 0))
    if lo == 0 and hi == 0:
        lo = hi = 9999
    d = {"hours": "\n".join(base), "per_hour": max(1, to_int(s.get("per_hour"), 1)),
         "shift": to_int(s.get("shift"), 0), "jitter": to_int(s.get("jitter"), 0),
         "min_ev": lo, "max_ev": hi}
    return gen_daily_times(d, src)


def sess_sig(s):
    """Penanda pengaturan jadwal; berubah = jadwal acak hari ini disusun ulang."""
    return [s["start"], to_int(s.get("min_ev"), 0), to_int(s.get("max_ev"), 0), to_int(s.get("shift"), 0),
            to_int(s.get("per_hour"), 1), to_int(s.get("jitter"), 0)]


def base_of_slot(s, t, src=None):
    """Jam dasar (yang diketik di 'Jam mulai') untuk baris berjam t."""
    base = parse_times(s.get("start"))[0]
    if not sess_randomized(s):
        return t if t in base else None
    if src and src.get(t) in base:
        return src[t]
    mins = lambda x: int(x[:2]) * 60 + int(x[3:])
    shift, per = max(0, to_int(s.get("shift"), 0)), max(1, to_int(s.get("per_hour"), 1))
    return min(base, key=lambda b: min(abs(mins(t) - mins(b) - k * shift) for k in range(per)), default=None)


def session_fields(d):
    """Isi sesi yang dinormalkan, untuk mengecek apakah dialog Edit benar-benar mengubah sesuatu."""
    ref = new_session()
    out = {k: d.get(k, v) for k, v in ref.items() if k not in ("id", "last_run", "daily")}
    for k in ("title_src", "desc", "tr_title", "tr_desc", "video_src", "thumb_src"):
        out[k] = str(out[k] or "").replace("\r\n", "\n").strip()
    out["vertical"] = bool(out["vertical"])
    for k in ("trim_on", "trim_stop", "trim_exact", "trim_full"):
        out[k] = bool(out[k])
    out["days"] = sorted(out["days"])
    out["start"] = parse_times(out["start"])[0]
    out["tr_langs"] = sorted(out["tr_langs"] or [])
    return out


def set_app_id():
    """Supaya ikon Plive tampil di taskbar Windows (bukan ikon Python)."""
    if os.name == "nt":
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Plive.LiveStreamer")
        except Exception:
            pass


# ----------------------------------------------------------------- Google auth
LOGIN_PORT = 8099        # port tetap untuk redirect login: http://localhost:8099
PASTE_HOOK = None        # diisi App: fungsi(url, holder) -> URL/kode yang ditempel user (atau None)


def extract_code(text, expected_state=None):
    """Ambil kode otorisasi dari URL redirect yang ditempel (atau kode mentah '4/0A...').
    Return (kode, pesan_galat)."""
    from urllib.parse import urlparse, parse_qs
    t = (text or "").strip().strip('"').strip("'").strip()
    if not t:
        return None, "Kotak tempel kosong"
    if "://" in t or t.lower().startswith("localhost") or "?" in t:
        if "://" not in t:
            t = "http://" + t
        q = parse_qs(urlparse(t).query)
        if q.get("error"):
            return None, "Google menolak izin: " + q["error"][0]
        code = (q.get("code") or [""])[0]
        if not code:
            return None, "URL tidak berisi 'code=' - salin URL LENGKAP dari address bar"
        st = (q.get("state") or [""])[0]
        if expected_state and st and st != expected_state:
            return None, "URL ini dari sesi login lain (state tidak cocok). Ulangi Login / Tes."
        return code, ""
    return re.sub(r"^code=", "", t, flags=re.I).split("&")[0], ""


def _start_capture(port, holder):
    """Server kecil di localhost: kalau browser login ada di mesin yang sama dengan app,
    kode login ditangkap otomatis (tanpa perlu tempel). Gagal bind = mode tempel saja."""
    from http.server import BaseHTTPRequestHandler, HTTPServer
    from urllib.parse import urlparse, parse_qs

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            q = parse_qs(urlparse(self.path).query)
            body = "Belum ada kode login."
            if q.get("code") or q.get("error"):
                holder["url"] = "http://localhost:%d%s" % (port, self.path)
                body = "Login diterima. Tab ini boleh ditutup, lanjut di LiveStreamer."
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))

        def log_message(self, *a):
            pass

    try:
        srv = HTTPServer(("127.0.0.1", port), H)
    except OSError:
        return None
    srv.timeout = 0.5

    def loop():
        try:
            while not holder.get("stop"):
                srv.handle_request()
        finally:
            srv.server_close()
    threading.Thread(target=loop, daemon=True).start()
    return srv


def login_manual(secret_file, scopes):
    """Login Google mode salin-tempel. Selalu minta pilih akun (select_account)."""
    from google_auth_oauthlib.flow import InstalledAppFlow
    flow = InstalledAppFlow.from_client_secrets_file(secret_file, scopes)
    flow.redirect_uri = "http://localhost:%d" % LOGIN_PORT
    url, state = flow.authorization_url(prompt="select_account consent", access_type="offline")
    holder = {"url": "", "stop": False}
    _start_capture(LOGIN_PORT, holder)
    log("Link login Google (buka di browser mana pun yang login akun pemilik channel): " + url)
    try:
        if PASTE_HOOK is None:
            raise RuntimeError("Antarmuka belum siap, coba lagi")
        text = PASTE_HOOK(url, holder)
    finally:
        holder["stop"] = True
    if not text:
        raise RuntimeError("Login dibatalkan")
    code, err = extract_code(text, state)
    if not code:
        raise RuntimeError(err)
    flow.fetch_token(code=code)
    return flow.credentials


def get_creds(secret_file, interactive=False, need_drive=False):
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request

    required = {SCOPES[0]} | ({SCOPES[1]} if need_drive else set())
    token = os.path.join(TOKEN_DIR, os.path.basename(secret_file) + ".token.json")
    creds = None
    if os.path.exists(token):
        try:
            granted = set(json.load(open(token, encoding="utf-8")).get("scopes") or [])
            if required <= granted:
                creds = Credentials.from_authorized_user_file(token, sorted(granted))
        except Exception:
            creds = None
    if creds and not creds.valid:
        if creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception:
                creds = None
        else:
            creds = None
    if not creds:
        if not interactive:
            raise RuntimeError("Akun belum login / izin belum lengkap. Klik 'Login / Tes' dulu.")
        creds = login_manual(secret_file, SCOPES if need_drive else SCOPES[:1])
    with open(token, "w", encoding="utf-8") as f:
        f.write(creds.to_json())
    return creds


def get_service(secret_file, need_drive=False):
    """Service YouTube untuk 1 channel (secret_file = id channel). Otomatis pindah API bila kuota habis."""
    from googleapiclient.discovery import build
    import google_auth_httplib2
    first = pick_api(secret_file)
    if not first:
        raise RuntimeError(explain_pool(secret_file))
    http = google_auth_httplib2.AuthorizedHttp(get_creds(first, False, need_drive),
                                               http=_pool_http(secret_file, first))
    return build("youtube", "v3", http=http, cache_discovery=False)


def get_drive(secret_file):
    from googleapiclient.discovery import build
    return build("drive", "v3", credentials=get_creds(first_cred(secret_file), False, True),
                 cache_discovery=False)


class _LoginBrowser:
    """Pembuka browser untuk login: link dicatat di log lalu dibuka di browser default."""
    name = "plive_login"

    def __init__(self, name="plive_login"):
        self.name = name

    def open(self, url, new=0, autoraise=True):
        log("Link login Google (jika browser tidak terbuka, copy link ini ke browser di server ini): " + url)
        try:
            if os.name == "nt":
                os.startfile(url)
            else:
                import webbrowser
                webbrowser.open(url)
            return True
        except Exception:
            return False

    open_new = open
    open_new_tab = open


# ----------------------------------------------------------------- akun: file / paste
CID_RE = re.compile(r"[0-9]+-[A-Za-z0-9_\-]+\.apps\.googleusercontent\.com")


def norm_cid(cid):
    cid = (cid or "").strip().strip('"')
    if cid and not cid.endswith(".apps.googleusercontent.com"):
        cid += ".apps.googleusercontent.com"
    return cid


def save_secret_from_paste(cid, secret, tag=None):
    """Opsi 2: bikin file client_secret JSON dari Client ID + Client Secret yang di-paste."""
    cid = norm_cid(cid)
    secret = (secret or "").strip().strip('"')
    if not CID_RE.fullmatch(cid):
        raise ValueError("Client ID tidak valid. Contoh: 1234567890-abcdef.apps.googleusercontent.com")
    if len(secret) < 10 or " " in secret:
        raise ValueError("Client Secret tidak valid (contoh: GOCSPX-xxxxxxxx)")
    data = {"installed": {
        "client_id": cid,
        "project_id": "plive",
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_secret": secret,
        "redirect_uris": ["http://localhost"]}}
    os.makedirs(SECRETS_DIR, exist_ok=True)
    path = os.path.join(SECRETS_DIR, (f"{tag}_" if tag else "") + f"client_secret_{cid}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    return path


def import_secret_file(src, tag=None):
    """Opsi 1: pakai file client_secret.json (disalin ke folder 'secrets' supaya ikut backup)."""
    with open(src, encoding="utf-8-sig") as f:
        d = json.load(f)
    if not isinstance(d, dict) or not ("installed" in d or "web" in d):
        raise ValueError("Bukan file client_secret.json dari Google Cloud Console")
    if "installed" not in d:
        raise ValueError("Tipe OAuth client harus 'Desktop app', bukan 'Web application'. "
                         "Buat OAuth client baru bertipe Desktop app.")
    os.makedirs(SECRETS_DIR, exist_ok=True)
    dst = os.path.join(SECRETS_DIR, (f"{tag}_" if tag else "") + os.path.basename(src))
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    return dst


def dedupe_accounts(conf, sessions):
    """Gabungkan akun yang file client_secret-nya sama (nama file sama). True bila ada perubahan."""
    groups = {}
    for a in conf.get("accounts", []):
        groups.setdefault(_bn(a).lower(), []).append(a)
    changed = False
    for key, lst in groups.items():
        if len(lst) < 2:
            continue
        keep = next((a for a in lst if os.path.dirname(os.path.abspath(a)) == os.path.abspath(SECRETS_DIR)), None) \
            or next((a for a in lst if os.path.exists(a)), lst[0])
        for a in lst:
            if a == keep:
                continue
            ch = conf.setdefault("chan", {})
            if a in ch:
                if keep not in ch:
                    ch[keep] = ch[a]
                del ch[a]
            conf.setdefault("plans", {}).pop(a, None)
            nm = conf.setdefault("names", {})
            if a in nm:
                nm.setdefault(keep, nm[a])
                del nm[a]
            for x in sessions:
                if x.get("api") == a:
                    x["api"] = keep
        conf["accounts"] = [a for a in conf["accounts"] if a == keep or a not in lst]
        changed = True
    return changed


def token_state(secret):
    t = os.path.join(TOKEN_DIR, os.path.basename(secret) + ".token.json")
    if not os.path.exists(t):
        return "belum login"
    try:
        with open(t, encoding="utf-8") as f:
            d = json.load(f)
        granted = set(d.get("scopes") or [])
        if SCOPES[0] not in granted:
            return "izin belum lengkap (klik Login / Tes sekali)"
        if not d.get("refresh_token"):
            return "tanpa refresh token (login ulang)"
        if SCOPES[1] not in granted:
            return "sudah login (YouTube saja, tanpa Drive)"
        return "sudah login"
    except Exception:
        return "token rusak (login ulang)"


# ----------------------------------------------------------------- backup lengkap
def _bn(p):
    return os.path.basename(str(p or "")).strip()


def _write_atomic(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


PATH_KEYED = ("chan", "plans", "names", "api_names", "quota", "api_status")


def all_api_paths(conf):
    out = list(conf.get("accounts", []))
    for lst in (conf.get("apis") or {}).values():
        for p in lst:
            if p not in out:
                out.append(p)
    return out


def export_backup(conf, sessions, path):
    """Simpan SEMUA (jadwal, pengaturan channel, akun, semua API, client secret, token) ke 1 file JSON.
    Path di dalamnya dijadikan nama file saja supaya bisa dipindah ke server lain."""
    accounts = list(conf.get("accounts", []))
    allp = all_api_paths(conf)
    secrets, tokens, missing = {}, {}, []
    for a in allp:
        b = _bn(a)
        try:
            with open(a, encoding="utf-8-sig") as f:
                secrets[b] = f.read()
        except Exception:
            missing.append(b)
        t = os.path.join(TOKEN_DIR, b + ".token.json")
        if os.path.exists(t):
            try:
                with open(t, encoding="utf-8") as f:
                    tokens[b] = f.read()
            except Exception:
                pass
    c = json.loads(json.dumps(conf))
    c["accounts"] = [_bn(a) for a in accounts]
    c["apis"] = {_bn(k): [_bn(p) for p in v] for k, v in (c.get("apis") or {}).items()}
    for k in PATH_KEYED:
        c[k] = {_bn(a): v for a, v in (c.get(k) or {}).items()}
    ss = json.loads(json.dumps(sessions))
    for x in ss:
        if x.get("api"):
            x["api"] = _bn(x["api"])
    data = {"format": "plive-backup", "version": 1, "app": APP_NAME,
            "saved": dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "conf": c, "sessions": ss, "secrets": secrets, "tokens": tokens}
    _write_atomic(path, json.dumps(data, indent=2, ensure_ascii=False))
    return len(accounts), len(tokens), missing


def import_backup(path):
    """Baca backup -> (sessions, conf atau None, jumlah secret, jumlah token).
    File secret & token ditulis ulang ke folder server ini. File lama (hanya daftar sesi) juga bisa."""
    with open(path, encoding="utf-8-sig") as f:
        d = json.load(f)
    if isinstance(d, list):
        return d, None, 0, 0
    if not isinstance(d, dict) or d.get("format") != "plive-backup":
        raise ValueError("Bukan file backup LiveStreamer")
    os.makedirs(SECRETS_DIR, exist_ok=True)
    os.makedirs(TOKEN_DIR, exist_ok=True)
    ns = nt = 0
    for b, txt in (d.get("secrets") or {}).items():
        if _bn(b):
            _write_atomic(os.path.join(SECRETS_DIR, _bn(b)), txt)
            ns += 1
    for b, txt in (d.get("tokens") or {}).items():
        if _bn(b):
            _write_atomic(os.path.join(TOKEN_DIR, _bn(b) + ".token.json"), txt)
            nt += 1

    def full(a):
        return os.path.join(SECRETS_DIR, _bn(a))

    c = d.get("conf") or {}
    c["accounts"] = [full(a) for a in c.get("accounts", [])]
    c["apis"] = {full(k): [full(p) for p in v] for k, v in (c.get("apis") or {}).items()}
    for k in PATH_KEYED:
        c[k] = {full(a): v for a, v in (c.get(k) or {}).items()}
    ss = d.get("sessions") or []
    for x in ss:
        if x.get("api"):
            x["api"] = full(x["api"])
    return ss, c, ns, nt


# ----------------------------------------------------------------- Google Drive
DL_LOCK = threading.Lock()
USE_LOCK = threading.Lock()
IN_USE = {}  # path -> jumlah live yang memakai (boleh dipakai beberapa live sekaligus)


def use_add(path):
    with USE_LOCK:
        IN_USE[path] = IN_USE.get(path, 0) + 1


def use_del(path):
    with USE_LOCK:
        n = IN_USE.get(path, 0) - 1
        if n > 0:
            IN_USE[path] = n
        else:
            IN_USE.pop(path, None)


def drive_id(text):
    text = (text or "").strip()
    for pat in (r"/folders/([A-Za-z0-9_-]+)", r"/d/([A-Za-z0-9_-]+)", r"[?&]id=([A-Za-z0-9_-]+)"):
        m = re.search(pat, text)
        if m:
            return m.group(1)
    return text if re.fullmatch(r"[A-Za-z0-9_-]{10,}", text) else None


def prune_cache(need_bytes):
    try:
        files = []
        for n in os.listdir(CACHE_DIR):
            p = os.path.join(CACHE_DIR, n)
            if os.path.isfile(p):
                files.append((os.path.getmtime(p), os.path.getsize(p), p))
        total = sum(f[1] for f in files) + need_bytes
        limit = CACHE_MAX_GB * 1024 ** 3
        for _, sz, p in sorted(files):
            if total <= limit:
                break
            if p in IN_USE:
                continue
            os.remove(p)
            total -= sz
    except Exception:
        pass


# ---- Drive langsung (tanpa unduh): proxy lokal yang meneruskan Range request ke Drive API
_ROUTE = {}                    # file id -> (secret_file, size, mime)
_CREDS = {}                    # secret_file -> credentials (token diperbarui otomatis)
_TOK_LOCK = threading.Lock()
_PROXY = {"port": None}
_PROXY_LOCK = threading.Lock()


def _drive_token(secret, force=False):
    from google.auth.transport.requests import Request
    with _TOK_LOCK:
        if force:
            _CREDS.pop(secret, None)
        c = _CREDS.get(secret)
        if c is None:
            c = _CREDS[secret] = get_creds(first_cred(secret), False, True)
        if not c.valid:
            c.refresh(Request())
        return c.token


class _DriveAuth(RuntimeError):
    """Token Drive kedaluwarsa (HTTP 401) -> perlu diperbarui."""


_PUB_VARIANTS = (
    "https://drive.usercontent.google.com/download?id={id}&export=download&confirm=t",
    "https://drive.usercontent.google.com/download?id={id}&export=download&authuser=0&confirm=t",
    "https://drive.google.com/uc?export=download&id={id}&confirm=t",
)
_CACHES = {}                   # file id -> _DriveCache
_CACHE_OF_URL = {}             # url proxy -> path cache (supaya Runner bisa menandai "sedang dipakai")
_CACHES_LOCK = threading.Lock()
FAR_AHEAD = 48 * 1024 * 1024   # permintaan melompat lebih jauh dari ini dilayani langsung dari Drive


_BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
               "Chrome/131.0.0.0 Safari/537.36")


class _DriveRefused(RuntimeError):
    """Drive membalas halaman web (bukan video). kind: quota / private / confirm / other."""

    def __init__(self, kind, title=""):
        self.kind = kind
        why = {"quota": "kuota unduhan Google untuk file ini sedang habis",
               "private": "file tidak dibagikan publik / Google minta login",
               "confirm": "halaman konfirmasi virus-scan tidak bisa dilewati"}.get(
                   kind, "Drive membalas halaman web, bukan video")
        super().__init__(f"Drive menolak: {why}" + (f" [halaman: {title}]" if title else ""))


def _is_html(r):
    return (r.headers.get("Content-Type") or "").lower().startswith("text/html")


def _drive_html(r):
    """Baca halaman HTML yang dikirim Drive. Return (jenis, judul, url_form, parameter_form)."""
    import html as _h
    try:
        raw = next(r.iter_content(200000), b"")
    except Exception:
        raw = b""
    text = raw.decode("utf-8", "replace")
    low = text.lower()
    m = re.search(r"<title>(.*?)</title>", text, re.S | re.I)
    title = re.sub(r"\s+", " ", _h.unescape(m.group(1))).strip()[:80] if m else ""
    if ("quota exceeded" in low or "too many users have viewed or downloaded" in low
            or "download quota" in low):
        return "quota", title, None, None
    fm = re.search(r"<form[^>]*id=[\"']download-form[\"'][^>]*>", text, re.I)
    if fm:
        am = re.search(r"action=[\"']([^\"']+)[\"']", fm.group(0), re.I)
        params = {}
        for tag in re.findall(r"<input[^>]*>", text[fm.end():], re.I):
            nm = re.search(r"name=[\"']([^\"']+)[\"']", tag, re.I)
            vm = re.search(r"value=[\"']([^\"']*)[\"']", tag, re.I)
            if nm:
                params[_h.unescape(nm.group(1))] = _h.unescape(vm.group(1)) if vm else ""
        if am and "confirm" in params:
            return "confirm", title, _h.unescape(am.group(1)), params
    if "accounts.google.com" in (r.url or "") or "servicelogin" in low or "sign in" in title.lower():
        return "private", title, None, None
    return "other", title, None, None


def _drive_open(fid, secret, start, end=None, tick=0, force=False):
    """Buka koneksi Range ke Drive. Lempar error bila ditolak (dipanggil ulang oleh pemanggil)."""
    import requests
    hdrs = {"User-Agent": _BROWSER_UA}
    if start > 0 or end is not None:   # unduhan dari awal = GET biasa tanpa Range (seperti browser)
        hdrs["Range"] = f"bytes={start}-" + (str(end) if end is not None else "")
    sess = requests.Session()
    if secret is None:   # file publik: putar beberapa bentuk URL supaya tidak terjebak 1 jalur yang diblokir
        url = _PUB_VARIANTS[tick % len(_PUB_VARIANTS)].format(id=fid)
    else:
        url = f"https://www.googleapis.com/drive/v3/files/{fid}?alt=media&supportsAllDrives=true"
        hdrs["Authorization"] = "Bearer " + _drive_token(secret, force)
    r = sess.get(url, stream=True, timeout=(10, 60), headers=hdrs)
    for attempt in range(3):
        if not _is_html(r):
            break
        kind, title, furl, fparams = _drive_html(r)
        r.close()
        if kind == "confirm" and secret is None and attempt < 2:
            r = sess.get(furl, params=fparams, stream=True, timeout=(10, 60), headers=hdrs)
            continue
        raise _DriveRefused(kind, title)
    if r.status_code == 401:
        r.close()
        raise _DriveAuth("token Drive kedaluwarsa")
    if r.status_code not in (200, 206) or (start > 0 and r.status_code != 206):
        code = r.status_code
        detail = ""
        if secret is not None:
            try:
                detail = (r.json().get("error") or {}).get("message", "")[:160]
            except Exception:
                detail = ""
        r.close()
        raise RuntimeError(f"Drive HTTP {code}" + (f": {detail}" if detail else ""))
    return r


def _find_manual(size):
    """File video di folder cache (nama bebas) yang ukurannya PERSIS sama dengan file Drive."""
    try:
        for n in os.listdir(CACHE_DIR):
            p = os.path.join(CACHE_DIR, n)
            if (os.path.isfile(p) and not n.endswith(".part") and n.lower().endswith(VIDEO_EXT)
                    and os.path.getsize(p) == size):
                return p
    except OSError:
        pass
    return None


class _DriveCache:
    """Menyimpan file Drive ke disk di latar belakang (sekali saja, bisa dilanjutkan) sambil dilayani
    ke ffmpeg. Setelah penuh, semua putaran loop dibaca dari disk -> tidak membebani kuota Drive."""

    def __init__(self, fid, secret, size, path, sid, alt=None):
        self.fid, self.secret, self.size, self.path, self.sid = fid, secret, size, path, sid
        self.alt = alt                 # channel/akun untuk jalur cadangan (Drive API + login)
        self.alt_warned = False
        self.alt_block_until = 0
        self.api_fails = 0
        self.have = 0
        self.done = False
        self.failed = False
        self.cancel = False
        self.thread = None
        self.lock = threading.Lock()

    def avail(self):
        return self.size if self.done else self.have

    def start(self):
        with self.lock:
            if self.done or self.failed or (self.thread and self.thread.is_alive()):
                return
            try:
                os.makedirs(CACHE_DIR, exist_ok=True)
                cur = os.path.getsize(self.path) if os.path.exists(self.path) else 0
                if cur > self.size:
                    os.remove(self.path)
                    cur = 0
                if cur == 0:
                    prune_cache(self.size)
                    if shutil.disk_usage(CACHE_DIR).free < self.size + 512 * 1024 * 1024:
                        raise OSError("ruang disk tidak cukup")
                open(self.path, "ab").close()
                self.have = cur
                if cur == self.size:
                    self.done = True
                    return
            except OSError as e:
                self.failed = True
                log(f"Cache lokal tidak dipakai ({e}) -> stream langsung dari Drive", self.sid)
                return
            self.cancel = False
            self.thread = threading.Thread(target=self._run, daemon=True)
            self.thread.start()

    def _try_alt(self):
        """Link publik ditolak -> pindah ke jalur login akun channel (Drive API), bila token Drive ada."""
        if self.secret is not None or not self.alt or time.time() < self.alt_block_until:
            return False
        try:
            _drive_token(self.alt)
        except Exception as e:
            if not self.alt_warned:
                self.alt_warned = True
                log(f"Jalur cadangan (login akun) belum siap: {e} -> klik 'Login / Tes', pilih tambah izin "
                    f"Google Drive, dan aktifkan 'Google Drive API' di Google Cloud project yang sama", self.sid)
            return False
        self.secret = self.alt
        self.api_fails = 0
        log("Link publik ditolak Google -> pindah ke jalur login akun channel (Drive API)", self.sid)
        return True

    def _run(self):
        import requests
        fails = 0
        try:
            fh = open(self.path, "ab")
        except OSError as e:
            self.failed = True
            log(f"Cache lokal gagal dibuka ({e})", self.sid)
            return
        last_pct = -1
        with fh:
            while self.have < self.size and not self.cancel:
                try:
                    r = _drive_open(self.fid, self.secret, self.have, None, fails)
                    try:
                        got = False
                        for chunk in r.iter_content(1024 * 1024):
                            if not chunk:
                                continue
                            chunk = chunk[: self.size - self.have]
                            fh.write(chunk)
                            fh.flush()
                            self.have += len(chunk)
                            got = True
                            fails = 0
                            pct = int(self.have * 100 / self.size) // 25 * 25
                            if pct != last_pct:
                                last_pct = pct
                                log(f"Drive: cache lokal {pct}%", self.sid)
                            if self.have >= self.size:
                                break
                    finally:
                        r.close()
                    if not got:
                        raise RuntimeError("Drive tidak mengirim data")
                except _DriveAuth:
                    _CREDS.pop(self.secret, None)
                    fails += 1
                    time.sleep(1)
                except _DriveRefused as e:
                    if self._try_alt():
                        fails = 0
                        continue
                    fails += 1
                    self._wait(fails, e, e.kind)
                except requests.RequestException as e:
                    fails += 1
                    self._wait(fails, e)
                except OSError as e:       # disk penuh / tidak bisa menulis
                    self.failed = True
                    log(f"Cache lokal berhenti ({e}) -> stream langsung dari Drive", self.sid)
                    return
                except Exception as e:
                    fails += 1
                    if self.secret is not None and self.alt is not None:
                        self.api_fails += 1
                        if self.api_fails >= 3:   # jalur API juga gagal -> kembali ke link publik sementara
                            self.secret = None
                            self.alt_block_until = time.time() + 600
                            log(f"Jalur login akun gagal ({e}) -> kembali ke link publik, coba jalur login lagi 10 menit lagi", self.sid)
                            fails = 0
                            continue
                    self._wait(fails, e)
        if self.cancel:
            return
        self.done = True
        log("Drive: file sudah lengkap di cache lokal, putaran berikutnya tidak memakai kuota Drive", self.sid)

    def _wait(self, fails, err, kind=None):
        delay = min(60 * fails, 900) if kind == "quota" else min(10 * fails, 300)
        if fails <= 3 or fails % 5 == 0:
            log(f"{err}. Coba lagi {delay} detik (percobaan {fails})", self.sid)
        if fails == 1 and kind in ("quota", "private", "other"):
            log(f"CARA CEPAT: unduh video itu lewat browser (login Google Anda), lalu taruh di folder "
                f"{CACHE_DIR} (nama bebas, ukuran harus persis {self.size} byte). Aplikasi memakainya "
                f"otomatis dalam beberapa detik. Atau buat salinan file di Drive Anda (Buat salinan) "
                f"dan pakai link salinannya.", self.sid)
        for _ in range(int(delay)):
            if self.cancel:
                return
            time.sleep(1)


def _register_route(fid, secret, size, mime, path, sid, alt=None):
    """Daftarkan file Drive ke proxy lokal. Return URL proxy (ffmpeg membaca dari sini)."""
    _ROUTE[fid] = (secret, size, mime)
    cache = None
    use_cache = True
    try:
        use_cache = bool(json.load(open(CONF_FILE, encoding="utf-8")).get("drive_cache", True))
    except Exception:
        pass
    if use_cache:
        with _CACHES_LOCK:
            cache = _CACHES.get(fid)
            if cache is None or cache.path != path:
                cache = _CACHES[fid] = _DriveCache(fid, secret, size, path, sid, alt)
        cache.start()
    return cache


def _drive_ready(fid, secret, size, mime, safe, name, sid, alt=None):
    """Video Drive siap dipakai ffmpeg. Default: unduh PENUH dulu ke cache (bisa dilanjutkan, coba lagi
    tanpa batas bila Drive menolak), lalu live jalan dari file lokal -> tidak ada lagi koneksi ke Drive
    selama live. Config 'drive_wait_full': false = langsung main sambil mengunduh."""
    cpath = os.path.join(CACHE_DIR, f"{fid}_{safe}")
    use_add(cpath)
    try:
        wait_full = bool(json.load(open(CONF_FILE, encoding="utf-8")).get("drive_wait_full", True))
    except Exception:
        wait_full = True
    man = _find_manual(size)
    if man:
        log(f"Drive: memakai file yang sudah ada di cache ({os.path.basename(man)}), tanpa unduh", sid)
        use_del(cpath)
        use_add(man)
        return man
    cache = _register_route(fid, secret, size, mime, cpath, sid, alt)
    if wait_full and cache is not None:
        log(f"Drive: mengunduh penuh {name} ({size / 1024 / 1024:.0f} MB) ke cache dulu, live mulai setelah selesai...", sid)
        last = -1
        tick = 0
        while not cache.done and not cache.failed:
            r = RUNNING.get(sid)
            if r is not None and r.stop_flag:
                cache.cancel = True
                use_del(cpath)
                raise RuntimeError("Dibatalkan")
            time.sleep(1)
            tick += 1
            if tick % 5 == 0:
                cache.start()   # hidupkan lagi bila thread unduhan mati / dibatalkan sebelumnya
                man = _find_manual(size)
                if man and man != cpath:
                    cache.cancel = True
                    log(f"Drive: file ditemukan di folder cache ({os.path.basename(man)}), unduhan dihentikan", sid)
                    use_del(cpath)
                    use_add(man)
                    return man
            pct = int(cache.have * 100 / size) // 10 * 10
            if pct != last and pct % 20 == 0:
                last = pct
                log(f"Drive: unduhan {pct}% ({cache.have / 1024 / 1024:.0f}/{size / 1024 / 1024:.0f} MB)", sid)
        if cache.done:
            log("Drive: unduhan selesai, live berjalan dari file lokal (tanpa Drive)", sid)
            return cpath
        log("Cache lokal tidak bisa dipakai -> stream langsung dari Drive", sid)
    log(f"Drive: stream langsung {name} ({size / 1024 / 1024:.0f} MB)", sid)
    purl = f"http://127.0.0.1:{_proxy_port()}/{fid}/{urllib.parse.quote(safe)}"
    _CACHE_OF_URL[purl] = cpath
    return purl


class _DriveProxy(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def do_HEAD(self):
        self._serve(False)

    def do_GET(self):
        self._serve(True)

    def _gone(self):
        """True bila ffmpeg sudah menutup koneksi (stop / seek)."""
        import select
        import socket
        try:
            r, _, _ = select.select([self.connection], [], [], 0)
            if r:
                return self.connection.recv(1, socket.MSG_PEEK) == b""
        except OSError:
            return True
        return False

    def _net_copy(self, fid, secret, pos, last):
        """Salin byte pos..last langsung dari Drive. Mencoba TANPA BATAS sampai selesai.
        Return jumlah byte terkirim, atau -1 bila ffmpeg sudah pergi."""
        sent, fails, force = 0, 0, False
        while pos + sent <= last:
            if self._gone():
                return -1
            before = sent
            try:
                r = _drive_open(fid, secret, pos + sent, last, fails, force)
                force = False
                try:
                    for chunk in r.iter_content(256 * 1024):
                        if not chunk:
                            continue
                        chunk = chunk[: last - (pos + sent) + 1]
                        try:
                            self.wfile.write(chunk)
                        except OSError:
                            return -1
                        sent += len(chunk)
                        fails = 0
                        if pos + sent > last:
                            break
                finally:
                    r.close()
                if sent == before and pos + sent <= last:
                    raise RuntimeError("Drive tidak mengirim data")
            except _DriveAuth:
                force = True
                fails += 1
                time.sleep(1)
            except Exception as e:
                fails += 1
                if fails == 1 or fails % 10 == 0:
                    log(f"Drive stream terputus: {e} (live tetap jalan, mencoba lagi...)")
                time.sleep(min(2 * fails, 30))
        return sent

    def _serve(self, with_body):
        fid = self.path.lstrip("/").split("/")[0]
        info = _ROUTE.get(fid)
        if not info:
            self.send_error(404)
            return
        secret, size, mime = info
        start, end, partial = 0, size - 1, False
        m = re.match(r"bytes=(\d*)-(\d*)", self.headers.get("Range") or "")
        if m and (m.group(1) or m.group(2)):
            partial = True
            if m.group(1):
                start = int(m.group(1))
                if m.group(2):
                    end = min(int(m.group(2)), size - 1)
            else:
                start = max(0, size - int(m.group(2)))
        if start >= size:
            self.send_response(416)
            self.send_header("Content-Range", f"bytes */{size}")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        length = end - start + 1
        self.send_response(206 if partial else 200)
        self.send_header("Content-Type", mime)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(length))
        if partial:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()
        if not with_body:
            return
        cache = _CACHES.get(fid)
        if cache:
            cache.start()
        f = None
        sent = 0
        try:
            if cache and not cache.failed:
                try:
                    f = open(cache.path, "rb")
                except OSError:
                    f = None
            tick = 0
            while sent < length:
                pos = start + sent
                if f is not None and not cache.failed:
                    avail = cache.avail()
                    if pos < avail:
                        f.seek(pos)
                        data = f.read(min(256 * 1024, length - sent, avail - pos))
                        if data:
                            try:
                                self.wfile.write(data)
                            except OSError:
                                return
                            sent += len(data)
                            continue
                    if pos <= avail + FAR_AHEAD:
                        # data belum sampai di disk: TAHAN koneksi (jangan ditutup) sampai tersedia
                        tick += 1
                        if tick % 20 == 0 and self._gone():
                            return
                        time.sleep(0.25)
                        continue
                # lompat jauh (mis. ffmpeg membaca index di akhir file) atau cache tidak dipakai
                n = self._net_copy(fid, secret, pos, start + length - 1)
                if n < 0:
                    return
                sent += n
        finally:
            if f is not None:
                f.close()


def _proxy_port():
    with _PROXY_LOCK:
        if not _PROXY["port"]:
            srv = ThreadingHTTPServer(("127.0.0.1", 0), _DriveProxy)
            srv.daemon_threads = True
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            _PROXY["port"] = srv.server_address[1]
        return _PROXY["port"]


# ---- Drive publik (tanpa login Drive): file "Anyone with the link"
def _pub_url(fid):
    return f"https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t"


_PUB_ERR = ("File Drive tidak bisa diakses: pastikan dibagikan 'Siapa saja yang memiliki link' "
            "(Anyone with the link), atau kuota unduhan Google untuk file ini sedang habis "
            "(coba lagi nanti / pakai file lain)")


def _pub_info(fid):
    import requests
    r = requests.get(_pub_url(fid), headers={"Range": "bytes=0-0", "User-Agent": _BROWSER_UA},
                     stream=True, timeout=(10, 30))
    try:
        ct = (r.headers.get("Content-Type") or "").lower()
        if ct.startswith("text/html"):
            kind, title, _f, _p = _drive_html(r)
            raise RuntimeError(str(_DriveRefused(kind, title)))
        if r.status_code >= 400:
            raise RuntimeError(_PUB_ERR)
        total = 0
        m = re.search(r"/(\d+)$", r.headers.get("Content-Range", ""))
        if m:
            total = int(m.group(1))
        elif r.headers.get("Content-Length"):
            total = int(r.headers["Content-Length"])
        name = fid
        cd = r.headers.get("Content-Disposition", "")
        m = re.search(r"filename\*=UTF-8''([^;]+)", cd)
        if m:
            name = urllib.parse.unquote(m.group(1))
        else:
            m = re.search(r'filename="?([^";]+)"?', cd)
            if m:
                name = m.group(1)
        mime = ct.split(";")[0].strip()
        if not mime or mime == "application/octet-stream":
            mime = "video/mp4"
        return {"id": fid, "name": name, "size": total, "mime": mime, "range": r.status_code == 206}
    finally:
        r.close()


def _pub_list(fid):
    import requests
    import html
    r = requests.get(f"https://drive.google.com/embeddedfolderview?id={fid}", timeout=30,
                     headers={"User-Agent": "Mozilla/5.0"})
    if r.status_code != 200:
        raise RuntimeError("Folder Drive tidak bisa dibuka: pastikan folder dibagikan 'Siapa saja yang memiliki link'")
    out = []
    for m in re.finditer(r'id="entry-([A-Za-z0-9_-]+)".*?class="flip-entry-title">(.*?)</div>', r.text, re.S):
        out.append((m.group(1), html.unescape(m.group(2)).strip()))
    return out


def _pub_info_retry(fid, direct, sid):
    tries = 0
    while True:   # Drive menolak sementara -> coba lagi, jangan gagal
        try:
            return _pub_info(fid)
        except Exception as e:
            r = RUNNING.get(sid)
            if (r is not None and r.stop_flag) or not direct:
                raise
            tries += 1
            if tries == 1 or tries % 5 == 0:
                log(f"Info file Drive gagal: {e}. Coba lagi 30 detik (percobaan {tries})", sid)
            time.sleep(30)


def _pick_available(cands, sid):
    """Folder berisi beberapa video: pilih yang bisa diunduh SEKARANG (sudah ada di cache, atau Drive
    tidak menolak). Return (id, info) atau None bila semuanya ditolak."""
    for cid in cands:
        try:
            info = _pub_info(cid)
        except Exception as e:
            log(f"Folder: lewati satu file ({e})", sid)
            continue
        if info["size"] and _find_manual(info["size"]):
            return cid, info                    # sudah ada di cache
        try:
            r = _drive_open(cid, None, 0)
            r.close()
            return cid, info                    # Drive mau melayani
        except _DriveRefused as e:
            log(f"Folder: {info['name']} ditolak Google ({e.kind}) -> coba video lain di folder ini", sid)
        except Exception:
            return cid, info                    # error lain: biar alur normal yang menangani
    return None


def _public_fetch(mode, src, exts, sid, direct, secret=None, pick_id=None):
    import requests
    fid = drive_id(src)
    if not fid:
        raise RuntimeError("Link / ID Google Drive tidak valid")
    info = None
    if mode == "GDriveFolder":
        files = [f for f in _pub_list(fid) if f[1].lower().endswith(exts)]
        if not files:
            raise RuntimeError("Folder Drive kosong / tidak ada file yang cocok / folder belum dibagikan publik")
        bname = "D|" + fid + "|" + ",".join(exts[:2])
        ids = [f[0] for f in files]
        if pick_id and pick_id in ids:
            first = pick_id              # sudah dijatah di rencana acak jadwal
        else:
            first = bag_pick(bname, ids, consume=(sid != "preview")) or random.choice(ids)
        others = [i for i in ids if i != first]
        random.shuffle(others)
        cands = [first] + others
        pick = _pick_available(cands[:8], sid) if (direct and len(files) > 1) else None
        if pick:
            fid, info = pick
            if fid != first and sid != "preview":
                bag_consume(bname, fid)
        else:
            fid = first
    if info is None:
        info = _pub_info_retry(fid, direct, sid)
    name, size = info["name"], info["size"]
    safe = re.sub(r'[\\/:*?"<>|]', "_", name)
    if direct:
        if not size:
            raise RuntimeError("Ukuran file Drive tidak diketahui")
        if not info["range"]:
            log("PERINGATAN: Drive tidak mendukung seek untuk file ini, loop bisa bermasalah", sid)
        return _drive_ready(fid, None, size, info["mime"], safe, name, sid, alt=secret)
    path = os.path.join(CACHE_DIR, f"{fid}_{safe}")
    use_add(path)
    try:
        with DL_LOCK:
            if os.path.exists(path) and size and os.path.getsize(path) == size:
                os.utime(path, None)
                return path
            os.makedirs(CACHE_DIR, exist_ok=True)
            prune_cache(size)
            log(f"Drive: mengunduh {name} ({size / 1024 / 1024:.1f} MB)...", sid)
            tmp = path + ".part"
            r = requests.get(_pub_url(fid), stream=True, timeout=(10, 60))
            if r.status_code >= 400 or (r.headers.get("Content-Type") or "").lower().startswith("text/html"):
                raise RuntimeError(_PUB_ERR)
            with open(tmp, "wb") as fh:
                for chunk in r.iter_content(1024 * 1024):
                    fh.write(chunk)
            os.replace(tmp, path)
    except Exception:
        use_del(path)
        raise
    return path


def drive_fetch(secret, mode, src, exts, sid, direct=False, pick=None):
    if DRIVE_PUBLIC:
        return _public_fetch(mode, src, exts, sid, direct, secret, pick_id=pick)
    from googleapiclient.http import MediaIoBaseDownload
    fid = drive_id(src)
    if not fid:
        raise RuntimeError("Link / ID Google Drive tidak valid")
    drv = get_drive(secret)
    fields = "id,name,size,mimeType"
    if mode == "GDriveFolder":
        files, tok = [], None
        while True:
            r = drv.files().list(
                q=f"'{fid}' in parents and trashed=false",
                fields=f"nextPageToken,files({fields})", pageSize=1000, pageToken=tok,
                supportsAllDrives=True, includeItemsFromAllDrives=True).execute()
            files += r.get("files", [])
            tok = r.get("nextPageToken")
            if not tok:
                break
        files = [f for f in files if f["name"].lower().endswith(exts)]
        if not files:
            raise RuntimeError("Folder Drive kosong / tidak ada file yang cocok / akun tidak punya akses")
        bname = "D|" + fid + "|" + ",".join(exts[:2])
        pid = bag_pick(bname, [x["id"] for x in files], consume=(sid != "preview"))
        f = next((x for x in files if x["id"] == pid), None) or random.choice(files)
    else:
        f = drv.files().get(fileId=fid, fields=fields, supportsAllDrives=True).execute()

    size = int(f.get("size") or 0)
    safe = re.sub(r'[\\/:*?"<>|]', "_", f["name"])
    if direct:
        if not size:
            raise RuntimeError("Ukuran file Drive tidak diketahui (bukan file video biasa?)")
        return _drive_ready(f["id"], secret, size, f.get("mimeType") or "video/mp4", safe, f["name"], sid)
    path = os.path.join(CACHE_DIR, f"{f['id']}_{safe}")
    use_add(path)
    try:
        with DL_LOCK:
            if os.path.exists(path) and size and os.path.getsize(path) == size:
                log(f"Drive: pakai cache {f['name']}", sid)
                os.utime(path, None)
                return path
            os.makedirs(CACHE_DIR, exist_ok=True)
            prune_cache(size)
            log(f"Drive: mengunduh {f['name']} ({size / 1024 / 1024:.0f} MB)...", sid)
            tmp = path + ".part"
            with open(tmp, "wb") as fh:
                dl = MediaIoBaseDownload(
                    fh, drv.files().get_media(fileId=f["id"], supportsAllDrives=True),
                    chunksize=32 * 1024 * 1024)
                done, last = False, -20
                while not done:
                    st, done = dl.next_chunk()
                    p = int(st.progress() * 100) if st else 100
                    if p >= last + 20:
                        log(f"Drive: {f['name']} {p}%", sid)
                        last = p
            os.replace(tmp, path)
    except Exception:
        use_del(path)
        raise
    return path


def calc_duration(s, sid=None):
    """Durasi live (detik): minimal..maksimal acak, lalu dikurangi 0..end_early menit (end stream acak)."""
    lo = max(0, to_int(s.get("hours"), 0)) * 60 + max(0, to_int(s.get("minutes"), 0))
    hi = max(0, to_int(s.get("hours_max"), 0)) * 60 + max(0, to_int(s.get("minutes_max"), 0))
    mins = lo
    if hi > lo:
        mins = random.randint(lo, hi)
    secs = mins * 60
    early = max(0, to_int(s.get("end_early"), 0))                 # maksimal dipotong (menit)
    early_lo = min(early, max(0, to_int(s.get("end_early_min"), 0)))  # minimal dipotong (menit)
    if early and secs > 0:
        cut = random.randint(early_lo * 60, early * 60)
        secs = max(60, secs - cut) if secs > 60 else secs
    if sid and (hi > lo or early):
        log(f"Durasi acak: {secs // 3600}j {secs % 3600 // 60}m {secs % 60}d", sid)
    return secs


def dur_label(v):
    cut = ""
    if v.get("trim_on") and trim_range(v)[1]:
        lo, hi = trim_range(v)
        mark = "\u21bb" if v.get("trim_full") else "\u2702"
        cut = f" {mark}{lo}-{hi}d" if hi > lo else f" {mark}{lo}d"
    if v.get("nonstop"):
        return "nonstop" + cut
    if cut and v.get("trim_stop"):
        return "video habis" + cut
    t = f"{v.get('hours', 0)}j {v.get('minutes', 0)}m"
    if to_int(v.get("hours_max"), 0) * 60 + to_int(v.get("minutes_max"), 0) > \
            to_int(v.get("hours"), 0) * 60 + to_int(v.get("minutes"), 0):
        t += f"-{v.get('hours_max', 0)}j {v.get('minutes_max', 0)}m"
    if to_int(v.get("end_early"), 0):
        e_lo = min(to_int(v.get("end_early_min"), 0), to_int(v["end_early"], 0))
        t += f" -{e_lo}-{v['end_early']}m" if e_lo else f" -{v['end_early']}m"
    return t + cut


def resolve_media(s, kind, exts):
    mode, src = s[kind + "_mode"], s[kind + "_src"]
    if mode.startswith("GDrive"):
        return drive_fetch(s["api"], mode, src, exts, s["id"],
                           direct=(DRIVE_DIRECT and kind == "video"), pick=s.get("_" + kind + "_pick"))
    return pick_file(mode, src, exts, bag=True, pick=s.get("_" + kind + "_pick"))


# ----------------------------------------------------------------- potong awal video
def trim_range(s):
    """(min, maks) detik potong awal; Maks kosong / lebih kecil dari Min = tetap sebesar Min."""
    lo = max(0, to_int(s.get("trim_min"), 0))
    return lo, max(lo, to_int(s.get("trim_max"), 0))


def _keyframes(video, until):
    """Waktu keyframe (detik, dihitung dari awal file) sampai kira-kira detik `until`."""
    name = "ffprobe.exe" if os.name == "nt" else "ffprobe"
    probe = os.path.join(BASE_DIR, name)
    if not os.path.isfile(probe):
        probe = shutil.which("ffprobe")
    if not probe:
        return []
    try:
        out = subprocess.run(
            [probe, "-v", "error", "-select_streams", "v:0", "-read_intervals", f"%+{until}",
             "-show_entries", "packet=pts_time,flags:format=start_time", "-of", "json", video],
            capture_output=True, text=True, timeout=300,
            creationflags=0x08000000 if os.name == "nt" else 0).stdout
        j = json.loads(out)
        t0 = float(j.get("format", {}).get("start_time") or 0)
        return sorted(float(p["pts_time"]) - t0 for p in j.get("packets", [])
                      if "K" in p.get("flags", "") and p.get("pts_time") not in (None, "N/A"))
    except Exception:
        return []


def _run_ffmpeg(cmd, errf, stopped=None):
    """Jalankan ffmpeg sampai selesai (bisa dibatalkan). Return "" bila sukses, selain itu pesan errornya."""
    try:
        with open(errf, "w", encoding="utf-8") as fh:
            proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=fh,
                                    creationflags=0x08000000 if os.name == "nt" else 0)
            while proc.poll() is None:
                if stopped and stopped():
                    proc.kill()
                    proc.wait()
                    break
                time.sleep(0.2)
        with open(errf, encoding="utf-8", errors="replace") as fh:
            err = " | ".join(fh.read().strip().splitlines()[-3:])
        return "" if proc.returncode == 0 else (err or f"kode {proc.returncode}")
    finally:
        try:
            os.remove(errf)
        except OSError:
            pass


def trim_video(video, s, sid=None, stopped=None):
    """Salinan `video` yang dimulai dari detik acak Min..Maks. Return (path, durasi detik), atau None bila
    tidak bisa dipotong (live tetap jalan memakai video utuh). File master tidak diubah."""
    lo, hi = trim_range(s)
    if hi <= 0:
        return None
    ffmpeg = find_ffmpeg()
    dur = _probe_video(video)[3]
    if not dur:
        log("Potong awal dilewati: durasi video tidak terbaca (ffprobe)", sid)
        return None
    if lo > dur - 10:
        log(f"Potong awal dilewati: video hanya {int(dur)} detik, Min potong {lo} detik", sid)
        return None
    hi = min(hi, int(dur) - 10)
    is_url = video.startswith("http://")
    ident = _CACHE_OF_URL.get(video, video) if is_url else os.path.abspath(video)
    bag = f"TRIM|{ident}|{lo}-{hi}"
    exact = bool(s.get("trim_exact"))
    if not exact:
        # tanpa encode: potongan hanya bisa dimulai di keyframe
        inside = [round(k, 3) for k in _keyframes(video, hi + 60) if lo - 0.05 <= k <= hi + 0.05]
        if len(inside) >= (2 if hi > lo else 1):
            start = bag_pick(bag + "|kf", inside)
            codec = ["-c", "copy"]
        else:       # keyframe terlalu jarang: detiknya tidak akan sesuai / tidak berubah-ubah
            exact = True
            log(f"Potong awal: keyframe di detik {lo}-{hi} terlalu jarang, otomatis encode tepat per detik", sid)
    if exact:
        start = bag_pick(bag, range(lo, hi + 1))
        codec = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "8000k", "-bufsize", "16000k",
                 "-pix_fmt", "yuv420p", "-force_key_frames", "expr:gte(t,n_forced*2)",
                 "-c:a", "aac", "-b:a", "128k", "-ar", "44100"]

    full = bool(s.get("trim_full"))
    os.makedirs(CACHE_DIR, exist_ok=True)
    base = os.path.join(CACHE_DIR, f"potong_{uuid.uuid4().hex[:10]}")
    out, whole, listing = base + ".mkv", base + "_utuh.mkv", base + ".txt"
    head = [ffmpeg, "-hide_banner", "-loglevel", "error", "-nostats", "-y"]
    net = ["-reconnect", "1", "-reconnect_streamed", "1", "-reconnect_delay_max", "30"] if is_url else []
    streams = ["-map", "0:v:0", "-map", "0:a:0?"]
    if exact:
        log("Potong awal tepat per detik: sedang encode (bisa beberapa menit)...", sid)
    if not full:
        # +0.001 supaya seek jatuh di keyframe itu, bukan keyframe sebelumnya
        err = _run_ffmpeg(head + net + ["-ss", f"{start + 0.001:.3f}", "-i", video] + streams + codec
                          + ["-avoid_negative_ts", "make_zero", out], base + ".log", stopped)
    else:
        err, source = "", video
        if exact:       # encode utuh sekali, dengan keyframe tiap 1 detik supaya bisa dibelah pas
            forced = codec.index("-force_key_frames") + 1
            codec[forced] = "expr:gte(t,n_forced*1)"
            err = _run_ffmpeg(head + net + ["-i", video] + streams + codec + [whole], base + ".log", stopped)
            source, net = whole, []
        if not err:     # belah dua di detik `start`
            err = _run_ffmpeg(head + net + ["-i", source] + streams + [
                "-c", "copy", "-f", "segment", "-segment_times", f"{max(0.001, start - 0.01):.3f}",
                "-reset_timestamps", "1", base + "_bagian%d.mkv"], base + ".log", stopped)
        parts = [p for p in (base + "_bagian1.mkv", base + "_bagian0.mkv") if os.path.isfile(p)]
        if not err:     # gabung: bagian belakang dulu, lalu bagian depan
            with open(listing, "w", encoding="utf-8") as fh:
                fh.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
            err = _run_ffmpeg(head + ["-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", out],
                              base + ".log", stopped)
        for p in parts + [whole, listing]:
            try:
                os.remove(p)
            except OSError:
                pass
    new_dur = 0 if err else _probe_video(out)[3]
    if not new_dur or (stopped and stopped()):
        try:
            os.remove(out)
        except OSError:
            pass
        if stopped and stopped():
            raise RuntimeError("Dibatalkan")
        log(f"Potong awal gagal, memakai video asli: {err[:200]}", sid)
        return None
    m, d = divmod(int(new_dur), 60)
    extra = f" (detik 0-{start:g} dipindah ke belakang)" if full else ""
    log(f"Potong awal: video dimulai dari detik {start:g}{extra}, panjang {m} menit {d} detik", sid)
    return out, new_dur


# ----------------------------------------------------------------- runner
RUNNING = {}          # rid -> Runner
PREP_MINUTES = 15     # media disiapkan sekian menit sebelum jam jadwal
EVENT_LEAD = 20       # detik: event dibuat sedikit sebelum jam, supaya tayang pas di jamnya
KEY_LOCK = threading.Lock()
KEYS_BUSY = set()     # (api, key) yang sedang dipakai live
ETERNAL_NEXT = {}     # rid live abadi -> waktu paling cepat boleh nyala lagi
PAUSED = set()        # rid live abadi yang di-Stop manual


YT_RETRIES = 5        # retry otomatis (backoff) untuk error 5xx/backendError dari YouTube
STREAM_CACHE = {}     # streamName(key) -> item liveStream, supaya tidak scan ratusan stream tiap start
STREAM_CACHE_LOCK = threading.Lock()


def find_stream(yt, key):
    """Cari liveStream milik channel yang stream key-nya = key. None bila tidak ada.
    Pakai cache + retry supaya tahan HTTP 500 sesaat dari YouTube."""
    with STREAM_CACHE_LOCK:
        cached = STREAM_CACHE.get(key)
    if cached:
        try:
            r = yt.liveStreams().list(part="id,snippet,cdn", id=cached["id"],
                                      maxResults=1).execute(num_retries=YT_RETRIES)
            items = r.get("items", [])
            if items and items[0].get("cdn", {}).get("ingestionInfo", {}).get("streamName") == key:
                return items[0]
        except Exception:
            pass                     # cache tidak valid / gagal -> scan penuh di bawah
        with STREAM_CACHE_LOCK:
            STREAM_CACHE.pop(key, None)
    tok = None
    found = None
    while True:
        r = yt.liveStreams().list(part="id,snippet,cdn", mine=True, maxResults=50,
                                  pageToken=tok).execute(num_retries=YT_RETRIES)
        for it in r.get("items", []):
            k = it.get("cdn", {}).get("ingestionInfo", {}).get("streamName")
            if k:
                with STREAM_CACHE_LOCK:
                    STREAM_CACHE[k] = it
            if k == key and found is None:
                found = it
        if found:
            return found
        tok = r.get("nextPageToken")
        if not tok:
            return None


SAVE_CONF = None      # diisi App: fungsi simpan config.json (dipakai thread runner)
CONF_KEYS_LOCK = threading.Lock()


def add_keys_to_conf(api, new_keys):
    """Tambahkan stream key ke daftar channel (tanpa duplikat) lalu simpan config.json."""
    with CONF_KEYS_LOCK:
        text = get_chan(api)["keys"]
        for k in new_keys:
            if k and k not in parse_keys(text):
                text = (text.rstrip("\n") + "\n" + k).strip("\n")
        CONF.setdefault("chan", {}).setdefault(api, {})["keys"] = text
    if SAVE_CONF:
        try:
            SAVE_CONF()
        except Exception:
            pass


def create_stream_key(yt, api=None):
    """Buat 1 stream RTMP yang bisa dipakai berulang (reusable). Key-nya ikut disimpan ke channel."""
    st = yt.liveStreams().insert(
        part="snippet,cdn,contentDetails",
        body={"snippet": {"title": "plive-" + uuid.uuid4().hex[:6]},
              "cdn": {"frameRate": "variable", "ingestionType": "rtmp", "resolution": "variable"},
              "contentDetails": {"isReusable": True}},
    ).execute()
    if api:
        add_keys_to_conf(api, [st["cdn"]["ingestionInfo"]["streamName"]])
    return st


def list_stream_keys(yt, out=None):
    """Semua stream key reusable yang sudah ada di channel.
    `out` (opsional): list yang diisi bertahap, jadi key yang sudah terkumpul tidak hilang
    walau halaman berikutnya error (mis. HTTP 500 dari YouTube)."""
    out = [] if out is None else out
    tok = None
    while True:
        try:
            r = yt.liveStreams().list(part="id,cdn,contentDetails", mine=True, maxResults=50,
                                      pageToken=tok).execute(num_retries=YT_RETRIES)
        except Exception:
            # Fallback: minta tanpa contentDetails (kadang bagian ini yang bikin backendError)
            r = yt.liveStreams().list(part="id,cdn", mine=True, maxResults=50,
                                      pageToken=tok).execute(num_retries=YT_RETRIES)
        for it in r.get("items", []):
            if it.get("contentDetails", {}).get("isReusable", True):
                k = it.get("cdn", {}).get("ingestionInfo", {}).get("streamName")
                if k and k not in out:
                    out.append(k)
        tok = r.get("nextPageToken")
        if not tok:
            return out


def remove_keys_from_conf(api, gone):
    """Buang stream key yang sudah dihapus dari daftar channel di config.json."""
    gone = set(gone)
    with CONF_KEYS_LOCK:
        text = get_chan(api)["keys"]
        kept = [ln for ln in text.splitlines() if ln.strip() not in gone]
        CONF.setdefault("chan", {}).setdefault(api, {})["keys"] = "\n".join(kept).strip("\n")
    with STREAM_CACHE_LOCK:
        for k in gone:
            STREAM_CACHE.pop(k, None)
    if SAVE_CONF:
        try:
            SAVE_CONF()
        except Exception:
            pass


def delete_all_streams(yt, api, prog):
    """Hapus SEMUA liveStream (stream key) di channel, kecuali yang sedang dipakai live di app ini.
    prog: dict yang diperbarui bertahap -> total, done, skipped, failed, deleted_keys, err, stop.
    Biaya kuota YouTube: delete = 50 unit/stream (default kuota 10.000/hari ~ 200 stream)."""
    items, tok = [], None
    try:
        while not prog.get("stop"):
            prog["phase"] = f"Membaca daftar stream ({len(items)})..."
            r = yt.liveStreams().list(part="id,cdn", mine=True, maxResults=50,
                                      pageToken=tok).execute(num_retries=YT_RETRIES)
            for it in r.get("items", []):
                items.append((it["id"], it.get("cdn", {}).get("ingestionInfo", {}).get("streamName")))
            tok = r.get("nextPageToken")
            if not tok:
                break
    except Exception as e:
        prog["err"] = f"Gagal membaca daftar (lanjut dengan {len(items)} yang terbaca): {e}"
    prog["total"] = len(items)
    for sid_, key in items:
        if prog.get("stop"):
            break
        prog["phase"] = "Menghapus..."
        with KEY_LOCK:
            busy = (api, key) in KEYS_BUSY
        if busy:
            prog["skipped"] += 1
            continue
        try:
            yt.liveStreams().delete(id=sid_).execute(num_retries=YT_RETRIES)
            prog["done"] += 1
            if key:
                prog["deleted_keys"].append(key)
        except Exception as e:
            st = getattr(getattr(e, "resp", None), "status", None)
            msg = str(e)
            if st == 404:
                prog["done"] += 1                 # sudah hilang
                if key:
                    prog["deleted_keys"].append(key)
            elif "quotaExceeded" in msg or "rateLimitExceeded" in msg or "dailyLimitExceeded" in msg:
                prog["err"] = "Kuota YouTube API habis - lanjutkan lagi besok / pakai API lain."
                break
            else:
                prog["failed"] += 1               # mis. stream sedang dipakai broadcast
    return prog


def install_pillow():
    """Pasang Pillow (untuk pratinjau thumbnail JPG) bila belum ada. True kalau siap dipakai."""
    try:
        import PIL  # noqa
        return True
    except ImportError:
        pass
    try:
        exe = sys.executable
        if os.path.basename(exe).lower() == "pythonw.exe":
            exe = os.path.join(os.path.dirname(exe), "python.exe")
        subprocess.run([exe, "-m", "pip", "install", "pillow", "--quiet", "--disable-pip-version-check"],
                       capture_output=True, timeout=240,
                       creationflags=0x08000000 if os.name == "nt" else 0)
        import importlib
        importlib.invalidate_caches()
        import PIL  # noqa
        return True
    except Exception:
        return False


def preview_image(api, mode, src, mw, mh):
    """Ambil gambar thumbnail (lokal / Drive) -> objek PIL yang sudah dikecilkan."""
    if not src:
        raise RuntimeError("Isi sumber thumbnail dulu")
    from_drive = mode.startswith("GDrive")
    if from_drive:
        if not api:
            raise RuntimeError("Pilih Akun / API dulu")
        path = drive_fetch(api, mode, src, IMG_EXT, "preview")
    else:
        path = pick_file(mode, src, IMG_EXT)
        if not path:
            raise RuntimeError("File gambar tidak ditemukan")
    try:
        if not install_pillow():
            raise RuntimeError("Pillow gagal dipasang (cek internet), pratinjau tidak bisa tampil")
        from PIL import Image
        im = Image.open(path)
        im.load()
        size = im.size
        im = im.convert("RGB")
        im.thumbnail((mw, mh))
        kb = os.path.getsize(path) // 1024
        return im, f"{os.path.basename(path)[:40]}  {size[0]}x{size[1]}  {kb} KB" + (
            "  (>2 MB: ditolak YouTube!)" if kb > 2048 else "")
    finally:
        if from_drive:
            use_del(path)


class Runner:
    """Menjalankan satu live (di thread terpisah). s['id'] = id unik runner (rid)."""

    def __init__(self, s):
        self.s = s
        self.proc = None
        self.stop_flag = False
        self.yt = None
        self.bid = None
        self.paths = []
        self.trim_file = None       # salinan video hasil potong awal (dihapus setelah live)
        self.key_slot = None
        self.failed = False
        self.t_live = None          # waktu mulai tayang (untuk panel "Sedang LIVE")
        self.final = "Selesai/Habis Durasi"
        self.tr_args = None         # (judul, deskripsi, tags, kategori) bila Auto Translate aktif
        self.tr_data = None         # (bahasa asli YouTube, {kode: {title, description}})
        self.tr_ready = threading.Event()
        self.time_up = False        # diakhiri oleh pengatur extend
        self.title = ""
        self.requeue = False        # persiapan dibatalkan karena jadwal / pengaturan berubah
        self.done = threading.Event()

    def stop(self):
        self.stop_flag = True
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()

    def send_thumb(self, yt, thumb):
        from googleapiclient.http import MediaFileUpload
        sid = self.s["id"]
        try:
            if os.path.getsize(thumb) > 2 * 1024 * 1024:
                log("PERINGATAN: thumbnail > 2 MB, YouTube menolaknya. Kecilkan gambar (maks 2 MB, JPG/PNG).", sid)
            log("Upload thumbnail...", sid)
            yt.thumbnails().set(videoId=self.bid, media_body=MediaFileUpload(thumb)).execute()
            log("Thumbnail terpasang", sid)
            return True
        except Exception as e:
            log(f"Thumbnail gagal: {e}", sid)
            m = str(e).lower()
            if "custom thumbnail" in m or "forbidden" in m or "403" in m:
                log("Petunjuk: channel harus terverifikasi telepon (YouTube Studio > Setelan > Saluran > "
                    "Kelayakan fitur > fitur tingkat menengah) supaya thumbnail custom bisa dipasang", sid)
            return False

    def wait_schedule(self):
        """Live yang punya jadwal (_sched_at): persiapan (media, judul) boleh duluan, tapi event YouTube
        BARU dibuat saat waktunya tiba. Dipanggil tepat sebelum liveBroadcasts().insert."""
        at = self.s.get("_sched_at")
        if not at:
            return
        go = at - EVENT_LEAD
        if time.time() >= go:
            late = time.time() - at
            if late > 90:
                log(f"TERLAMBAT {int(late // 60)} menit dari jadwal: persiapan video belum selesai pada jamnya "
                    "(naikkan 'prep_minutes' di config.json)", self.s["id"])
            return
        sid = self.s["id"]
        hhmm = dt.datetime.fromtimestamp(at).strftime("%H:%M")
        log(f"Belum waktunya live: persiapan selesai, event YouTube baru dibuat pukul {hhmm}", sid)
        ui_q.put((sid, f"Menunggu jadwal {hhmm}", None))
        while self.s.get("_sched_at") and time.time() < go:      # _sched_at dikosongkan = mulai sekarang
            if self.stop_flag:
                raise RuntimeError("Dibatalkan")
            time.sleep(1)
        ui_q.put((sid, "Menyiapkan...", None))

    def retry_thumb(self, yt, thumb):
        for _ in range(3):
            time.sleep(20)
            if self.stop_flag or RUNNING.get(self.s["id"]) is not self:
                return
            if self.send_thumb(yt, thumb):
                return

    # Auto translate gaya "Live Abadi": YouTube menerima lalu MEMBUANG localizations selama live/upcoming,
    # jadi terjemahan disiapkan saat live berjalan, dipasang SETELAH live complete (VOD), lalu dibaca ulang
    # dari YouTube sebagai bukti. Gagal = dicoba lagi bertahap (hemat kuota: maks 4x update).
    TR_DELAYS = [20, 60, 180, 600, 1800, 3600]
    TR_MAX_PUT = 4

    def _tr_build(self, yt, title, desc):
        s = self.s
        langs = list(s.get("tr_langs") or []) if s.get("tr_on") else []
        return build_localizations(yt, title, desc, langs, s.get("tr_src") or "id", s["id"],
                                   s.get("tr_title", ""), s.get("tr_desc", ""))

    def prepare_translations(self, title, desc):
        """Thread: terjemahkan judul & deskripsi saat live berjalan (tidak memakai kuota update)."""
        sid = self.s["id"]
        try:
            n = len(self.s.get("tr_langs") or []) if self.s.get("tr_on") else 0
            log(f"Auto translate: menerjemahkan ke {n} bahasa (bahasa asli: {self.s.get('tr_src') or 'id'}). "
                "Dipasang ke YouTube setelah live selesai.", sid)
            yt = get_service(self.s["api"], False)
            self.tr_data = self._tr_build(yt, title, desc)
            log(f"Auto translate: {len(self.tr_data[1])} terjemahan siap, menunggu live selesai", sid)
        except Exception as e:
            log(f"Auto translate: persiapan gagal ({e}), dicoba lagi setelah live selesai", sid)
        finally:
            self.tr_ready.set()

    def _tr_read(self, yt):
        items = yt.videos().list(part="snippet,localizations", id=self.bid).execute().get("items", [])
        return items[0] if items else None

    @staticmethod
    def _tr_missing(have, want):
        """Kode yang belum tersimpan di YouTube (kolom judul kosong / beda dari yang dikirim)."""
        have = {k.lower(): v for k, v in (have or {}).items()}
        miss = []
        for code, v in want.items():
            h = have.get(code.lower())
            if not h or not (h.get("title") or "").strip():
                miss.append(code)
            elif h.get("title", "").strip() != v["title"].strip():
                miss.append(code + "!=judul")
        return miss

    def _tr_complete(self, yt):
        items = yt.liveBroadcasts().list(part="status", id=self.bid).execute().get("items", [])
        st = items[0]["status"]["lifeCycleStatus"] if items else ""
        return st.lower() == "complete", st or "tidak diketahui"

    def apply_translations_vod(self, title, desc, tags, cat_id):
        """Thread (setelah live berhenti): tunggu complete -> pasang localizations -> baca ulang sebagai bukti."""
        sid = self.s["id"]
        puts, tries = 0, 0
        try:
            self.tr_ready.wait(timeout=600)
            while True:
                try:
                    yt = get_service(self.s["api"], False)
                    if not self.tr_data or not self.tr_data[1]:
                        self.tr_data = self._tr_build(yt, title, desc)
                    default, loc = self.tr_data
                    if not loc:
                        return log("Auto translate: tidak ada terjemahan yang berhasil dibuat", sid)
                    done, st = self._tr_complete(yt)
                    if not done:
                        why = f"siaran YouTube masih {st}, YouTube membuang kolom sebelum VOD"
                    else:
                        it = self._tr_read(yt)
                        if not it:
                            why = "video belum siap dibaca"
                        else:
                            miss = self._tr_missing(it.get("localizations"), loc)
                            if not miss:
                                return log(f"TERSIMPAN di YouTube: {len(loc)} bahasa terjemahan judul & deskripsi"
                                           + (" (sudah ada, tanpa update ekstra)" if puts == 0 else ""), sid)
                            if puts >= self.TR_MAX_PUT:
                                return log(f"Auto translate: batas {self.TR_MAX_PUT}x update tercapai, belum tersimpan: "
                                           + ", ".join(miss[:8]), sid)
                            sn = it["snippet"]
                            merged = dict(it.get("localizations") or {})
                            merged.update(loc)
                            merged.pop(default, None)
                            yt.videos().update(
                                part="snippet,localizations",
                                body={"id": self.bid,
                                      "snippet": {"title": sn.get("title") or title,
                                                  "description": sn.get("description", desc),
                                                  "categoryId": sn.get("categoryId") or cat_id,
                                                  "tags": sn.get("tags") or tags,
                                                  "defaultLanguage": default,
                                                  "defaultAudioLanguage": default},
                                      "localizations": merged}).execute()
                            puts += 1
                            it2 = self._tr_read(yt)
                            miss2 = self._tr_missing((it2 or {}).get("localizations"), loc)
                            if not miss2:
                                return log(f"TERSIMPAN di YouTube: {len(loc)} bahasa terjemahan judul & deskripsi "
                                           f"(dibaca ulang, update ke-{puts})", sid)
                            why = "YouTube belum menyimpan kolom: " + ", ".join(miss2[:8])
                except Exception as e:
                    why = str(e)[:160]
                    if "quota" in why.lower() or "dailylimit" in why.lower():
                        return log(f"Auto translate berhenti: kuota YouTube API habis ({why})", sid)
                if tries >= len(self.TR_DELAYS):
                    return log(f"Auto translate: belum tersimpan setelah {tries + 1}x cek - {why}", sid)
                wait = self.TR_DELAYS[tries]
                tries += 1
                log(f"Auto translate belum tersimpan ({why}) - cek lagi {wait}s (update {puts}/{self.TR_MAX_PUT})", sid)
                time.sleep(wait)
        except Exception as e:
            log(f"Auto translate gagal: {e}", sid)

    # ---- extend otomatis berdasarkan jumlah penonton
    EXT_CHECK = 60        # detik antar cek penonton selama perpanjangan

    def viewer_count(self, yt):
        """Penonton yang sedang menonton; None bila tidak bisa dibaca."""
        try:
            items = yt.videos().list(part="liveStreamingDetails", id=self.bid).execute().get("items", [])
            if not items:
                return None
            return to_int(items[0].get("liveStreamingDetails", {}).get("concurrentViewers"), 0)
        except Exception as e:
            log(f"Extend: gagal baca jumlah penonton ({str(e)[:120]})", self.s["id"])
            return None

    def _sleep_until(self, at):
        """Tidur sampai waktu `at`. False bila live keburu dihentikan."""
        while time.time() < at:
            if self.stop_flag or self.done.wait(min(1, max(0.01, at - time.time()))):
                return False
        return not (self.stop_flag or self.done.is_set())

    def extend_watch(self, end):
        """Thread: saat durasi habis, perpanjang selama penonton masih cukup (maks ext_rounds putaran),
        lalu akhiri live."""
        s, sid = self.s, self.s["id"]
        minutes = max(1, to_int(s.get("ext_minutes"), 10))
        need = max(1, to_int(s.get("ext_min_viewers"), 2))
        rounds = max(0, to_int(s.get("ext_rounds"), 2))
        yt = None

        def count():
            nonlocal yt
            try:
                yt = yt or get_service(s["api"], False)
            except Exception as e:
                log(f"Extend: API tidak siap ({str(e)[:120]})", sid)
                return None
            return self.viewer_count(yt)

        try:
            if not self._sleep_until(end):
                return
            for n in range(1, rounds + 1):
                seen = count()
                if seen is None and self._sleep_until(time.time() + 15):
                    seen = count()
                if seen is None or seen < need:
                    log("Extend: tidak diperpanjang, " + ("jumlah penonton tidak terbaca" if seen is None
                        else f"penonton {seen} (batas {need})"), sid)
                    break
                end = time.time() + minutes * 60
                log(f"Extend {n}/{rounds}: penonton {seen} -> durasi ditambah {minutes} menit", sid)
                low = 0
                while True:
                    step = min(end, time.time() + self.EXT_CHECK)
                    if not self._sleep_until(step):
                        return
                    if time.time() >= end - 1:
                        break
                    seen = count()
                    if seen is None:
                        continue
                    low = low + 1 if seen < need else 0
                    if low >= 2:       # 2x cek berturut-turut, supaya angka yang turun sesaat tidak memutus live
                        log(f"Extend: penonton tinggal {seen} -> live diakhiri", sid)
                        return self._end_now()
            else:
                if rounds:
                    log(f"Extend: batas {rounds}x perpanjangan tercapai -> live diakhiri", sid)
        except Exception as e:
            log(f"Extend gagal: {e}", sid)
        if not (self.stop_flag or self.done.is_set()):
            self._end_now()

    def _end_now(self):
        self.time_up = True
        while not self.done.is_set():
            p = self.proc
            if p and p.poll() is None:
                p.terminate()
            self.done.wait(1)

    def take_key(self, yt):
        """Ambil 1 stream key yang sedang tidak dipakai live lain.
        Return (key, stream_item atau None). (None, None) = pakai stream baru sekali pakai."""
        s = self.s
        api = s["api"]
        chan = get_chan(api)
        keys = parse_keys(chan["keys"])
        with KEY_LOCK:
            free = [k for k in keys if (api, k) not in KEYS_BUSY]
            if free:
                pk = s.get("_key")
                if pk in free:
                    key = pk             # key yang sudah dijatah di rencana acak jadwal
                else:
                    key = bag_pick("K|" + api, keys, ok=lambda k: (api, k) not in KEYS_BUSY) or random.choice(free)
                KEYS_BUSY.add((api, key))
                self.key_slot = (api, key)
                log(f"Stream key terpilih (acak, {len(keys)} key): ...{key[-4:]}", s["id"])
                return key, None
            if chan.get("keys_auto"):
                log("Key habis/belum ada -> membuat stream key baru otomatis", s["id"])
                st = create_stream_key(yt, api)
                key = st["cdn"]["ingestionInfo"]["streamName"]
                KEYS_BUSY.add((api, key))
                self.key_slot = (api, key)
                return key, st
            if keys:
                log("Semua stream key sedang dipakai -> buat stream baru lewat API", s["id"])
        return None, None

    def run(self):
        s = self.s
        sid = s["id"]
        ui_q.put((sid, "Menyiapkan...", ""))
        try:
            ffmpeg = find_ffmpeg()
            if not ffmpeg:
                raise RuntimeError("ffmpeg tidak ditemukan (taruh ffmpeg.exe di folder app)")
            if not s["api"]:
                raise RuntimeError("Channel belum dipilih")
            cur = pick_api(s["api"])
            if not cur:
                raise RuntimeError(explain_pool(s["api"]))
            log(f"API YouTube: {api_label(cur, s['api'])} ({len(pool(s['api']))} API di channel ini)", sid)

            from googleapiclient.http import MediaFileUpload
            need_drive = (not DRIVE_PUBLIC) and (s["video_mode"].startswith("GDrive") or s["thumb_mode"].startswith("GDrive"))
            yt = self.yt = get_service(s["api"], need_drive)

            video = resolve_media(s, "video", VIDEO_EXT)
            if not video:
                raise RuntimeError("Video tidak ditemukan")
            is_url = video.startswith("http://127.0.0.1")
            if is_url:
                cp = _CACHE_OF_URL.get(video)
                if cp:
                    self.paths.append(cp)   # dilepas (use_del) saat live selesai
            else:
                self.paths.append(video)
            upright = False
            if s.get("vertical"):
                ui_q.put((sid, "Encode vertikal...", ""))
                vert = make_vertical(video, s["vertical"], sid, stopped=lambda: self.stop_flag)
                if vert != video:
                    video, is_url = vert, False
                    use_add(video)
                    self.paths.append(video)
                ui_q.put((sid, "Menyiapkan...", ""))
            elif video_rotation(video):
                # -c copy ke FLV membuang metadata rotasi, jadi video harus di-encode tegak dulu
                ui_q.put((sid, "Menegakkan video...", ""))
                video, is_url = make_vertical(video, "rotate", sid, stopped=lambda: self.stop_flag), False
                use_add(video)
                self.paths.append(video)
                upright = True
                ui_q.put((sid, "Menyiapkan...", ""))
            trimmed_dur = None
            source_name = video     # untuk log: nama file asli, bukan nama salinan potongan
            if s.get("trim_on"):
                ui_q.put((sid, "Potong video...", ""))
                cut = trim_video(video, s, sid, stopped=lambda: self.stop_flag)
                if cut:
                    video, trimmed_dur = cut
                    is_url = False
                    self.trim_file = video
                    use_add(video)
                    self.paths.append(video)
                ui_q.put((sid, "Menyiapkan...", ""))
            thumb = None
            try:
                thumb = resolve_media(s, "thumb", IMG_EXT)
                if thumb:
                    self.paths.append(thumb)
            except Exception as e:
                log(f"Thumbnail tidak bisa diambil (dilewati): {e}", sid)

            title = pick_title(s)
            desc = spin(s["desc"])[:4900]
            tags = build_tags(s["tags"])
            self.title = title
            log(f"Judul: {title}", sid)
            log(f"Video: {urllib.parse.unquote(os.path.basename(source_name))}", sid)
            codecs = probe_codecs(video)
            if codecs:
                if codecs.get("video") != "h264":
                    log(f"PERINGATAN: codec video {codecs.get('video')} (YouTube butuh h264 untuk mode tanpa encode)", sid)
                if codecs.get("audio") != "aac":
                    log(f"PERINGATAN: codec audio {codecs.get('audio')} (disarankan aac)", sid)
            if self.stop_flag:
                raise RuntimeError("Dibatalkan")

            self.wait_schedule()
            if self.stop_flag:
                raise RuntimeError("Dibatalkan")
            start = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=15)).strftime("%Y-%m-%dT%H:%M:%SZ")
            log("Membuat event YouTube...", sid)
            b = yt.liveBroadcasts().insert(
                part="snippet,status,contentDetails",
                body={
                    "snippet": {"title": title, "description": desc, "scheduledStartTime": start},
                    "status": {"privacyStatus": s["privacy"], "selfDeclaredMadeForKids": False},
                    "contentDetails": {
                        "enableAutoStart": True, "enableAutoStop": True,
                        "enableDvr": True, "recordFromStart": True,
                        "monitorStream": {"enableMonitorStream": False},
                    },
                },
            ).execute()
            self.bid = b["id"]

            try:
                yt.videos().update(
                    part="snippet",
                    body={"id": self.bid, "snippet": {
                        "title": title, "description": desc,
                        "categoryId": CATEGORIES.get(s["category"], "1"), "tags": tags}},
                ).execute()
            except Exception as e:
                log(f"Set tags/kategori gagal (dilewati): {e}", sid)

            thumb_ok = True
            if thumb:
                thumb_ok = self.send_thumb(yt, thumb)

            st = None
            try:
                use_key, st = self.take_key(yt)
            except Exception as e:
                log(f"Gagal menyiapkan stream key ({e}) -> buat stream baru", sid)
                use_key = None
            if use_key and not st:
                log("Memakai stream key dari daftar channel...", sid)
                try:
                    st = find_stream(yt, use_key)
                except Exception as e:
                    log(f"Gagal mencari stream key ({str(e)[:120]}) -> buat stream baru", sid)
                    st = None
                if not st:
                    log("Stream key tidak ditemukan di channel ini -> buat stream baru", sid)
                    with KEY_LOCK:
                        KEYS_BUSY.discard(self.key_slot)
                        self.key_slot = None
            if not st:
                log("Membuat live stream RTMP...", sid)
                st = yt.liveStreams().insert(
                    part="snippet,cdn,contentDetails",
                    body={
                        "snippet": {"title": f"stream-{sid[:6]}"},
                        "cdn": {"frameRate": "variable", "ingestionType": "rtmp", "resolution": "variable"},
                        "contentDetails": {"isReusable": False},
                    },
                ).execute()
            info = st["cdn"]["ingestionInfo"]
            key = info["streamName"]
            url = f"{info['ingestionAddress']}/{key}"
            ui_q.put((sid, "Menyiapkan...", key))

            log("Bind stream ke event...", sid)
            yt.liveBroadcasts().bind(id=self.bid, part="id,contentDetails", streamId=st["id"]).execute()

            if self.stop_flag:
                raise RuntimeError("Dibatalkan")

            total = None
            if not s["nonstop"]:
                dur = calc_duration(s, sid)
                if dur > 0:
                    total = dur
            play_once = bool(trimmed_dur and s.get("trim_stop") and not s["nonstop"])
            if play_once:
                total = trimmed_dur     # menggantikan Durasi / End stream / Extend
                log("Live akan selesai saat video habis (pengaturan Durasi tidak dipakai)", sid)
            t_live = time.time()
            self.t_live = t_live
            flags = 0x08000000 if os.name == "nt" else 0  # CREATE_NO_WINDOW
            quick_fails = 0
            first = True
            extend = bool(s.get("ext_on")) and total is not None and not play_once
            while not self.time_up:
                cmd = [ffmpeg, "-hide_banner", "-loglevel", "warning", "-re", "-stream_loop", "-1"]
                if is_url:
                    cmd += ["-reconnect", "1", "-reconnect_streamed", "1", "-reconnect_on_network_error", "1",
                            "-reconnect_on_http_error", "4xx,5xx", "-reconnect_delay_max", "30"]
                cmd += ["-i", video]
                if total is not None and not extend:
                    cmd += ["-t", str(max(10, int(total - (time.time() - t_live))))]
                cmd += ["-c", "copy", "-f", "flv", url]
                t_run = time.time()
                self.proc = subprocess.Popen(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL,
                                             text=True, creationflags=flags)
                if first:
                    log("ffmpeg jalan, stream dikirim ke YouTube (" + ("video vertikal dari cache" if s.get("vertical")
                        else "video ditegakkan dari cache" if upright else "video asli, tanpa encode") + ")", sid)
                    ui_q.put((sid, "LIVE", None))
                    if extend:
                        threading.Thread(target=self.extend_watch, args=(t_live + total,), daemon=True).start()
                    if tr_active(s):
                        self.tr_args = (title, desc, tags, CATEGORIES.get(s["category"], "1"))
                        threading.Thread(target=self.prepare_translations, daemon=True,
                                         args=self.tr_args[:2]).start()
                    if thumb and not thumb_ok:
                        threading.Thread(target=self.retry_thumb, args=(yt, thumb), daemon=True).start()
                    first = False
                else:
                    log("ffmpeg dijalankan ulang, stream tersambung kembali ke YouTube", sid)
                for line in self.proc.stderr:
                    line = line.strip()
                    if line:
                        log(f"ffmpeg: {line}", sid)
                code = self.proc.wait()
                log(f"ffmpeg berhenti (kode {code})", sid)
                if self.stop_flag or self.time_up:
                    break
                if total is not None and not extend and time.time() - t_live >= total - 5:
                    break   # durasi yang dijadwalkan sudah habis
                # berhenti tak terduga (jaringan / Drive / RTMP putus): sambung lagi otomatis
                if time.time() - t_run < 30:
                    quick_fails += 1
                else:
                    quick_fails = 0
                if quick_fails >= 20:
                    raise RuntimeError("ffmpeg terus gagal start (20x berturut-turut), live dihentikan")
                wait = min(3 * (quick_fails + 1), 30)
                log(f"Live tidak dihentikan: menyambung ulang dalam {wait} detik...", sid)
                for _ in range(wait):
                    if self.stop_flag or self.time_up:
                        break
                    time.sleep(1)
                if self.stop_flag:
                    break
            self.finish()
        except Exception as e:
            if self.requeue:
                log("Persiapan diulang karena jadwal / pengaturan berubah", sid)
            else:
                self.failed = True
                self.final = "Error"
                log(f"ERROR: {e}", sid)
            self.finish()
        finally:
            self.done.set()
            for p in self.paths:
                use_del(p)
            if self.trim_file:
                try:
                    os.remove(self.trim_file)
                except OSError:
                    pass
            if self.key_slot:
                with KEY_LOCK:
                    KEYS_BUSY.discard(self.key_slot)
            if s.get("_eternal"):
                # live abadi: scheduler akan menyalakan lagi setelah jeda singkat
                ETERNAL_NEXT[sid] = time.time() + (120 if self.failed else 20)
            RUNNING.pop(sid, None)
            ui_q.put((sid, self.final, ""))  # setelah RUNNING dibersihkan, supaya tabel ikut segar

    def finish(self):
        if self.yt and self.bid:
            try:
                self.yt.liveBroadcasts().transition(
                    broadcastStatus="complete", id=self.bid, part="status").execute()
            except Exception:
                pass
            if self.tr_args:
                threading.Thread(target=self.apply_translations_vod, daemon=True, args=self.tr_args).start()


def launch(s, tag=None, extra=None):
    """Jalankan sesi. tag=None -> rid = id sesi (1 instance). tag diisi -> instance tambahan
    (untuk mode acak harian, boleh beberapa live dari sesi yang sama sekaligus)."""
    rid = s["id"] if tag is None else f"{s['id']}:{tag}"
    if rid in RUNNING:
        log("Sesi masih berjalan", s["id"])
        return None
    c = dict(s)
    c["id"] = rid
    if extra:
        c.update(extra)
    r = Runner(c)
    RUNNING[rid] = r
    threading.Thread(target=r.run, daemon=True).start()
    return rid


def launch_many(s, tag=None, extra=None):
    """Nyalakan sesi sebanyak s['copies'] live sekaligus (tiap live memakai 1 stream key berbeda)."""
    n = max(1, min(50, to_int(s.get("copies"), 1)))
    if n == 1:
        return launch(s, tag=tag, extra=extra)
    base = tag or uuid.uuid4().hex[:4]
    log(f"Memulai {n} live serentak", s["id"])

    def go():
        for i in range(n):
            launch(s, tag=f"{base}x{i + 1}", extra=extra)
            time.sleep(2)  # jeda kecil supaya panggilan API tidak menumpuk
    threading.Thread(target=go, daemon=True).start()


def children(sid):
    """Semua rid yang berasal dari sesi sid (instance utama + instance acak harian)."""
    return [r for r in list(RUNNING) if r == sid or r.startswith(sid + ":")]


# ----------------------------------------------------------------- dialog
class ThumbPreview(ttk.LabelFrame):
    """Panel pratinjau thumbnail (File / Folder acak / Google Drive)."""
    MAXW, MAXH = 320, 180

    def __init__(self, parent, get_src):
        super().__init__(parent, text="Pratinjau thumbnail", padding=6)
        self.get_src = get_src   # -> (api, mode, src)
        self.photo = None
        self.q = queue.Queue()
        self.busy = False
        self.lbl = ttk.Label(self, text="(belum ada gambar)", foreground=MUTED,
                             width=44, anchor="center")
        self.lbl.pack()
        self.msg = ttk.Label(self, text="", foreground=MUTED, wraplength=320, justify="left")
        self.msg.pack(anchor="w", pady=(4, 0))
        ttk.Button(self, text="Lihat / Acak ulang", command=self.load).pack(anchor="w", pady=(4, 0))

    def auto(self):
        try:
            api, mode, src = self.get_src()
            if mode == "File" and os.path.isfile(src):
                self.load()
        except Exception:
            pass

    def load(self):
        if self.busy:
            return
        api, mode, src = self.get_src()
        self.busy = True
        self.msg.config(text="Memuat...")

        def work():
            try:
                self.q.put(("ok",) + preview_image(api, mode, src, self.MAXW, self.MAXH))
            except Exception as e:
                self.q.put(("err", str(e), ""))
        threading.Thread(target=work, daemon=True).start()
        self.after(200, self.poll)

    def poll(self):
        try:
            kind, a, b = self.q.get_nowait()
        except queue.Empty:
            return self.after(200, self.poll)
        self.busy = False
        try:
            if kind == "ok":
                from PIL import ImageTk
                self.photo = ImageTk.PhotoImage(a)
                self.lbl.config(image=self.photo, text="", width=0)
                self.msg.config(text=b)
            else:
                self.msg.config(text="Gagal: " + a)
        except tk.TclError:
            pass


class LangDialog(tk.Toplevel):
    """Pilih bahasa terjemahan (centang), dengan tombol pintas Populer / RPM Tinggi."""

    def __init__(self, parent, selected):
        super().__init__(parent)
        self.title("Pilih Bahasa Terjemahan")
        self.transient(parent)
        self.grab_set()
        self.bind("<Escape>", lambda e: self.destroy())
        self.result = None
        self.vars = {c: tk.BooleanVar(value=c in (selected or [])) for _, c in LANGS}
        f = ttk.Frame(self, padding=8)
        f.pack(fill="both", expand=True)
        bf = ttk.Frame(f)
        bf.pack(fill="x", pady=(0, 6))
        for text, codes in (("Pilih Semua", [c for _, c in LANGS]), ("Centang Bahasa Populer", LANG_POPULAR),
                            ("Centang Bahasa RPM Tinggi", LANG_RPM), ("Clear Pilihan", [])):
            ttk.Button(bf, text=text, command=lambda cs=codes: self.setall(cs)).pack(
                side="left", padx=2, expand=True, fill="x")
        g = ttk.Frame(f)
        g.pack(fill="both", expand=True)
        cols = 8
        for i, (name, code) in enumerate(LANGS):
            ttk.Checkbutton(g, text=f"{name} ({code})", variable=self.vars[code], command=self.upd
                            ).grid(row=i // cols, column=i % cols, sticky="w", padx=6, pady=1)
        self.info = ttk.Label(f, foreground=MUTED)
        self.info.pack(anchor="w", pady=(6, 0))
        ttk.Label(f, foreground=MUTED, wraplength=760, justify="left", text=(
            "Judul & deskripsi diterjemahkan otomatis (Google Translate) lalu dipasang ke live sebagai "
            "terjemahan YouTube SETELAH live selesai (YouTube membuang terjemahan selama masih live). Bahasa yang "
            "tidak dikenal YouTube dilewati otomatis. Kuota API: kira-kira 50 unit per live untuk semua bahasa "
            "sekaligus (1 panggilan update), lalu dibaca ulang untuk memastikan tersimpan.")
        ).pack(anchor="w", pady=(2, 0))
        bb = ttk.Frame(f)
        bb.pack(anchor="e", pady=(8, 0))
        ttk.Button(bb, text="OK", style="Accent.TButton", command=self.ok).pack(side="left", padx=4)
        ttk.Button(bb, text="Batal", command=self.destroy).pack(side="left")
        self.upd()
        fit_dialog(self)
        self.wait_window()

    def setall(self, codes):
        for c, v in self.vars.items():
            v.set(c in codes)
        self.upd()

    def chosen(self):
        return [c for _, c in LANGS if self.vars[c].get()]

    def upd(self):
        self.info.config(text=f"{len(self.chosen())} dari {len(LANGS)} bahasa dipilih")

    def ok(self):
        self.result = self.chosen()
        self.destroy()


class TranslateRow(ttk.Frame):
    """Baris ringkas Auto Translate: centang + bahasa asli + tombol 'Pilih bahasa...'."""

    def __init__(self, parent, on=False, src="id", langs=(), man_t="", man_d=""):
        super().__init__(parent)
        self.on = tk.BooleanVar(value=bool(on))
        self.langs = [c for _, c in LANGS if c in (langs or [])]
        self.src = tk.StringVar(value=LANG_LABEL.get(src or "id", LANG_LABEL["id"]))
        ttk.Checkbutton(self, variable=self.on,
                        text="Auto Translate Multi Bahasa (judul & deskripsi)").grid(row=0, column=0, columnspan=4, sticky="w")
        ttk.Label(self, text="Bahasa asli:").grid(row=1, column=0, sticky="w", pady=(2, 0))
        ttk.Combobox(self, textvariable=self.src, values=list(LANG_LABEL.values()), state="readonly",
                     width=18).grid(row=1, column=1, sticky="w", padx=4, pady=(2, 0))
        ttk.Button(self, text="Pilih bahasa...", command=self.pick).grid(row=1, column=2, padx=4, pady=(2, 0))
        self.info = ttk.Label(self, foreground=MUTED)
        self.info.grid(row=1, column=3, sticky="w", pady=(2, 0))
        # Cadangan manual per negara (format sama dengan Live Abadi): dipakai bila Google Translate error
        ttk.Label(self, text="Judul per negara", font=("Segoe UI", 9, "bold")).grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(8, 0))
        ttk.Label(self, foreground=MUTED, text="format ### \U0001F1FA\U0001F1F8 USA + spintax \u00b7 cadangan bila auto translate error"
                  ).grid(row=2, column=2, columnspan=2, sticky="w", pady=(8, 0))
        self.man_t = ScrolledText(self, height=5, width=70, wrap="word", undo=True)
        self.man_t.grid(row=3, column=0, columnspan=4, sticky="ew")
        self.man_t.insert("1.0", man_t or "")
        ttk.Label(self, text="Deskripsi per negara", font=("Segoe UI", 9, "bold")).grid(
            row=4, column=0, columnspan=2, sticky="w", pady=(8, 0))
        ttk.Label(self, foreground=MUTED, text="format sama \u00b7 bahasa ikut negara"
                  ).grid(row=4, column=2, columnspan=2, sticky="w", pady=(8, 0))
        self.man_d = ScrolledText(self, height=5, width=70, wrap="word", undo=True)
        self.man_d.grid(row=5, column=0, columnspan=4, sticky="ew")
        self.man_d.insert("1.0", man_d or "")
        ttk.Label(self, foreground=MUTED, wraplength=640, justify="left", text=(
            "Blok manual dipakai langsung bila terjemahan otomatis gagal (HTTP error), dan untuk negara yang "
            "ditulis di sini walau tidak dicentang di daftar bahasa. Judul & deskripsi dipasangkan lewat nama/bahasa "
            "negara. Kosong = hanya auto translate.")).grid(row=6, column=0, columnspan=4, sticky="w", pady=(2, 0))
        self.upd()

    def pick(self):
        dlg = LangDialog(self.winfo_toplevel(), self.langs)
        if dlg.result is not None:
            self.langs = dlg.result
            if self.langs:
                self.on.set(True)
            self.upd()

    def upd(self):
        n = len(self.langs)
        self.info.config(text=f"{n} bahasa dipilih" if n else "belum ada bahasa dipilih",
                         foreground=SUCCESS if n else DANGER)

    def src_code(self):
        v = self.src.get()
        m = re.search(r"\(([^)]+)\)\s*$", v)
        return m.group(1) if m else "id"

    def get(self):
        return {"tr_on": bool(self.on.get()), "tr_src": self.src_code(), "tr_langs": list(self.langs),
                "tr_title": self.man_t.get("1.0", "end-1c").strip(),
                "tr_desc": self.man_d.get("1.0", "end-1c").strip()}


def trim_row(parent, v):
    """Baris centang 'potong awal' + Min/Maks detik, dipakai Sesi Stream dan Mode Acak Harian."""
    top = ttk.Frame(parent)
    top.pack(anchor="w")
    ttk.Checkbutton(top, text="Potong awal acak", variable=v["on"]).pack(side="left", padx=(0, 12))
    for key, text in (("min", "Min"), ("max", "Maks")):
        ttk.Label(top, text=text).pack(side="left", padx=(0, 4))
        ttk.Spinbox(top, from_=0, to=3600, textvariable=v[key], width=5).pack(side="left")
        ttk.Label(top, text="detik").pack(side="left", padx=(2, 12))
    opt = ttk.Frame(parent)
    opt.pack(anchor="w", pady=(3, 0))
    ttk.Checkbutton(opt, text="Selesai saat video habis", variable=v["stop"]).pack(side="left", padx=(0, 12))
    ttk.Checkbutton(opt, text="Tepat per detik (encode ulang, lebih berat)", variable=v["exact"]).pack(side="left")
    ttk.Checkbutton(parent, text="Tetap full durasi (bagian depan dipindah ke belakang)", variable=v["full"]
                    ).pack(anchor="w", pady=(3, 0))


def trim_values(v):
    """Nilai baris potong awal; Maks tidak boleh lebih kecil dari Min."""
    def num(var):
        try:
            return max(0, to_int(var.get(), 0))
        except tk.TclError:
            return 0
    lo = num(v["min"])
    return {"trim_on": bool(v["on"].get()), "trim_min": lo, "trim_max": max(lo, num(v["max"])),
            "trim_stop": bool(v["stop"].get()), "trim_exact": bool(v["exact"].get()),
            "trim_full": bool(v["full"].get())}


class ContentForm(ttk.Frame):
    """Isi live untuk Mode Acak Harian: Judul, Deskripsi, Video, Thumbnail, Kategori, Tags, Privasi,
    Durasi, Live serentak, Translate. Kolom kosong / '(ikut sesi)' = ikut sesi yang dicentang
    'Ikut Mode Acak Harian'."""

    def __init__(self, parent, api, d):
        super().__init__(parent)
        pad = {"padx": 6, "pady": 3}
        self.api = api
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=1)
        self.vm = tk.StringVar(value=d.get("c_video_mode", "RandomFromFolder"))
        self.vs = tk.StringVar(value=d.get("c_video_src", ""))
        self.tm = tk.StringVar(value=d.get("c_thumb_mode", "RandomFromFolder"))
        self.ts = tk.StringVar(value=d.get("c_thumb_src", ""))
        self.cat = tk.StringVar(value=d.get("c_category", FOLLOW))
        self.tags = tk.StringVar(value=d.get("c_tags", ""))
        self.priv = tk.StringVar(value=d.get("c_privacy", FOLLOW))
        self.dur_on = tk.BooleanVar(value=bool(d.get("c_dur_on")))
        self.hh = tk.IntVar(value=to_int(d.get("c_hours"), 1))
        self.mm = tk.IntVar(value=to_int(d.get("c_minutes"), 0))
        self.nonstop = tk.BooleanVar(value=bool(d.get("c_nonstop")))
        self.copies = tk.IntVar(value=max(0, to_int(d.get("c_copies"), 0)))
        self.hh_max = tk.IntVar(value=max(0, to_int(d.get("c_hours_max"), 0)))
        self.mm_max = tk.IntVar(value=max(0, to_int(d.get("c_minutes_max"), 0)))
        self.ee_min = tk.IntVar(value=max(0, to_int(d.get("c_end_early_min"), 0)))
        self.ee_max = tk.IntVar(value=max(0, to_int(d.get("c_end_early"), 0)))
        self.tr_cut = {"on": tk.BooleanVar(value=bool(d.get("c_trim_on"))),
                       "min": tk.IntVar(value=max(0, to_int(d.get("c_trim_min"), 10))),
                       "max": tk.IntVar(value=max(0, to_int(d.get("c_trim_max"), 20))),
                       "stop": tk.BooleanVar(value=bool(d.get("c_trim_stop", True))),
                       "exact": tk.BooleanVar(value=bool(d.get("c_trim_exact"))),
                       "full": tk.BooleanVar(value=bool(d.get("c_trim_full")))}
        r = 0
        ttk.Label(self, foreground=MUTED, wraplength=620, justify="left", text=(
            "Diisi di sini = dipakai di SEMUA live Mode Acak Harian. Kolom yang dikosongkan mengikuti sesi di daftar "
            "utama yang dicentang 'Ikut Mode Acak Harian'. Kalau tidak ada sesi yang dicentang, isi minimal Video "
            "di sini. Spintax {a|b|c} bisa dipakai; Judul boleh beberapa baris (dipilih acak tiap live).")
        ).grid(row=r, column=0, columnspan=4, sticky="w", **pad)
        r += 1
        ttk.Label(self, text="Judul").grid(row=r, column=0, sticky="nw", **pad)
        self.title_box = ScrolledText(self, height=3, width=60, wrap="word", undo=True)
        self.title_box.insert("1.0", d.get("c_title", ""))
        self.title_box.edit_reset()
        self.title_box.grid(row=r, column=1, columnspan=3, sticky="ew", **pad)
        r += 1
        ttk.Label(self, text="Deskripsi").grid(row=r, column=0, sticky="nw", **pad)
        self.desc_box = ScrolledText(self, height=6, width=60, wrap="word", undo=True)
        self.desc_box.insert("1.0", d.get("c_desc", ""))
        self.desc_box.edit_reset()
        self.desc_box.grid(row=r, column=1, columnspan=3, sticky="ew", **pad)
        r += 1
        media_row(self, r, "Video", self.vm, self.vs, "video", pad)
        r += 1
        media_row(self, r, "Thumbnail", self.tm, self.ts, "img", pad)
        r += 1
        ttk.Label(self, text="Kategori").grid(row=r, column=0, sticky="w", **pad)
        ttk.Combobox(self, textvariable=self.cat, values=[FOLLOW] + list(CATEGORIES), state="readonly"
                     ).grid(row=r, column=1, columnspan=3, sticky="ew", **pad)
        r += 1
        ttk.Label(self, text="Tags (koma)").grid(row=r, column=0, sticky="w", **pad)
        ttk.Entry(self, textvariable=self.tags).grid(row=r, column=1, columnspan=3, sticky="ew", **pad)
        r += 1
        ttk.Label(self, text="Privasi").grid(row=r, column=0, sticky="w", **pad)
        ttk.Combobox(self, textvariable=self.priv, values=[FOLLOW, "public", "unlisted", "private"],
                     state="readonly", width=14).grid(row=r, column=1, sticky="w", **pad)
        r += 1
        ttk.Label(self, text="Durasi").grid(row=r, column=0, sticky="w", **pad)
        df = ttk.Frame(self)
        df.grid(row=r, column=1, columnspan=3, sticky="w", **pad)
        ttk.Checkbutton(df, text="Atur di sini", variable=self.dur_on).pack(side="left", padx=(0, 8))
        ttk.Spinbox(df, from_=0, to=48, textvariable=self.hh, width=4).pack(side="left")
        ttk.Label(df, text="jam").pack(side="left", padx=(2, 8))
        ttk.Spinbox(df, from_=0, to=59, textvariable=self.mm, width=4).pack(side="left")
        ttk.Label(df, text="menit").pack(side="left", padx=(2, 8))
        ttk.Checkbutton(df, text="Nonstop", variable=self.nonstop).pack(side="left")
        ttk.Label(df, foreground=MUTED, text="  (tidak dicentang = durasi ikut sesi)").pack(side="left")
        r += 1
        ttk.Label(self, text="Durasi maksimum").grid(row=r, column=0, sticky="w", **pad)
        dm = ttk.Frame(self)
        dm.grid(row=r, column=1, columnspan=3, sticky="w", **pad)
        ttk.Spinbox(dm, from_=0, to=48, textvariable=self.hh_max, width=4).pack(side="left")
        ttk.Label(dm, text="jam").pack(side="left", padx=(2, 8))
        ttk.Spinbox(dm, from_=0, to=59, textvariable=self.mm_max, width=4).pack(side="left")
        ttk.Label(dm, text="menit").pack(side="left", padx=(2, 8))
        ttk.Label(dm, foreground=MUTED, text="  durasi diacak antara Min dan Maks (0 = tetap sebesar Min)").pack(side="left")
        r += 1
        ttk.Label(self, text="End stream lebih awal").grid(row=r, column=0, sticky="w", **pad)
        ef = ttk.Frame(self)
        ef.grid(row=r, column=1, columnspan=3, sticky="w", **pad)
        ttk.Label(ef, text="Min").pack(side="left", padx=(0, 4))
        ttk.Spinbox(ef, from_=0, to=600, textvariable=self.ee_min, width=4).pack(side="left")
        ttk.Label(ef, text="menit").pack(side="left", padx=(2, 12))
        ttk.Label(ef, text="Maks").pack(side="left", padx=(0, 4))
        ttk.Spinbox(ef, from_=0, to=600, textvariable=self.ee_max, width=4).pack(side="left")
        ttk.Label(ef, text="menit").pack(side="left", padx=(2, 8))
        ttk.Label(ef, foreground=MUTED, text="  ikut centang 'Atur di sini'. Contoh 1 jam, Min 5 Maks 10 -> berakhir menit 50-55"
                  ).pack(side="left")
        r += 1
        ttk.Label(self, text="Potong awal video").grid(row=r, column=0, sticky="nw", **pad)
        tf = ttk.Frame(self)
        tf.grid(row=r, column=1, columnspan=3, sticky="w", **pad)
        trim_row(tf, self.tr_cut)
        ttk.Label(tf, foreground=MUTED, text="(tidak dicentang = ikut sesi)").pack(anchor="w")
        r += 1
        ttk.Label(self, text="Live serentak").grid(row=r, column=0, sticky="w", **pad)
        cf = ttk.Frame(self)
        cf.grid(row=r, column=1, columnspan=3, sticky="w", **pad)
        ttk.Spinbox(cf, from_=0, to=50, textvariable=self.copies, width=4).pack(side="left")
        ttk.Label(cf, foreground=MUTED, text="  live per event (0 = ikut sesi); tiap live butuh 1 stream key berbeda"
                  ).pack(side="left")
        r += 1
        self.tr = TranslateRow(self, d.get("tr_on"), d.get("tr_src", "id"), d.get("tr_langs"), d.get("tr_title", ""), d.get("tr_desc", ""))
        self.tr.grid(row=r, column=0, columnspan=4, sticky="w", **pad)
        self.tp = ThumbPreview(self, lambda: (self.api, self.tm.get(), self.ts.get().strip()))
        self.tp.grid(row=1, column=4, rowspan=8, sticky="n", padx=8, pady=3)
        self.ts.trace_add("write", lambda *_: self.after(500, self.tp.auto))

    def get(self):
        out = {
            "c_title": self.title_box.get("1.0", "end-1c").strip(),
            "c_desc": self.desc_box.get("1.0", "end-1c").strip(),
            "c_video_mode": self.vm.get(), "c_video_src": self.vs.get().strip(),
            "c_thumb_mode": self.tm.get(), "c_thumb_src": self.ts.get().strip(),
            "c_category": self.cat.get(), "c_tags": self.tags.get().strip(), "c_privacy": self.priv.get(),
            "c_dur_on": bool(self.dur_on.get()), "c_hours": max(0, to_int(self.hh.get(), 0)),
            "c_minutes": max(0, to_int(self.mm.get(), 0)), "c_nonstop": bool(self.nonstop.get()),
            "c_copies": max(0, min(50, to_int(self.copies.get(), 0))),
            "c_hours_max": max(0, to_int(self.hh_max.get(), 0)),
            "c_minutes_max": max(0, to_int(self.mm_max.get(), 0)),
            "c_end_early": max(0, to_int(self.ee_max.get(), 0)),
        }
        out["c_end_early_min"] = min(max(0, to_int(self.ee_min.get(), 0)), out["c_end_early"])
        out.update({"c_" + k: v for k, v in trim_values(self.tr_cut).items()})
        out.update(self.tr.get())
        return out


class SessionDialog(tk.Toplevel):
    STR_KEYS = ("channel", "api", "title_mode", "title_src", "video_mode", "video_src",
                "thumb_mode", "thumb_src", "category", "tags", "start", "privacy")

    def __init__(self, parent, accounts, data, is_new=False, slot_note=""):
        super().__init__(parent)
        self.title("Sesi Stream" + (f" - jam {data['start']}" if slot_note else ""))
        self.switch_api = None
        self._cur_api = data.get("api", "")
        self.transient(parent)
        self.grab_set()
        self.bind("<Escape>", lambda e: self.destroy())
        self.result = None
        self.data = dict(data)
        d = self.data
        foot = ttk.Frame(self, style="Foot.TFrame", padding=(20, 12))
        foot.pack(side="bottom", fill="x")
        sc = ScrollFrame(self)
        sc.pack(fill="both", expand=True)
        f = sc.body
        f.columnconfigure(0, weight=1)

        self.v = {k: tk.StringVar(value=str(d[k])) for k in self.STR_KEYS}
        self.v["hours"] = tk.IntVar(value=int(d["hours"]))
        self.v["minutes"] = tk.IntVar(value=int(d["minutes"]))
        self.v["nonstop"] = tk.BooleanVar(value=bool(d["nonstop"]))
        self.v["copies"] = tk.IntVar(value=max(1, to_int(d.get("copies"), 1)))
        self.v["hours_max"] = tk.IntVar(value=max(0, to_int(d.get("hours_max"), 0)))
        self.v["minutes_max"] = tk.IntVar(value=max(0, to_int(d.get("minutes_max"), 0)))
        self.v["end_early"] = tk.IntVar(value=max(0, to_int(d.get("end_early"), 0)))
        self.v["end_early_min"] = tk.IntVar(value=max(0, to_int(d.get("end_early_min"), 0)))
        for k, dv in (("min_ev", 0), ("max_ev", 0), ("shift", 0), ("per_hour", 1), ("jitter", 0),
                      ("ext_minutes", 10), ("ext_min_viewers", 2), ("ext_rounds", 2)):
            self.v[k] = tk.IntVar(value=max(0, to_int(d.get(k), dv)))
        self.v["ext_on"] = tk.BooleanVar(value=bool(d.get("ext_on")))
        self.v["vertical"] = tk.StringVar(value=VERT_STYLES[1 if d.get("vertical") else 0][1])

        # ---------- komponen tampilan: kartu bagian + label + petunjuk
        row = [0]

        def card(icon, title, desc, color):
            outer = tk.Frame(f, bg=P["bg"], highlightthickness=1, highlightbackground=P["border"])
            outer.grid(row=row[0], column=0, sticky="ew", pady=6)
            row[0] += 1
            tk.Frame(outer, bg=color, width=4).pack(side="left", fill="y")
            inner = ttk.Frame(outer, padding=(16, 12, 16, 14))
            inner.pack(side="left", fill="both", expand=True)
            head = ttk.Frame(inner)
            head.pack(fill="x", pady=(0, 8))
            tk.Label(head, text=icon, font=F(13, True), fg=color, bg=blend(P["bg"], color, 0.2),
                     width=3, pady=3).pack(side="left", padx=(0, 12))
            tx = ttk.Frame(head)
            tx.pack(side="left", fill="x")
            ttk.Label(tx, text=title, font=F(12, True)).pack(anchor="w")
            ttk.Label(tx, text=desc, style="Muted.TLabel", wraplength=780, justify="left").pack(anchor="w")
            ttk.Separator(inner).pack(fill="x", pady=(0, 6))
            body = ttk.Frame(inner)
            body.pack(fill="x")
            body.columnconfigure(1, weight=1)
            body.columnconfigure(0, minsize=150)
            return body

        def lab(body, r, text, sub="", top=False):
            fr = ttk.Frame(body)
            fr.grid(row=r, column=0, sticky="nw" if top else "w", padx=(0, 14), pady=5)
            ttk.Label(fr, text=text, font=F(10, True)).pack(anchor="w")
            if sub:
                ttk.Label(fr, text=sub, foreground=MUTED, font=F(8)).pack(anchor="w")

        def hint(body, r, text, col=1, span=3, wrap=640):
            ttk.Label(body, text=text, foreground=MUTED, font=F(9), wraplength=wrap, justify="left"
                      ).grid(row=r, column=col, columnspan=span, sticky="w", pady=(0, 6))

        # ---------- judul halaman
        hd = ttk.Frame(f)
        hd.grid(row=row[0], column=0, sticky="ew", pady=(0, 4))
        row[0] += 1
        ttk.Label(hd, text="Sesi Stream", font=F(17, True)).pack(anchor="w")
        ttk.Label(hd, style="Muted.TLabel", wraplength=860, justify="left", text=(
            "Satu sesi = satu paket live: isi konten, media, dan jadwalnya. Pada jam mulai, aplikasi membuat event "
            "YouTube, memasang thumbnail, lalu menyalakan stream secara otomatis.")).pack(anchor="w", pady=(2, 0))
        if slot_note:
            tk.Label(hd, text=slot_note, anchor="w", justify="left", wraplength=860, padx=12, pady=8, font=F(9),
                     fg=P["warn"], bg=blend(P["bg"], P["warn"], 0.12)).pack(fill="x", pady=(8, 0))

        # ---------- 1. Channel & Akun
        b = card("\u25c9", "Channel & Akun",
                 "Tentukan channel tujuan live dan akun Google (API) yang dipakai untuk membuat event.", P["accent"])
        lab(b, 0, "Nama channel", "penanda di tabel utama")
        ttk.Entry(b, textvariable=self.v["channel"]).grid(row=0, column=1, columnspan=3, sticky="ew", pady=5)
        lab(b, 1, "Akun / API", "pemilik channel")
        api_cb = ttk.Combobox(b, textvariable=self.v["api"], values=accounts, state="readonly")
        api_cb.grid(row=1, column=1, columnspan=3, sticky="ew", pady=5)

        def on_api(_=None):
            new = self.v["api"].get()
            if not is_new or new == self._cur_api:
                return
            if messagebox.askyesno("Ganti channel", "Muat pengaturan tersimpan milik channel ini?\n"
                                   "(isian yang sedang diketik di form ini akan diganti)", parent=self):
                self.switch_api = new
                self.destroy()
            else:
                self._cur_api = new
        api_cb.bind("<<ComboboxSelected>>", on_api)
        hint(b, 2, "Daftar akun diambil dari Pengaturan Channel. Pilih akun Google yang memiliki channel YouTube tujuan. "
                   "Pengaturan sesi diingat per channel: jadwal baru di channel ini otomatis berisi pengaturan terakhirnya.")

        # ---------- 2. Konten Live
        b = card("\u270e", "Konten Live",
                 "Judul, deskripsi, kategori, dan tag yang tampil di YouTube. Mendukung spintax {a|b|c} "
                 "(boleh bersarang) agar tiap live berbeda.", P["info"])
        lab(b, 0, "Judul", "boleh beberapa baris", top=True)
        title_text = d["title_src"]
        if d["title_mode"] == "RandomFromFile" and os.path.isfile(d["title_src"]):
            try:  # sesi lama: muat isi file ke kotak judul
                title_text = open(d["title_src"], encoding="utf-8-sig").read().strip()
            except Exception:
                pass
        self.title_box = ScrolledText(b, height=4, width=60, wrap="word", undo=True)
        self.title_box.insert("1.0", title_text)
        self.title_box.edit_reset()
        self.title_box.grid(row=0, column=1, columnspan=2, sticky="ew", pady=5)

        def load_titles():
            p = filedialog.askopenfilename(filetypes=[("Text", "*.txt")], parent=self)
            if p:
                try:
                    txt = open(p, encoding="utf-8-sig").read().strip()
                except Exception as ex:
                    return messagebox.showerror("Error", str(ex), parent=self)
                self.title_box.delete("1.0", "end")
                self.title_box.insert("1.0", txt)
        ttk.Button(b, text="Muat .txt", command=load_titles).grid(row=0, column=3, sticky="n", padx=(8, 0), pady=5)
        hint(b, 1, "Satu baris = satu pilihan judul. Tiap live dipilih 1 baris secara acak, lalu di-spin.")
        lab(b, 2, "Deskripsi", "teks di bawah video", top=True)
        self.desc = ScrolledText(b, height=7, width=60, wrap="word", undo=True)
        self.desc.insert("1.0", d["desc"])
        self.desc.edit_reset()
        self.desc.grid(row=2, column=1, columnspan=3, sticky="ew", pady=5)
        hint(b, 3, "Maksimal sekitar 4.900 karakter. Spintax juga berlaku di sini.")
        lab(b, 4, "Pratinjau acak", "coba hasil spintax")
        tf = ttk.Frame(b)
        tf.grid(row=4, column=1, columnspan=3, sticky="w", pady=5)
        for text, which in (("Judul", "title"), ("Deskripsi", "desc"), ("Tags", "tags")):
            ttk.Button(tf, text="\u21bb  " + text, style="Mini.TButton",
                       command=lambda w=which: self.preview(w)).pack(side="left", padx=(0, 6))
        lab(b, 5, "Kategori", "kategori video")
        ttk.Combobox(b, textvariable=self.v["category"], values=list(CATEGORIES), state="readonly"
                     ).grid(row=5, column=1, columnspan=3, sticky="ew", pady=5)
        lab(b, 6, "Tags", "pisahkan dengan koma")
        ttk.Entry(b, textvariable=self.v["tags"]).grid(row=6, column=1, columnspan=3, sticky="ew", pady=5)
        lab(b, 7, "Privasi", "siapa yang bisa lihat")
        ttk.Combobox(b, textvariable=self.v["privacy"], values=["public", "unlisted", "private"],
                     state="readonly", width=14).grid(row=7, column=1, sticky="w", pady=5)
        hint(b, 8, "public = semua orang  \u00b7  unlisted = hanya yang punya link  \u00b7  private = hanya Anda")

        # ---------- 3. Media
        b = card("\u25b6", "Media",
                 "Video yang disiarkan dan thumbnail-nya. Bisa file, folder acak, atau Google Drive.", P["ok"])
        b.columnconfigure(1, weight=0)
        b.columnconfigure(2, weight=1)

        def source_row(r, label, sub, mode_key, src_key, kind):
            lab(b, r, label, sub)
            ttk.Combobox(b, textvariable=self.v[mode_key], values=MEDIA_MODES, state="readonly", width=18
                         ).grid(row=r, column=1, sticky="w", padx=(0, 8), pady=5)
            ttk.Entry(b, textvariable=self.v[src_key]).grid(row=r, column=2, sticky="ew", pady=5)

            def browse():
                m = self.v[mode_key].get()
                if "Folder" in m:
                    p = filedialog.askdirectory()
                elif kind == "txt":
                    p = filedialog.askopenfilename(filetypes=[("Text", "*.txt")])
                elif kind == "video":
                    p = filedialog.askopenfilename(filetypes=[("Video", "*.mp4 *.mkv *.mov *.flv *.ts")])
                else:
                    p = filedialog.askopenfilename(filetypes=[("Gambar", "*.png *.jpg *.jpeg")])
                if p:
                    self.v[src_key].set(p)

            btn = ttk.Button(b, text="...", width=4, command=browse)
            btn.grid(row=r, column=3, padx=(8, 0), pady=5)

            def upd(*_):
                m = self.v[mode_key].get()
                btn.config(state="disabled" if (m == "Manual" or m.startswith("GDrive")) else "normal")
            self.v[mode_key].trace_add("write", upd)
            upd()

        source_row(0, "Video", "sumber siaran", "video_mode", "video_src", "video")
        source_row(1, "Thumbnail", "gambar sampul (maks 2 MB)", "thumb_mode", "thumb_src", "img")
        hint(b, 2, "File = satu file  \u00b7  Folder = dipilih acak tiap live  \u00b7  GDriveFile / GDriveFolder = "
                   "tempel link atau ID Google Drive. Video sebaiknya h264 + aac.", col=1, span=3, wrap=400)
        lab(b, 3, "Orientasi video", "regular / vertikal")
        ttk.Combobox(b, textvariable=self.v["vertical"], values=[n for _, n in VERT_STYLES], state="readonly",
                     width=44).grid(row=3, column=1, columnspan=3, sticky="w", pady=5)
        hint(b, 4, "Vertikal di-encode sekali ke folder cache (vertikaldari<nama video>.mp4). Video lokal mulai "
                   "di-encode di latar setelah Simpan; video Google Drive di-encode saat live disiapkan.",
             col=1, span=3, wrap=400)
        self.tp = ThumbPreview(b, lambda: (self.v["api"].get(), self.v["thumb_mode"].get(),
                                           self.v["thumb_src"].get().strip()))
        self.tp.grid(row=0, column=4, rowspan=5, sticky="n", padx=(16, 0), pady=3)
        self.v["thumb_src"].trace_add("write", lambda *_: self.after(500, self.tp.auto))
        self.after(300, self.tp.auto)

        # ---------- 4. Terjemahan
        b = card("\u21c4", "Terjemahan Otomatis",
                 "Judul dan deskripsi diterjemahkan ke banyak bahasa supaya video muncul di pencarian global.",
                 "#c084fc")
        self.tr = TranslateRow(b, d.get("tr_on"), d.get("tr_src", "id"), d.get("tr_langs"), d.get("tr_title", ""), d.get("tr_desc", ""))
        self.tr.grid(row=0, column=0, columnspan=4, sticky="w", pady=4)

        # ---------- 5. Jadwal
        b = card("\u25f7", "Jadwal Tayang",
                 "Kapan live dinyalakan. Event YouTube baru dibuat tepat saat jam mulai tiba - bukan sebelumnya.",
                 P["warn"])
        lab(b, 0, "Hari", "hari tayang")
        dayf = ttk.Frame(b)
        dayf.grid(row=0, column=1, columnspan=3, sticky="w", pady=5)
        self.dayvars = {}
        for day in DAYS:
            var = tk.BooleanVar(value=day in d["days"])
            self.dayvars[day] = var
            ttk.Checkbutton(dayf, text=_DAY_ID.get(day[:3], day[:3]), variable=var).pack(side="left", padx=(0, 6))
        ttk.Button(dayf, text="Semua", style="Mini.TButton",
                   command=lambda: [v.set(True) for v in self.dayvars.values()]).pack(side="left", padx=6)
        lab(b, 1, "Jam mulai", "satu per baris", top=True)
        tmf = ttk.Frame(b)
        tmf.grid(row=1, column=1, columnspan=3, sticky="nw", pady=5)
        self.times_box = ScrolledText(tmf, height=5, width=10, wrap="word", undo=True)
        self.times_box.insert("1.0", "\n".join(parse_times(d["start"])[0]) or d["start"])
        self.times_box.edit_reset()
        self.times_box.pack(side="left", anchor="n")
        ttk.Label(tmf, foreground=MUTED, justify="left", wraplength=520, font=F(9), text=(
            "Format 24 jam HH:MM, contoh:\n16:21\n17:21\n24:11 (= 00:11)\n"
            "Judul, deskripsi, video & thumbnail sesi ini dipakai di SEMUA jam itu "
            "(judul & video diacak tiap live).")).pack(side="left", anchor="n", padx=(16, 0))
        self.summary = tk.Label(b, anchor="w", justify="left", wraplength=760, padx=12, pady=8, font=F(9),
                                fg=P["warn"], bg=blend(P["bg"], P["warn"], 0.12))
        self.summary.grid(row=4, column=0, columnspan=4, sticky="ew", pady=(8, 0))

        def upd_summary(*_):
            try:
                times, bad = parse_times(self.times_box.get("1.0", "end-1c"))
                days = [k for k, v in self.dayvars.items() if v.get()]
                if not days:
                    txt = "\u2139  Belum ada hari dipilih - sesi tidak akan tayang."
                elif not times:
                    txt = "\u2139  Isi minimal 1 jam mulai (format HH:MM)."
                else:
                    dn = "setiap hari" if len(days) == 7 else ", ".join(_DAY_ID.get(x[:3], x[:3]) for x in days)
                    txt = (f"\u2139  Tayang {dn} pukul {', '.join(times)}. Event YouTube baru dibuat saat jam itu "
                           "tiba; sebelum itu belum ada event di channel. Pengaturan acak jadwal ada di bagian "
                           "'Durasi & Live Serentak'.")
                self.summary.config(text=txt)
            except tk.TclError:
                pass
        for var in self.dayvars.values():
            var.trace_add("write", upd_summary)
        self.times_box.bind("<KeyRelease>", upd_summary, add="+")
        upd_summary()

        # ---------- 6. Durasi & Serentak
        b = card("\u25d4", "Durasi & Live Serentak",
                 "Berapa lama live berjalan dan berapa live yang dinyalakan bersamaan.", "#f472b6")
        lab(b, 0, "Durasi", "minimum - maksimum")
        durf = ttk.Frame(b)
        durf.grid(row=0, column=1, columnspan=3, sticky="w", pady=5)
        ttk.Label(durf, text="Min").pack(side="left", padx=(0, 4))
        ttk.Spinbox(durf, from_=0, to=48, textvariable=self.v["hours"], width=4).pack(side="left")
        ttk.Label(durf, text="jam").pack(side="left", padx=(2, 6))
        ttk.Spinbox(durf, from_=0, to=59, textvariable=self.v["minutes"], width=4).pack(side="left")
        ttk.Label(durf, text="menit").pack(side="left", padx=(2, 16))
        ttk.Label(durf, text="Maks").pack(side="left", padx=(0, 4))
        ttk.Spinbox(durf, from_=0, to=48, textvariable=self.v["hours_max"], width=4).pack(side="left")
        ttk.Label(durf, text="jam").pack(side="left", padx=(2, 6))
        ttk.Spinbox(durf, from_=0, to=59, textvariable=self.v["minutes_max"], width=4).pack(side="left")
        ttk.Label(durf, text="menit").pack(side="left", padx=(2, 16))
        ttk.Checkbutton(durf, text="Nonstop (stop manual)", variable=self.v["nonstop"]).pack(side="left")
        hint(b, 1, "Tiap live dapat durasi acak antara Min dan Maks (contoh Min 10 menit, Maks 20 menit -> 11, 15, "
                   "13 menit). Maks dikosongkan / 0 = durasi tetap sebesar Min.")
        lab(b, 2, "End stream lebih awal", "selesai acak lebih cepat")
        enf = ttk.Frame(b)
        enf.grid(row=2, column=1, columnspan=3, sticky="w", pady=5)
        ttk.Label(enf, text="Min").pack(side="left", padx=(0, 4))
        ttk.Spinbox(enf, from_=0, to=600, textvariable=self.v["end_early_min"], width=4).pack(side="left")
        ttk.Label(enf, text="menit").pack(side="left", padx=(2, 16))
        ttk.Label(enf, text="Maks").pack(side="left", padx=(0, 4))
        ttk.Spinbox(enf, from_=0, to=600, textvariable=self.v["end_early"], width=4).pack(side="left")
        ttk.Label(enf, text="menit").pack(side="left", padx=(2, 0))
        hint(b, 3, "Live diakhiri acak antara Min s/d Maks menit LEBIH AWAL dari durasi. Contoh: durasi 1 jam, "
                   "Min 5 & Maks 10 -> berakhir di menit 50-55. Min 0 & Maks 10 -> menit 50-60. "
                   "Maks 0 = tepat sesuai durasi.")
        lab(b, 15, "Potong awal video", "mulai dari detik acak", top=True)
        self.cut_vars = {"on": tk.BooleanVar(value=bool(self.data.get("trim_on"))),
                         "min": tk.IntVar(value=max(0, to_int(self.data.get("trim_min"), 10))),
                         "max": tk.IntVar(value=max(0, to_int(self.data.get("trim_max"), 20))),
                         "stop": tk.BooleanVar(value=bool(self.data.get("trim_stop", True))),
                         "exact": tk.BooleanVar(value=bool(self.data.get("trim_exact"))),
                         "full": tk.BooleanVar(value=bool(self.data.get("trim_full")))}
        tf = ttk.Frame(b)
        tf.grid(row=15, column=1, columnspan=3, sticky="w", pady=(12, 5))
        trim_row(tf, self.cut_vars)
        hint(b, 16, "Contoh video 9 menit, Min 10 Maks 20: tiap live mulai dari detik acak 10-20, jadi panjangnya "
                    "8:40 - 8:50. Tanpa 'Tepat per detik' potongan mengikuti keyframe video (ringan); bila keyframe terlalu jarang otomatis encode. "
                    "'Tetap full durasi': contoh mulai detik 20 -> tayang 20 s/d habis, lalu 0-20. 'Selesai saat video habis' menggantikan Durasi, End stream, dan Extend (tidak berlaku bila Nonstop).")
        lab(b, 4, "Live serentak", "jumlah live bersamaan")
        cf = ttk.Frame(b)
        cf.grid(row=4, column=1, columnspan=3, sticky="w", pady=5)
        ttk.Spinbox(cf, from_=1, to=50, textvariable=self.v["copies"], width=4).pack(side="left")
        ttk.Label(cf, text="live").pack(side="left", padx=(4, 0))
        hint(b, 5, "Dinyalakan bersamaan pada jam mulai, tiap live memakai 1 stream key berbeda "
                   "(atur key di Pengaturan Channel).")
        lab(b, 6, "Event per hari", "minimum - maksimum")
        evf = ttk.Frame(b)
        evf.grid(row=6, column=1, columnspan=3, sticky="w", pady=5)
        ttk.Label(evf, text="Min").pack(side="left", padx=(0, 4))
        ttk.Spinbox(evf, from_=0, to=200, textvariable=self.v["min_ev"], width=5).pack(side="left")
        ttk.Label(evf, text="Maks").pack(side="left", padx=(16, 4))
        ttk.Spinbox(evf, from_=0, to=200, textvariable=self.v["max_ev"], width=5).pack(side="left")
        ttk.Label(evf, text="event").pack(side="left", padx=(4, 0))
        hint(b, 7, "Jam mulai di atas dipakai sebagai jam dasar. Tiap hari jumlah live diacak antara Min dan Maks "
                   "(contoh 12 jam dasar, Min 8 Maks 10 -> hari ini 8, besok 10, dst). Min & Maks 0 = semua jam tayang.")
        lab(b, 8, "Geser antar live", "jeda tiap event")
        shf = ttk.Frame(b)
        shf.grid(row=8, column=1, columnspan=3, sticky="w", pady=5)
        ttk.Spinbox(shf, from_=0, to=120, textvariable=self.v["shift"], width=5).pack(side="left")
        ttk.Label(shf, text="menit").pack(side="left", padx=(4, 0))
        hint(b, 9, "Dipakai bila Event per jam dasar lebih dari 1. Contoh: 5 -> 01:01, 01:06, 01:11.")
        lab(b, 10, "Event per jam dasar", "live tiap jam mulai")
        phf = ttk.Frame(b)
        phf.grid(row=10, column=1, columnspan=3, sticky="w", pady=5)
        ttk.Spinbox(phf, from_=1, to=20, textvariable=self.v["per_hour"], width=5).pack(side="left")
        ttk.Label(phf, text="event").pack(side="left", padx=(4, 0))
        hint(b, 11, "Contoh: jam 01:01 + 2 event + geser 5 -> 01:01 & 01:06.")
        lab(b, 12, "Acak menit dalam jam", "+/- menit")
        jtf = ttk.Frame(b)
        jtf.grid(row=12, column=1, columnspan=3, sticky="w", pady=5)
        ttk.Spinbox(jtf, from_=0, to=59, textvariable=self.v["jitter"], width=5).pack(side="left")
        ttk.Label(jtf, text="menit").pack(side="left", padx=(4, 0))
        hint(b, 13, "0 = tepat. Contoh: 10:00 + acak 15 -> 09:45 s/d 10:15.")
        cpf = ttk.Frame(b)
        cpf.grid(row=17, column=0, columnspan=4, sticky="w", pady=(10, 0))
        ttk.Button(cpf, text="Salin ke semua jadwal", command=self.copy_to_all).pack(side="left")
        ttk.Label(cpf, foreground=MUTED, text="  menyalin pengaturan sesi ini ke semua sesi lain di channel yang sama; "
                  "Hari & Jam mulai TIDAK diubah").pack(side="left")

        # ---------- 7. Extend otomatis
        b = card("\u2795", "Extend Otomatis (berdasarkan penonton)",
                 "Saat durasi habis, live diperpanjang kalau masih ada yang menonton.", P["ok"])
        lab(b, 0, "Aktifkan", "tidak berlaku bila Nonstop")
        ttk.Checkbutton(b, text="Perpanjang otomatis", variable=self.v["ext_on"]
                        ).grid(row=0, column=1, sticky="w", pady=5)
        for r, (key, text, sub, unit, lo, hi) in enumerate((
                ("ext_minutes", "Lama perpanjangan", "tiap putaran", "menit", 1, 600),
                ("ext_min_viewers", "Minimal penonton", "supaya diperpanjang", "orang", 1, 100000),
                ("ext_rounds", "Maksimal putaran", "berapa kali extend", "kali", 1, 20)), 1):
            lab(b, r, text, sub)
            xf = ttk.Frame(b)
            xf.grid(row=r, column=1, columnspan=3, sticky="w", pady=5)
            ttk.Spinbox(xf, from_=lo, to=hi, textvariable=self.v[key], width=6).pack(side="left")
            ttk.Label(xf, text=unit).pack(side="left", padx=(4, 0))
        hint(b, 4, "Contoh 10 menit, minimal 2, maksimal 2 kali: durasi habis & penonton 2 atau lebih -> +10 menit. "
                   "Selama itu penonton dicek tiap 1 menit; bila 2x berturut-turut di bawah 2, live diakhiri. "
                   "Masih cukup di akhir 10 menit -> +10 menit sekali lagi, lalu selesai.")

        ttk.Label(foot, style="FootMuted.TLabel", text="Esc = batal").pack(side="left")
        ttk.Button(foot, text="Simpan", style="Accent.TButton", command=self.ok).pack(side="right")
        ttk.Button(foot, text="Batal", command=self.destroy).pack(side="right", padx=(0, 8))
        fit_dialog(self, min_w=1020, scroll=sc, footer=foot)
        self.wait_window()

    DUR_KEYS = ("hours", "minutes", "hours_max", "minutes_max", "nonstop", "end_early_min", "end_early", "copies",
                "min_ev", "max_ev", "shift", "per_hour", "jitter",
                "ext_on", "ext_minutes", "ext_min_viewers", "ext_rounds",
                "trim_on", "trim_min", "trim_max", "trim_stop", "trim_exact", "trim_full")
    OTHER_KEYS = ("category", "tags", "privacy")
    CONTENT_KEYS = ("title_mode", "title_src", "desc", "video_mode", "video_src", "vertical", "thumb_mode", "thumb_src",
                    "tr_on", "tr_src", "tr_langs", "tr_title", "tr_desc")

    def copy_to_all(self):
        """Salin pengaturan sesi ini ke semua sesi lain di channel yang sama. Hari & jam mulai tidak disentuh."""
        app = self.master
        me = self.data.get("id")
        targets = [x for x in getattr(app, "sessions", []) if x.get("id") != me and x.get("api") == self.v["api"].get()]
        if not targets:
            n = len(parse_times(self.times_box.get("1.0", "end-1c"))[0])
            return messagebox.showinfo(
                "Info", "Belum ada sesi lain di channel ini, jadi tidak ada yang disalin.\n\n"
                f"Semua jam mulai di sesi ini ({n} jadwal) sudah memakai pengaturan yang sama. "
                "Tombol ini untuk menyalin ke sesi LAIN (dibuat lewat 'Tambah Jadwal').", parent=self)
        win = tk.Toplevel(self)
        win.title("Salin ke semua jadwal")
        win.transient(self)
        win.grab_set()
        win.bind("<Escape>", lambda e: win.destroy())
        c_dur, c_oth, c_con = tk.BooleanVar(value=True), tk.BooleanVar(value=False), tk.BooleanVar(value=False)
        ttk.Label(win, wraplength=460, justify="left", text=(
            f"Salin ke {len(targets)} sesi lain di channel ini. Hari & Jam mulai tiap sesi TIDAK diubah.\n"
            "Pilih yang mau disalin:")).pack(anchor="w", padx=16, pady=(14, 6))
        ttk.Checkbutton(win, variable=c_dur, text="Durasi, End stream, Extend, Nonstop, Live serentak, Event per hari & acak jadwal"
                        ).pack(anchor="w", padx=24, pady=2)
        ttk.Checkbutton(win, variable=c_oth, text="Kategori, Tags, Privasi").pack(anchor="w", padx=24, pady=2)
        ttk.Checkbutton(win, variable=c_con, text="Judul, Deskripsi, Video, Thumbnail, Translate"
                        ).pack(anchor="w", padx=24, pady=2)

        def go():
            keys = (self.DUR_KEYS if c_dur.get() else ()) + (self.OTHER_KEYS if c_oth.get() else ()) \
                + (self.CONTENT_KEYS if c_con.get() else ())
            if not keys:
                return win.destroy()
            snap = self.snapshot()
            snap["hours"] = max(0, to_int(self.v["hours"].get(), 0))
            snap["minutes"] = max(0, to_int(self.v["minutes"].get(), 0))
            snap["nonstop"] = bool(self.v["nonstop"].get())
            for k in ("hours_max", "minutes_max", "end_early", "end_early_min"):
                snap[k] = max(0, to_int(self.v[k].get(), 0))
            snap["end_early_min"] = min(snap["end_early_min"], snap["end_early"])
            snap["copies"] = max(1, min(50, to_int(self.v["copies"].get(), 1)))
            for k in ("min_ev", "max_ev", "shift", "jitter"):
                snap[k] = max(0, to_int(self.v[k].get(), 0))
            snap["per_hour"] = max(1, to_int(self.v["per_hour"].get(), 1))
            for x in targets:
                for k in keys:
                    if k in snap:
                        x[k] = json.loads(json.dumps(snap[k]))
            try:
                app.save_data()
                app.refresh()
            except Exception as ex:
                log(f"Salin ke semua jadwal: {ex}")
            win.destroy()
            messagebox.showinfo("Selesai", f"Pengaturan disalin ke {len(targets)} sesi.", parent=self)
        bf = ttk.Frame(win)
        bf.pack(fill="x", padx=16, pady=(10, 14))
        ttk.Button(bf, text="Salin", style="Accent.TButton", command=go).pack(side="right")
        ttk.Button(bf, text="Batal", command=win.destroy).pack(side="right", padx=(0, 8))
        center_window(win)

    def snapshot(self):
        d = dict(self.data)
        for k in self.STR_KEYS:
            d[k] = self.v[k].get()
        d["desc"] = self.desc.get("1.0", "end-1c")
        d["title_src"] = self.title_box.get("1.0", "end-1c").strip()
        d["title_mode"] = "Manual"
        d.update(self.tr.get())
        d["vertical"] = next((k for k, n in VERT_STYLES if n == self.v["vertical"].get()), "")
        d["ext_on"] = bool(self.v["ext_on"].get())
        d.update(trim_values(self.cut_vars))
        for k, dv in (("ext_minutes", 10), ("ext_min_viewers", 2), ("ext_rounds", 2)):
            try:
                d[k] = max(1, to_int(self.v[k].get(), dv))
            except tk.TclError:
                d[k] = dv
        return d

    def preview(self, which):
        d = self.snapshot()

        def make():
            if which == "title":
                return pick_title(d)
            if which == "desc":
                return spin(d["desc"])
            return ", ".join(build_tags(d["tags"]))

        win = tk.Toplevel(self)
        win.title("Tes Spintax - hasil acak")
        win.transient(self)
        win.bind("<Escape>", lambda e: win.destroy())
        box = ScrolledText(win, width=80, height=12, wrap="word")
        box.pack(fill="both", expand=True, padx=6, pady=6)

        def run():
            box.delete("1.0", "end")
            box.insert("1.0", make())
        ttk.Button(win, text="Spin lagi", command=run).pack(side="left", padx=6, pady=6)
        ttk.Button(win, text="Tutup", command=win.destroy).pack(side="right", padx=6, pady=6)
        run()

    def ok(self):
        d = self.snapshot()
        for k in ("hours", "minutes"):
            try:
                d[k] = max(0, int(self.v[k].get()))
            except Exception:
                d[k] = 0
        d["nonstop"] = bool(self.v["nonstop"].get())
        for k in ("hours_max", "minutes_max", "end_early", "end_early_min"):
            d[k] = max(0, to_int(self.v[k].get(), 0))
        d["end_early_min"] = min(d["end_early_min"], d["end_early"])   # Min tidak boleh > Maks
        for k in ("min_ev", "max_ev", "shift", "jitter"):
            d[k] = max(0, to_int(self.v[k].get(), 0))
        d["per_hour"] = max(1, to_int(self.v["per_hour"].get(), 1))
        if d["max_ev"] and d["max_ev"] < d["min_ev"]:
            d["max_ev"] = d["min_ev"]
        d["daily"] = False      # centang 'Ikut Mode Acak Harian' sudah dihapus dari dialog
        d["copies"] = max(1, min(50, to_int(self.v["copies"].get(), 1)))
        times, bad = parse_times(self.times_box.get("1.0", "end-1c"))
        if bad or not times:
            messagebox.showerror("Error", "Jam mulai harus format HH:MM, satu per baris."
                                 + (f"\nTidak valid: {', '.join(bad)}" if bad else "\nIsi minimal 1 jam."),
                                 parent=self)
            return
        d["start"] = "\n".join(times)
        d["days"] = [k for k, v in self.dayvars.items() if v.get()]
        d["desc"] = d["desc"].strip()
        self.result = d
        self.destroy()


def media_row(f, r, label, mode_var, src_var, kind, pad):
    """Baris sumber media (File / Folder acak / Google Drive) dipakai di Live Abadi."""
    ttk.Label(f, text=label).grid(row=r, column=0, sticky="w", **pad)
    ttk.Combobox(f, textvariable=mode_var, values=MEDIA_MODES, state="readonly", width=18
                 ).grid(row=r, column=1, sticky="w", **pad)
    ttk.Entry(f, textvariable=src_var).grid(row=r, column=2, sticky="ew", **pad)

    def browse():
        if "Folder" in mode_var.get():
            p = filedialog.askdirectory()
        elif kind == "video":
            p = filedialog.askopenfilename(filetypes=[("Video", "*.mp4 *.mkv *.mov *.flv *.ts")])
        else:
            p = filedialog.askopenfilename(filetypes=[("Gambar", "*.png *.jpg *.jpeg")])
        if p:
            src_var.set(p)

    btn = ttk.Button(f, text="...", width=4, command=browse)
    btn.grid(row=r, column=3, **pad)

    def upd(*_):
        btn.config(state="disabled" if mode_var.get().startswith("GDrive") else "normal")
    mode_var.trace_add("write", upd)
    upd()


class PasteLoginDialog(tk.Toplevel):
    """Dialog login Google: salin link ke browser mana pun, lalu tempel URL hasil redirect."""

    def __init__(self, parent, url, holder):
        super().__init__(parent)
        self.title("Login Google")
        self.transient(parent)
        self.grab_set()
        self.url, self.holder, self.result, self._alive = url, holder, None, True
        self.bind("<Escape>", lambda e: self.destroy())
        self.protocol("WM_DELETE_WINDOW", self.destroy)
        f = ttk.Frame(self, padding=10)
        f.pack(fill="both", expand=True)
        ttk.Label(f, justify="left", wraplength=620, text=(
            "1. Salin link di bawah, buka di browser yang SUDAH login akun Google pemilik channel "
            "(boleh di PC kamu sendiri, tidak harus di server ini).\n"
            "2. Pilih akun, lalu klik Lanjutkan / Izinkan.\n"
            "3. Browser akan menuju http://localhost:%d/?code=... - halaman 'tidak bisa dijangkau' "
            "itu NORMAL.\n"
            "4. Salin URL LENGKAP dari address bar tab itu, tempel di kotak bawah, klik OK.\n"
            "(Kalau browser-nya di mesin ini, kode ditangkap otomatis dan dialog menutup sendiri.)"
            % LOGIN_PORT)).pack(anchor="w")
        row = ttk.Frame(f)
        row.pack(fill="x", pady=(8, 0))
        self.url_var = tk.StringVar(value=url)
        e = ttk.Entry(row, textvariable=self.url_var, width=70, state="readonly")
        e.pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="Salin link", command=self.copy_link).pack(side="left", padx=4)
        ttk.Button(row, text="Buka di browser sini", command=self.open_here).pack(side="left")
        ttk.Label(f, text="Tempel URL hasil redirect (atau kode) di sini:").pack(anchor="w", pady=(10, 2))
        self.paste = tk.StringVar()
        pe = ttk.Entry(f, textvariable=self.paste, width=90)
        pe.pack(fill="x")
        bf = ttk.Frame(f)
        bf.pack(fill="x", pady=(10, 0))
        ttk.Button(bf, text="OK", style="Accent.TButton", command=self.ok).pack(side="right", padx=4)
        ttk.Button(bf, text="Batal", command=self.destroy).pack(side="right")
        self.copy_link()
        pe.focus_set()
        self.after(300, self._poll)

    def destroy(self):
        self._alive = False
        super().destroy()

    def copy_link(self):
        try:
            self.clipboard_clear()
            self.clipboard_append(self.url)
        except tk.TclError:
            pass

    def open_here(self):
        try:
            if os.name == "nt":
                os.startfile(self.url)
            else:
                import webbrowser
                webbrowser.open(self.url)
        except Exception as ex:
            messagebox.showerror("Error", str(ex), parent=self)

    def _poll(self):
        if not self._alive:
            return
        if self.holder.get("url"):
            self.result = self.holder["url"]
            self.destroy()
            return
        self.after(300, self._poll)

    def ok(self):
        t = self.paste.get().strip()
        code, err = extract_code(t)
        if not code:
            return messagebox.showerror("Error", err, parent=self)
        self.result = t
        self.destroy()

    def wait(self):
        fit_dialog(self)
        self.wait_window()
        return self.result


class ChannelDialog(tk.Toplevel):
    """Pengaturan per channel (akun): Stream Key, Mode Acak Harian, Live Abadi."""

    def __init__(self, parent, api, tab=0):
        super().__init__(parent)
        self.title(f"Pengaturan Channel - {chan_name(api)}")
        self.transient(parent)
        self.grab_set()
        self.bind("<Escape>", lambda e: self.destroy())
        self.api = api
        self.result = None
        ch = get_chan(api)
        dd, ee = ch["daily"], ch["eternal"]
        pad = {"padx": 6, "pady": 3}
        gray = MUTED

        bar = ttk.Frame(self, style="Foot.TFrame", padding=(20, 12))
        bar.pack(side="bottom", fill="x")
        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True, padx=14, pady=(14, 10))

        # ---- tab 1: stream key
        t1 = ttk.Frame(nb, padding=8)
        nb.add(t1, text="Stream Key")
        self.k_auto = tk.BooleanVar(value=bool(ch.get("keys_auto")))
        self.k_count = tk.StringVar(value=str(ch.get("keys_count", 5)))
        ttk.Checkbutton(t1, variable=self.k_auto, text=(
            "Buat stream key OTOMATIS (via API) - dicentang: key dibuat & disimpan otomatis. "
            "Tidak dicentang: isi / pakai key manual di bawah.")).pack(anchor="w")
        ttk.Label(t1, foreground=gray, wraplength=640, justify="left", text=(
            "OTOMATIS: tiap live yang butuh key dan semua key tersimpan sedang terpakai, aplikasi langsung "
            "membuat key baru (reusable) dan menyimpannya di daftar. Atau buat sekarang sejumlah N lewat "
            "tombol di bawah, supaya N live bisa jalan serentak di 1 jam (isi 'Live serentak' di sesi).\n"
            "MANUAL: hanya key di kotak bawah yang dipakai (satu per baris). Kalau semua sedang terpakai, "
            "live memakai stream sekali-pakai baru. Key harus milik channel akun ini.")
        ).pack(anchor="w", pady=(2, 6))
        kb = ttk.Frame(t1)
        kb.pack(anchor="w", pady=(0, 6))
        ttk.Label(kb, text="Jumlah key:").pack(side="left")
        ttk.Spinbox(kb, from_=1, to=50, textvariable=self.k_count, width=4).pack(side="left", padx=4)
        self.k_btn1 = ttk.Button(kb, text="Buat & simpan key", command=self.gen_keys)
        self.k_btn1.pack(side="left", padx=4)
        self.k_btn2 = ttk.Button(kb, text="Ambil key yang sudah ada di channel", command=self.fetch_keys)
        self.k_btn2.pack(side="left", padx=4)
        self.k_btn3 = ttk.Button(kb, text="Hapus SEMUA key di channel", command=self.delete_all_keys)
        self.k_btn3.pack(side="left", padx=4)
        self.k_msg = ttk.Label(t1, text="", foreground=gray)
        self.k_msg.pack(anchor="w")
        self.keys_box = ScrolledText(t1, height=11, width=70, wrap="none", undo=True)
        self.keys_box.insert("1.0", ch["keys"])
        self.keys_box.edit_reset()
        self.keys_box.pack(fill="both", expand=True)
        ttk.Label(t1, foreground=gray, text="Satu key per baris. Contoh: abcd-efgh-ijkl-mnop-qrst   (baris diawali # diabaikan)"
                  ).pack(anchor="w", pady=(4, 0))

        # ---- tab 2: mode acak harian
        t2 = ttk.Frame(nb, padding=8)
        nb.add(t2, text="Mode Acak Harian")
        t2.columnconfigure(0, weight=1)
        self.d_on = tk.BooleanVar(value=bool(dd["on"]))
        self.d_min = tk.StringVar(value=str(dd["min_ev"]))
        self.d_max = tk.StringVar(value=str(dd["max_ev"]))
        self.d_shift = tk.StringVar(value=str(dd["shift"]))
        self.d_per = tk.StringVar(value=str(dd["per_hour"]))
        self.d_jit = tk.StringVar(value=str(dd["jitter"]))
        ttk.Checkbutton(t2, text="Aktifkan Mode Acak Harian untuk channel ini", variable=self.d_on
                        ).grid(row=0, column=0, sticky="w", **pad)
        ttk.Label(t2, foreground=gray, wraplength=700, justify="left", text=(
            "Tiap hari jadwal live disusun acak dari jam dasar (tab 'Jadwal Acak'). Judul, deskripsi, video, "
            "thumbnail, kategori, tags, durasi & translate bisa diisi langsung di tab 'Konten Live'; kolom yang "
            "dikosongkan mengikuti sesi (di daftar utama) yang dicentang 'Ikut Mode Acak Harian' dengan akun ini "
            "(dipilih bergiliran acak). Boleh beberapa live jalan bersamaan.")
        ).grid(row=1, column=0, sticky="w", **pad)
        sub = ttk.Notebook(t2)
        sub.grid(row=2, column=0, sticky="nsew", **pad)
        t2.rowconfigure(2, weight=1)

        ja = ttk.Frame(sub, padding=6)
        sub.add(ja, text="Jadwal Acak")
        ja.columnconfigure(1, weight=1)
        r = 0
        ttk.Label(ja, text="Daftar jam dasar (satu baris satu jam, HH:MM)").grid(
            row=r, column=0, columnspan=3, sticky="w", **pad)
        r += 1
        self.hours_box = ScrolledText(ja, height=6, width=40, wrap="word", undo=True)
        self.hours_box.insert("1.0", dd["hours"])
        self.hours_box.edit_reset()
        self.hours_box.grid(row=r, column=0, columnspan=3, sticky="ew", **pad)
        r += 1

        def spin_row(label, var, hi, unit, hint):
            nonlocal r
            ttk.Label(ja, text=label).grid(row=r, column=0, sticky="w", **pad)
            rf = ttk.Frame(ja)
            rf.grid(row=r, column=1, columnspan=2, sticky="w", **pad)
            ttk.Spinbox(rf, from_=0, to=hi, textvariable=var, width=5).pack(side="left")
            ttk.Label(rf, text=unit + "   " + hint, foreground=gray).pack(side="left", padx=8)
            r += 1
        spin_row("Min event per hari", self.d_min, 200, "event", "")
        spin_row("Max event per hari", self.d_max, 200, "event", "(jumlah event tiap hari diacak antara Min dan Max)")
        spin_row("Geser antar live", self.d_shift, 120, "menit", "Contoh: 5 -> 01:01, 01:06, 01:11")
        spin_row("Jumlah event per jam dasar", self.d_per, 20, "event",
                 "Contoh: jam 01:01 + 2 event + geser 5 = 01:01 & 01:06")
        spin_row("Acak menit dalam jam (+/-)", self.d_jit, 59, "menit",
                 "0 = tepat. Contoh: 10:00 + acak 15 -> 09:45 s/d 10:15")
        bf = ttk.Frame(ja)
        bf.grid(row=r, column=0, columnspan=3, sticky="w", **pad)
        ttk.Button(bf, text="Pratinjau jadwal (contoh 1 hari)", command=self.preview_daily).pack(side="left")

        sc_kp = ScrollFrame(sub, pad=(6, 6))
        sub.add(sc_kp, text="Konten Live (Judul, Deskripsi, Thumbnail, Translate)")
        self.cf = ContentForm(sc_kp.body, self.api, dd)
        self.cf.pack(fill="both", expand=True)

        # ---- tab 3: live abadi
        sc_t3 = ScrollFrame(nb, pad=(8, 8))
        nb.add(sc_t3, text="Live Abadi")
        t3 = sc_t3.body
        t3.columnconfigure(2, weight=1)
        self.e_on = tk.BooleanVar(value=bool(ee["on"]))
        self.e_vm = tk.StringVar(value=ee["video_mode"])
        self.e_vs = tk.StringVar(value=ee["video_src"])
        self.e_tm = tk.StringVar(value=ee["thumb_mode"])
        self.e_ts = tk.StringVar(value=ee["thumb_src"])
        self.e_cat = tk.StringVar(value=ee["category"])
        self.e_tags = tk.StringVar(value=ee["tags"])
        self.e_priv = tk.StringVar(value=ee["privacy"])
        self.e_start = tk.StringVar(value=ee.get("start", ""))
        self.e_days = {dy: tk.BooleanVar(value=dy in ee.get("days", DAYS)) for dy in DAYS}
        r = 0
        ttk.Checkbutton(t3, text="Live abadi - 1 livestream online terus selama aplikasi/server hidup",
                        variable=self.e_on).grid(row=r, column=0, columnspan=4, sticky="w", **pad)
        r += 1
        ttk.Label(t3, foreground=gray, wraplength=640, justify="left", text=(
            "Kalau dicentang, ada 1 livestream tambahan yang ngelive nonstop (video diulang) sampai aplikasi "
            "dimatikan, dan otomatis nyala lagi kalau putus. Jadwal biasa dan Mode Acak Harian tetap berjalan, "
            "terpisah dari live abadi. Judul, deskripsi, video & thumbnail diatur di bawah; yang tidak diisi "
            "mengikuti sesi pertama channel ini. Aktif setelah kotak channel ini dicentang di sidebar (LIVE ABADI PER CHANNEL).")
        ).grid(row=r, column=0, columnspan=4, sticky="w", **pad)
        r += 1
        ttk.Label(t3, text="Jam mulai (HH:MM)").grid(row=r, column=0, sticky="w", **pad)
        sf = ttk.Frame(t3)
        sf.grid(row=r, column=1, columnspan=3, sticky="w", **pad)
        ttk.Entry(sf, textvariable=self.e_start, width=8).pack(side="left")
        ttk.Label(sf, foreground=gray, text="  kosong = langsung nyala saat Live Abadi dicentang; diisi = mulai nyala "
                  "pada jam itu").pack(side="left")
        r += 1
        ttk.Label(t3, text="Hari").grid(row=r, column=0, sticky="w", **pad)
        df = ttk.Frame(t3)
        df.grid(row=r, column=1, columnspan=3, sticky="w", **pad)
        for dy in DAYS:
            ttk.Checkbutton(df, text=dy[:3], variable=self.e_days[dy]).pack(side="left")
        ttk.Button(df, text="Semua", width=6,
                   command=lambda: [v.set(True) for v in self.e_days.values()]).pack(side="left", padx=6)
        r += 1
        ttk.Label(t3, text="Judul").grid(row=r, column=0, sticky="nw", **pad)
        self.e_title = ScrolledText(t3, height=3, width=60, wrap="word", undo=True)
        self.e_title.insert("1.0", ee["title"])
        self.e_title.edit_reset()
        self.e_title.grid(row=r, column=1, columnspan=3, sticky="ew", **pad)
        r += 1
        ttk.Label(t3, text="Deskripsi").grid(row=r, column=0, sticky="nw", **pad)
        self.e_desc = ScrolledText(t3, height=7, width=60, wrap="word", undo=True)
        self.e_desc.insert("1.0", ee["desc"])
        self.e_desc.edit_reset()
        self.e_desc.grid(row=r, column=1, columnspan=3, sticky="ew", **pad)
        r += 1
        ttk.Label(t3, foreground=gray, text="Spintax {a|b|c} bisa dipakai. Judul boleh beberapa baris (dipilih acak)."
                  ).grid(row=r, column=1, columnspan=3, sticky="w", **pad)
        r += 1
        media_row(t3, r, "Video", self.e_vm, self.e_vs, "video", pad)
        r += 1
        media_row(t3, r, "Thumbnail", self.e_tm, self.e_ts, "img", pad)
        self.tp = ThumbPreview(t3, lambda: (self.api, self.e_tm.get(), self.e_ts.get().strip()))
        self.tp.grid(row=1, column=4, rowspan=9, sticky="n", padx=8, pady=3)
        self.e_ts.trace_add("write", lambda *_: self.after(500, self.tp.auto))
        r += 1
        ttk.Label(t3, text="Kategori").grid(row=r, column=0, sticky="w", **pad)
        ttk.Combobox(t3, textvariable=self.e_cat, values=list(CATEGORIES), state="readonly"
                     ).grid(row=r, column=1, columnspan=3, sticky="ew", **pad)
        r += 1
        ttk.Label(t3, text="Tags (koma)").grid(row=r, column=0, sticky="w", **pad)
        ttk.Entry(t3, textvariable=self.e_tags).grid(row=r, column=1, columnspan=3, sticky="ew", **pad)
        r += 1
        ttk.Label(t3, text="Privasi").grid(row=r, column=0, sticky="w", **pad)
        ttk.Combobox(t3, textvariable=self.e_priv, values=["public", "unlisted", "private"],
                     state="readonly", width=12).grid(row=r, column=1, sticky="w", **pad)
        r += 1
        ttk.Label(t3, text="Translate").grid(row=r, column=0, sticky="nw", **pad)
        self.e_tr = TranslateRow(t3, ee.get("tr_on"), ee.get("tr_src", "id"), ee.get("tr_langs"), ee.get("tr_title", ""), ee.get("tr_desc", ""))
        self.e_tr.grid(row=r, column=1, columnspan=3, sticky="w", **pad)

        # ---- tab 4: putaran live per hari
        t4 = ttk.Frame(nb, padding=8)
        nb.add(t4, text="Putaran Live")
        rd = ch["rounds"]
        self.r_on = tk.BooleanVar(value=bool(rd.get("on")))
        self.r_min = tk.StringVar(value=str(rd.get("min", 8)))
        self.r_max = tk.StringVar(value=str(rd.get("max", 12)))
        ttk.Checkbutton(t4, text="Acak jumlah putaran live per hari untuk channel ini", variable=self.r_on
                        ).grid(row=0, column=0, columnspan=3, sticky="w", **pad)
        ttk.Label(t4, foreground=gray, wraplength=700, justify="left", text=(
            "Berlaku untuk sesi dengan jadwal jam mulai (bukan Mode Acak Harian). Contoh: di channel ini ada 12 jadwal, "
            "Min 8 dan Maks 12 -> tiap hari aplikasi mengacak jumlah putaran 8-12 (misal hari ini 9, besok 11), lalu "
            "memilih jadwal mana saja yang tayang; sisanya dilewati hari itu. Jadwal lebih sedikit dari Min -> semua "
            "tayang. Live serentak (copies) dihitung 1 putaran.")
        ).grid(row=1, column=0, columnspan=3, sticky="w", **pad)
        for i, (lbl, var) in enumerate((("Min putaran per hari", self.r_min), ("Maks putaran per hari", self.r_max))):
            ttk.Label(t4, text=lbl).grid(row=2 + i, column=0, sticky="w", **pad)
            rf = ttk.Frame(t4)
            rf.grid(row=2 + i, column=1, sticky="w", **pad)
            ttk.Spinbox(rf, from_=0, to=200, textvariable=var, width=5).pack(side="left")
            ttk.Label(rf, text="putaran", foreground=gray).pack(side="left", padx=8)

        nb.select(tab)
        ttk.Button(bar, text="Simpan", style="Accent.TButton", command=self.save).pack(side="right")
        ttk.Button(bar, text="Batal", command=self.destroy).pack(side="right", padx=(0, 8))
        # area gulir: setinggi isinya, tapi tidak melebihi layar (sisanya digulir)
        self.update_idletasks()
        for sc, used in ((sc_kp, 420), (sc_t3, 240)):
            sc.canvas.config(width=min(sc.body.winfo_reqwidth(), self.winfo_screenwidth() - 140),
                             height=max(200, min(sc.body.winfo_reqheight(), self.winfo_screenheight() - used)))
        fit_dialog(self)
        self.wait_window()

    def _keys_job(self, job, done_text):
        """Jalankan job(yt) -> list key di thread; hasil ditambahkan ke kotak key."""
        self.k_btn1.config(state="disabled")
        self.k_btn2.config(state="disabled")
        self.k_btn3.config(state="disabled")
        res = {"keys": [], "err": None, "done": False}

        def work():
            try:
                res["keys"] = job(get_service(self.api), res)
            except Exception as e:
                res["err"] = e
            res["done"] = True
        threading.Thread(target=work, daemon=True).start()

        def poll():
            if not res["done"]:
                return self.after(300, poll)
            try:
                have = parse_keys(self.keys_box.get("1.0", "end-1c"))
                new = [k for k in res["keys"] if k not in have]
                if new:
                    cur = self.keys_box.get("1.0", "end-1c").rstrip("\n")
                    self.keys_box.delete("1.0", "end")
                    self.keys_box.insert("1.0", (cur + "\n" if cur else "") + "\n".join(new))
                    add_keys_to_conf(self.api, new)
                msg = f"{done_text}: {len(new)} key ditambahkan"
                if res["err"]:
                    msg += f"  |  Error: {res['err']}"
                self.k_msg.config(text=msg)
                self.k_btn1.config(state="normal")
                self.k_btn2.config(state="normal")
                self.k_btn3.config(state="normal")
            except tk.TclError:
                pass
        self.k_msg.config(text="Menghubungi YouTube...")
        self.after(300, poll)

    def delete_all_keys(self):
        if not messagebox.askyesno(
                "Hapus SEMUA key",
                "Ini akan MENGHAPUS PERMANEN semua stream key (liveStream) di channel ini lewat YouTube API.\n\n"
                "- Key yang sedang dipakai live di aplikasi ini dilewati.\n"
                "- Key yang sedang dipakai di encoder lain / OBS akan berhenti berfungsi.\n"
                "- Tiap hapus memakai 50 unit kuota API (default 10.000/hari ~ 200 key).\n\n"
                "Lanjutkan?", icon="warning", parent=self):
            return
        if simpledialog.askstring("Konfirmasi", "Ketik HAPUS (huruf besar) untuk memastikan:",
                                  parent=self) != "HAPUS":
            return
        for b in (self.k_btn1, self.k_btn2, self.k_btn3):
            b.config(state="disabled")
        prog = {"total": 0, "done": 0, "skipped": 0, "failed": 0, "deleted_keys": [],
                "err": None, "stop": False, "phase": "Menghubungi YouTube...", "finished": False}

        def work():
            try:
                delete_all_streams(get_service(self.api), self.api, prog)
            except Exception as e:
                prog["err"] = str(e)
            if prog["deleted_keys"]:          # selalu bersihkan config, walau dialog sudah ditutup
                remove_keys_from_conf(self.api, set(prog["deleted_keys"]))
            prog["finished"] = True
        threading.Thread(target=work, daemon=True).start()

        def poll():
            try:
                if not prog["finished"]:
                    self.k_msg.config(text=f"{prog['phase']}  terhapus {prog['done']}/{prog['total']}"
                                           f"  | dilewati {prog['skipped']}  | gagal {prog['failed']}")
                    return self.after(400, poll)
                gone = set(prog["deleted_keys"])
                if gone:
                    left = [ln for ln in self.keys_box.get("1.0", "end-1c").splitlines()
                            if ln.strip() not in gone]
                    self.keys_box.delete("1.0", "end")
                    self.keys_box.insert("1.0", "\n".join(left))
                msg = (f"Selesai: {prog['done']} key dihapus, {prog['skipped']} dilewati (sedang dipakai), "
                       f"{prog['failed']} gagal")
                if prog["err"]:
                    msg += f"  |  {prog['err']}"
                self.k_msg.config(text=msg)
                for b in (self.k_btn1, self.k_btn2, self.k_btn3):
                    b.config(state="normal")
            except tk.TclError:
                prog["stop"] = True        # dialog ditutup -> hentikan penghapusan
        self.after(400, poll)

    def gen_keys(self):
        n = max(1, min(50, to_int(self.k_count.get(), 1)))

        def job(yt, res):
            out = res["keys"]
            for _ in range(n):
                out.append(create_stream_key(yt, None)["cdn"]["ingestionInfo"]["streamName"])
            return out
        self._keys_job(job, f"Dibuat {n} key")

    def fetch_keys(self):
        self._keys_job(lambda yt, res: list_stream_keys(yt, res["keys"]), "Diambil dari channel")

    def daily_values(self):
        return {"on": bool(self.d_on.get()), "hours": self.hours_box.get("1.0", "end-1c").strip(),
                "min_ev": to_int(self.d_min.get(), 0), "max_ev": to_int(self.d_max.get(), 0),
                "shift": to_int(self.d_shift.get(), 0), "per_hour": max(1, to_int(self.d_per.get(), 1)),
                "jitter": to_int(self.d_jit.get(), 0), **self.cf.get()}

    def preview_daily(self):
        d = self.daily_values()
        if not parse_hours(d["hours"]):
            return messagebox.showinfo("Info", "Isi daftar jam dasar dulu (format HH:MM)", parent=self)
        win = tk.Toplevel(self)
        win.title("Pratinjau jadwal acak")
        win.transient(self)
        win.bind("<Escape>", lambda e: win.destroy())
        box = ScrolledText(win, width=60, height=8, wrap="word")
        box.pack(fill="both", expand=True, padx=6, pady=6)

        def run():
            t = gen_daily_times(d)
            box.delete("1.0", "end")
            box.insert("1.0", f"{len(t)} event:\n" + ", ".join(t))
        ttk.Button(win, text="Acak lagi", command=run).pack(side="left", padx=6, pady=6)
        ttk.Button(win, text="Tutup", command=win.destroy).pack(side="right", padx=6, pady=6)
        run()

    def save(self):
        st = self.e_start.get().strip()
        if st:
            try:
                h, m = st.replace(".", ":").split(":")
                assert 0 <= int(h) < 24 and 0 <= int(m) < 60
                st = f"{int(h):02d}:{int(m):02d}"
            except Exception:
                return messagebox.showerror("Error", "Jam mulai Live Abadi harus format HH:MM (atau kosong)", parent=self)
        self.result = {
            "keys": self.keys_box.get("1.0", "end-1c").strip(),
            "keys_auto": bool(self.k_auto.get()), "keys_count": max(1, to_int(self.k_count.get(), 5)),
            "daily": self.daily_values(),
            "rounds": {"on": bool(self.r_on.get()), "min": max(0, to_int(self.r_min.get(), 0)),
                       "max": max(to_int(self.r_min.get(), 0), to_int(self.r_max.get(), 0))},
            "eternal": {
                "on": bool(self.e_on.get()),
                "title": self.e_title.get("1.0", "end-1c").strip(),
                "desc": self.e_desc.get("1.0", "end-1c").strip(),
                "video_mode": self.e_vm.get(), "video_src": self.e_vs.get().strip(),
                "thumb_mode": self.e_tm.get(), "thumb_src": self.e_ts.get().strip(),
                "category": self.e_cat.get(), "tags": self.e_tags.get(), "privacy": self.e_priv.get(),
                "start": st, "days": [k for k, v in self.e_days.items() if v.get()],
                **self.e_tr.get(),
            },
        }
        self.destroy()


# ----------------------------------------------------------------- main app
class AccountDialog(tk.Toplevel):
    """Tambah akun API: Opsi 1 = file client_secret.json, Opsi 2 = paste Client ID + Secret."""

    def __init__(self, parent, title="Tambah Akun API", name_label="Nama Channel",
                 name_hint="Label akun, contoh: SAD (supaya tahu ini channel apa)"):
        super().__init__(parent)
        self.title(title)
        self.transient(parent)
        self.grab_set()
        self.bind("<Escape>", lambda e: self.destroy())
        self.result = None
        self.f_path = tk.StringVar()
        self.p_id = tk.StringVar()
        self.p_sec = tk.StringVar()
        self.login_after = tk.BooleanVar(value=True)
        self.p_name = tk.StringVar()
        nf = ttk.Frame(self, padding=(10, 10, 10, 0))
        nf.pack(fill="x")
        nf.columnconfigure(1, weight=1)
        ttk.Label(nf, text=name_label).grid(row=0, column=0, sticky="w", padx=(0, 10))
        name_entry = ttk.Entry(nf, textvariable=self.p_name)
        name_entry.grid(row=0, column=1, sticky="ew")
        ttk.Label(nf, foreground=MUTED, text=name_hint).grid(
            row=1, column=1, sticky="w", pady=(2, 0))
        self.nb = ttk.Notebook(self)
        self.nb.pack(fill="both", expand=True, padx=8, pady=8)

        t1 = ttk.Frame(self.nb, padding=10)
        self.nb.add(t1, text="Opsi 1: File client_secret.json")
        ttk.Label(t1, wraplength=520, justify="left", text=(
            "Pilih file JSON dari Google Cloud Console (OAuth client tipe Desktop app). "
            "Contoh nama: client_secret_xxxx.apps.googleusercontent.com.json")).pack(anchor="w")
        row = ttk.Frame(t1)
        row.pack(fill="x", pady=8)
        ttk.Entry(row, textvariable=self.f_path, width=60).pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="Pilih...", command=self.browse).pack(side="left", padx=4)

        t2 = ttk.Frame(self.nb, padding=10)
        self.nb.add(t2, text="Opsi 2: Paste Client ID & Secret")
        t2.columnconfigure(1, weight=1)
        ttk.Label(t2, wraplength=520, justify="left", text=(
            "Tinggal copy-paste. Aplikasi membuat file JSON-nya sendiri di folder 'secrets'. "
            "Client ID boleh tanpa akhiran .apps.googleusercontent.com")).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))
        ttk.Label(t2, text="Client ID").grid(row=1, column=0, sticky="w", pady=3)
        ttk.Entry(t2, textvariable=self.p_id, width=60).grid(row=1, column=1, sticky="ew", pady=3)
        ttk.Label(t2, text="Client Secret").grid(row=2, column=0, sticky="w", pady=3)
        ttk.Entry(t2, textvariable=self.p_sec, width=60).grid(row=2, column=1, sticky="ew", pady=3)

        ttk.Checkbutton(self, variable=self.login_after, text=(
            "Langsung Login / Tes setelah ditambahkan (hapus centang kalau mau Import Backup "
            "yang sudah berisi token login)")).pack(anchor="w", padx=12)
        bf = ttk.Frame(self)
        bf.pack(fill="x", padx=8, pady=8)
        ttk.Button(bf, text="OK", style="Accent.TButton", command=self.ok).pack(side="right", padx=4)
        ttk.Button(bf, text="Batal", command=self.destroy).pack(side="right")
        name_entry.focus_set()
        fit_dialog(self)
        self.wait_window()

    def browse(self):
        p = filedialog.askopenfilename(title="Pilih client_secret.json", filetypes=[("JSON", "*.json")],
                                       parent=self)
        if p:
            self.f_path.set(p)

    def ok(self):
        tag = uuid.uuid4().hex[:6]   # tiap penambahan = file secret + token sendiri (tidak tercampur channel lain)
        try:
            if self.nb.index("current") == 0:
                src = self.f_path.get().strip().strip('"')
                if not src:
                    raise ValueError("Pilih file JSON dulu")
                path = import_secret_file(src, tag)
            else:
                path = save_secret_from_paste(self.p_id.get(), self.p_sec.get(), tag)
        except Exception as e:
            return messagebox.showerror("Error", str(e), parent=self)
        self.result = (path, bool(self.login_after.get()), self.p_name.get().strip())
        self.destroy()


class ApiDialog(tk.Toplevel):
    """API YouTube (Client ID/Secret) milik SATU channel: status, kuota, urutan prioritas, tambah, hapus."""
    COLS = [("no", "#", 30), ("name", "Nama API", 110), ("cid", "Client ID", 190),
            ("token", "Token", 130), ("quota", "Kuota hari ini (perkiraan)", 210), ("status", "Status", 300)]

    def __init__(self, app, chan):
        super().__init__(app)
        self.app, self.chan = app, chan
        self.title(f"API YouTube - {chan_name(chan)}")
        self.geometry("1100x620")
        self.minsize(900, 480)
        self.transient(app)
        self.bind("<Escape>", lambda e: self.destroy())

        # --- judul + tombol Tambah API (selalu terlihat di atas)
        head = ttk.Frame(self, padding=(18, 16, 18, 6))
        head.pack(fill="x")
        tk.Label(head, text="\u2699", font=F(15, True), fg=P["info"], bg=blend(P["bg"], P["info"], 0.2),
                 width=3, pady=4).pack(side="left", padx=(0, 12))
        tb = ttk.Frame(head)
        tb.pack(side="left")
        ttk.Label(tb, text=f"API YouTube - {chan_name(chan)}", font=F(14, True)).pack(anchor="w")
        ttk.Label(tb, style="Muted.TLabel",
                  text="Client ID / Secret Google yang dipakai channel ini untuk membuat event live."
                  ).pack(anchor="w")
        ttk.Button(head, text="\uff0b  Tambah API", style="Accent.TButton",
                   command=self.add_api).pack(side="right")

        # --- tombol aksi di BAWAH: dipasang lebih dulu supaya tidak terpotong kalau jendela pendek
        bar = ttk.Frame(self, padding=(14, 6, 14, 14))
        bar.pack(side="bottom", fill="x")
        for text, cmd, sty in [("Login / Tes", self.test_one, "TButton"), ("Tes Semua", self.test_all, "TButton"),
                               ("\u25b2 Naik", lambda: self.move(-1), "TButton"),
                               ("\u25bc Turun", lambda: self.move(1), "TButton"),
                               ("Ubah Nama...", self.rename, "TButton"), ("Tandai Aktif", self.unmark, "TButton"),
                               ("Hapus", self.delete_api, "Danger.TButton"),
                               ("Hapus yang Rusak", self.delete_broken, "Danger.TButton")]:
            ttk.Button(bar, text=text, command=cmd, style=sty).pack(side="left", padx=(0, 6))
        ttk.Button(bar, text="Tutup", command=self.destroy).pack(side="right")

        self.info = ttk.Label(self, justify="left", wraplength=1040, font=F(10, True))
        self.info.pack(fill="x", padx=18, pady=(6, 0))
        self.note = ttk.Label(self, justify="left", wraplength=1040, style="Muted.TLabel")
        self.note.pack(fill="x", padx=18, pady=(2, 0))
        self.warn = ttk.Label(self, foreground=DANGER, justify="left", wraplength=1040)
        self.warn.pack(fill="x", padx=18, pady=(4, 0))
        self.bind("<Configure>", lambda e: [w.config(wraplength=max(300, self.winfo_width() - 50))
                                            for w in (self.info, self.note, self.warn)] if e.widget is self else None)
        mid = ttk.Frame(self)
        mid.pack(fill="both", expand=True, padx=14, pady=8)
        self.tree = ttk.Treeview(mid, columns=[c[0] for c in self.COLS], show="headings", selectmode="browse")
        for cid, text, w in self.COLS:
            self.tree.heading(cid, text=text)
            self.tree.column(cid, width=w, anchor="w", stretch=(cid == "status"))
        sb = ttk.Scrollbar(mid, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="left", fill="y")
        self.tree.bind("<Delete>", lambda e: self.delete_api())
        self.refresh()
        self.after(2000, self._tick)
        self.after(20, lambda: center_window(self))

    def _tick(self):
        try:
            if self.winfo_exists():
                self.refresh()
                self.after(2000, self._tick)
        except Exception:
            pass

    def sel(self):
        it = self.tree.selection()
        lst = pool(self.chan)
        if not it or int(it[0]) >= len(lst):
            messagebox.showinfo("Info", "Pilih satu API di daftar dulu", parent=self)
            return None
        return lst[int(it[0])]

    def refresh(self):
        lst = pool(self.chan)
        keep = self.tree.selection()
        self.tree.delete(*self.tree.get_children())
        active = pick_api(self.chan)
        chans = set()
        for i, p in enumerate(lst):
            with QLOCK:
                q = dict(_q(p))
            if q["full"]:
                qtxt = f"PENUH (reset sekitar jam {reset_text()})"
            else:
                qtxt = f"terpakai ~{q['used']:,} / sisa ~{max(0, QUOTA_DAILY - q['used']):,}"
            st = (CONF.get("api_status") or {}).get(p) or {}
            if st:
                stxt = ("" if st.get("ok") else "ERROR - ") + str(st.get("msg", ""))[:120] + f" ({st.get('at', '')})"
                if st.get("ok") and st.get("ch"):
                    chans.add(st["ch"])
            else:
                stxt = "belum dites"
            if p == active:
                stxt = "[DIPAKAI] " + stxt
            cid = secret_cid(p)
            self.tree.insert("", "end", iid=str(i), values=(
                i + 1, api_label(p, self.chan), (cid.replace(".apps.googleusercontent.com", "") or "?")[:30],
                "login OK" if token_state(p).startswith("sudah login") else token_state(p), qtxt, stxt))
        if keep and keep[0] in self.tree.get_children():
            self.tree.selection_set(keep[0])
        nk = len(parse_keys(get_chan(self.chan)["keys"]))
        self.info.config(text=(
            f"Channel: {chan_name(self.chan)}   |   Stream key tersimpan: {nk}   |   "
            f"API dipakai sekarang: {api_label(active, self.chan) if active else '-'}"))
        self.note.config(text=(
            "Urutan = prioritas: API paling atas dipakai dulu. Kalau kuotanya habis, otomatis pindah ke API "
            f"berikutnya di channel ini, dan kembali ke atas setelah kuota reset (sekitar jam {reset_text()}). "
            "Semua API di sini harus login dengan akun Google pemilik channel ini. "
            "Angka kuota hanya perkiraan dari aplikasi (Google tidak menyediakan angka sisa kuota)."))
        if not lst:
            self.warn.config(foreground=WARN, text="Channel ini belum punya API. Klik \u201c\uff0b Tambah API\u201d di "
                             "kanan atas, pilih file client secret (JSON) dari Google Cloud, lalu login.")
        elif len(chans) > 1:
            self.warn.config(foreground=DANGER, text="PERINGATAN: API di daftar ini login ke channel YANG BERBEDA. "
                             "Hapus yang salah lalu login ulang dengan akun pemilik channel.")
        else:
            self.warn.config(text="")

    def add_api(self):
        dlg = AccountDialog(self, title="Tambah API YouTube", name_label="Nama API",
                            name_hint="Label bebas, contoh: API 2 (project cadangan)")
        if not dlg.result:
            return
        p, do_login, name = dlg.result
        cid = secret_cid(p)
        if cid and any(secret_cid(x) == cid for x in pool(self.chan)):
            try:
                os.remove(p)
            except OSError:
                pass
            return messagebox.showinfo("Info", "Client ID ini sudah ada di channel ini.", parent=self)
        materialize_pool(self.chan).append(p)
        if name:
            CONF.setdefault("api_names", {})[p] = name
        self.app.save_conf()
        self.refresh()
        log(f"API ditambahkan ke channel {chan_name(self.chan)}: {api_label(p, self.chan)} ({token_state(p)})")
        if do_login:
            self.app.test_login(p)

    def test_one(self):
        p = self.sel()
        if p:
            self.app.test_login(p)

    def test_all(self):
        lst = pool(self.chan)

        def work():
            for p in lst:
                if not token_state(p).startswith("sudah login"):
                    set_api_status(p, False, "Belum login - klik Login / Tes")
                else:
                    verify_api(p)
            log(f"Tes semua API channel {chan_name(self.chan)} selesai")
        threading.Thread(target=work, daemon=True).start()

    def move(self, d):
        p = self.sel()
        if not p:
            return
        lst = materialize_pool(self.chan)
        i = lst.index(p)
        j = i + d
        if 0 <= j < len(lst):
            lst[i], lst[j] = lst[j], lst[i]
            self.app.save_conf()
            self.refresh()
            self.tree.selection_set(str(j))

    def rename(self):
        p = self.sel()
        if not p:
            return
        n = simpledialog.askstring("Ubah Nama API", "Nama untuk API ini:", initialvalue=api_label(p, self.chan),
                                   parent=self)
        if n is None:
            return
        nm = CONF.setdefault("api_names", {})
        if n.strip():
            nm[p] = n.strip()
        else:
            nm.pop(p, None)
        self.app.save_conf()
        self.refresh()

    def unmark(self):
        p = self.sel()
        if p:
            quota_clear(p)
            self.refresh()

    def delete_api(self):
        p = self.sel()
        if not p:
            return
        extra = "\n\nChannel ini akan tidak punya API sama sekali." if len(pool(self.chan)) <= 1 else ""
        if not messagebox.askyesno("Hapus API", f"Hapus {api_label(p, self.chan)} dari channel "
                                   f"{chan_name(self.chan)}?\nToken login-nya ikut dihapus.{extra}", parent=self):
            return
        name = api_label(p, self.chan)
        remove_api(self.chan, p)
        self.app.save_conf()
        self.refresh()
        log(f"API {name} dihapus dari channel {chan_name(self.chan)}")

    def delete_broken(self):
        lst = pool(self.chan)
        bad = [p for p in lst if ((CONF.get("api_status") or {}).get(p) or {}).get("ok") is False
               and not quota_is_full(p)]
        if not bad:
            return messagebox.showinfo("Info", "Tidak ada API yang berstatus ERROR. Klik 'Tes Semua' dulu.",
                                       parent=self)
        names = "\n".join("- " + api_label(p, self.chan) for p in bad)
        if not messagebox.askyesno("Hapus yang Rusak", f"Hapus API yang gagal dites ini?\n\n{names}", parent=self):
            return
        for p in bad:
            remove_api(self.chan, p)
        self.app.save_conf()
        self.refresh()
        log(f"{len(bad)} API rusak dihapus dari channel {chan_name(self.chan)}")


# ----------------------------------------------------------------- warna status
STATUS_STYLE = {   # jenis -> (warna teks, warna latar atau None = ikut selang-seling), ikon
    "live": ("#f1f7f4", "#12302a", "\u25cf"),
    "prep": ("#e6eefc", "#17243d", "\u25d0"),
    "wait": (P["text"], None, "\u25cb"),
    "done": (P["faint"], None, "\u2714"),
    "err": ("#ffb4b4", "#321c22", "\u2716"),
    "off": (P["faint"], None, "\u2013"),
}
ROW_BG = (P["surface"], P["stripe"])


_DAY_ID = {"Mon": "Sen", "Tue": "Sel", "Wed": "Rab", "Thu": "Kam", "Fri": "Jum", "Sat": "Sab", "Sun": "Min"}
_KEY_RE = re.compile(r"^([A-Za-z0-9]{4})(?:-[A-Za-z0-9]{4}){2,4}-([A-Za-z0-9]{4})$")


def fmt_no(v):
    """1.2 -> 01.2 ; angka tunggal -> 01 ; simbol (~, \u221e) apa adanya."""
    s = str(v)
    head, dot, tail = s.partition(".")
    return (head.zfill(2) + dot + tail) if head.isdigit() else s


def fmt_days(v):
    s = str(v)
    return ", ".join(_DAY_ID.get(x.strip(), x.strip()) for x in s.split(",")) if re.fullmatch(r"[A-Za-z, ]+", s) and "," in s or s in _DAY_ID else s


def mask_key(v):
    """abcd-1111-2222-3333 -> abcd-\u2022\u2022\u2022\u2022-\u2022\u2022\u2022\u2022-3333 (stream key tidak terbuka penuh di layar)."""
    s = str(v)
    m = re.match(r"^([A-Za-z0-9]{4})((?:-[A-Za-z0-9]{4}){1,3})-([A-Za-z0-9]{4})( \+\d+)?$", s)
    if not m:
        return s
    mid = "-".join("\u2022\u2022\u2022\u2022" for _ in m.group(2).strip("-").split("-"))
    return f"{m.group(1)}-{mid}-{m.group(3)}{m.group(4) or ''}"


def fmt_video(v):
    s = str(v)
    return s if len(s) <= 18 else s[:17] + "\u2026"


def status_kind(st):
    st = st or ""
    if st.startswith("LIVE"):
        return "live"
    if st.startswith("Error") or "error" in st.lower():
        return "err"
    if st.startswith(("Menyiapkan", "Menyalakan", "Membuat")):
        return "prep"
    if st.startswith(("Selesai", "Sudah jalan")):
        return "done"
    if st.startswith(("Auto OFF", "Jadwal OFF", "Dihentikan", "Terlewat")):
        return "off"
    return "wait"


def log_tag(line):
    """Warna baris log: merah = LIVE, biru tebal = langkah, abu = selesai/menunggu, dst."""
    low = line.lower()
    if "ffmpeg:" in low:
        return "warn"
    if "error" in low or "gagal" in low:
        return "err"
    if "peringatan" in low or "petunjuk" in low:
        return "warn"
    if "live" in low and ("streaming" in low or "success" in low or "ffmpeg jalan" in low
                          or "dimulai" in low or "tersambung" in low):
        return "live"
    if any(k in low for k in ("membuat event", "membuat live stream", "menyiapkan", "auto translate:")):
        return "step"
    if any(k in low for k in ("selesai", "menunggu", "berhenti", "dibiarkan", "sudah jalan")):
        return "dim"
    if any(k in low for k in ("terpasang", "login youtube ok", "aplikasi siap", "disimpan", "ditambahkan")):
        return "ok"
    return ""


_CPU_PREV = [None]


def sys_usage():
    """(CPU %, RAM %) seluruh sistem. psutil kalau ada; kalau tidak Windows API / /proc."""
    try:
        import psutil
        return psutil.cpu_percent(None), psutil.virtual_memory().percent
    except Exception:
        pass
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        class FT(ctypes.Structure):
            _fields_ = [("lo", wintypes.DWORD), ("hi", wintypes.DWORD)]

        class MS(ctypes.Structure):
            _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
                        ("a", ctypes.c_ulonglong), ("b", ctypes.c_ulonglong), ("c", ctypes.c_ulonglong),
                        ("d", ctypes.c_ulonglong), ("e", ctypes.c_ulonglong), ("f", ctypes.c_ulonglong),
                        ("g", ctypes.c_ulonglong)]
        idle, kern, user = FT(), FT(), FT()
        ctypes.windll.kernel32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kern), ctypes.byref(user))
        v = lambda f: (f.hi << 32) | f.lo
        cur = (v(idle), v(kern) + v(user))
        prev, _CPU_PREV[0] = _CPU_PREV[0], cur
        cpu = 0.0
        if prev and cur[1] > prev[1]:
            cpu = max(0.0, min(100.0, 100.0 * (1 - (cur[0] - prev[0]) / (cur[1] - prev[1]))))
        ms = MS()
        ms.dwLength = ctypes.sizeof(MS)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms))
        return cpu, float(ms.dwMemoryLoad)
    f = open("/proc/stat").readline().split()[1:]
    n = list(map(int, f))
    cur = (n[3] + n[4], sum(n))
    prev, _CPU_PREV[0] = _CPU_PREV[0], cur
    cpu = 0.0
    if prev and cur[1] > prev[1]:
        cpu = 100.0 * (1 - (cur[0] - prev[0]) / (cur[1] - prev[1]))
    mi = {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo") if ":" in l}
    return cpu, 100.0 * (1 - mi["MemAvailable"] / mi["MemTotal"])


class App(tk.Tk):
    COLS = [("no", "NO", 46), ("channel", "CHANNEL", 112), ("title", "JUDUL LIVE", 250),
            ("video", "VIDEO", 105), ("days", "HARI", 92), ("time", "JAM", 78),
            ("dur", "DURASI", 66), ("key", "STREAM KEY", 150), ("status", "STATUS", 160),
            ("aksi", "", 46)]
    FINAL = ("Selesai/Habis Durasi", "Error")

    def __init__(self):
        set_app_id()
        super().__init__()
        apply_theme(self)
        self.title(APP_NAME)
        self.geometry("1360x800")
        self.minsize(1120, 780)
        try:
            self.iconbitmap(default=ICON_FILE)
        except Exception:
            pass
        install_edit_keys(self)
        self.sessions = []
        self.status = {}   # id sesi -> status terakhir (kalau tidak sedang jalan)
        self.rstat = {}    # rid -> status runner yang aktif
        self.keys = {}
        self.bags = {}     # akun -> antrean sesi untuk mode acak harian
        self.plan_cache = {}  # (sesi, tanggal, jam) -> judul yang sudah digenerate
        self.drive_lists = {}
        self.drive_times = {}
        self.plan_dirty = False
        self.plan_lock = threading.RLock()
        self.aid_map = {}
        self.conf = {"accounts": []}
        self.conf_lock = threading.Lock()
        self.load_conf()
        global CONF, SAVE_CONF, PASTE_HOOK
        PASTE_HOOK = self.ask_login
        CONF = self.conf
        SAVE_CONF = self.save_conf
        self.load_data()
        if dedupe_accounts(self.conf, self.sessions):
            self.save_conf()
            self.save_data()
            log("Akun ganda (client_secret yang sama) digabung")
        self.build()
        self.refresh()
        self.after(200, self.pump)
        threading.Thread(target=self.scheduler, daemon=True).start()
        threading.Thread(target=vertical_worker, daemon=True).start()
        self.queue_vertical()
        log("Aplikasi siap. ffmpeg: " + (find_ffmpeg() or "TIDAK DITEMUKAN"))
        self.log_accounts()
        self.snapshot("mulai")
        self.auto_backup()
        for a in self.conf["accounts"]:
            log(f"Jadwal [{chan_name(a)}]: " + ("AKTIF" if self.sched_on(a) else "NONAKTIF - tekan Aktifkan Jadwal bila sudah siap")
                + f" | Live Abadi: " + ("ON" if self.auto_on(a) else "OFF (centang di sidebar)"))

    # ---- persistence
    def load_conf(self):
        if os.path.exists(CONF_FILE):
            try:
                self.conf = json.load(open(CONF_FILE, encoding="utf-8"))
            except Exception:
                pass
        self.conf.setdefault("accounts", [])
        self.conf.setdefault("chan", {})
        self.conf.setdefault("plans", {})
        self.conf.setdefault("names", {})
        self.conf.setdefault("auto_on", True)

    def save_conf(self):
        with self.conf_lock:
            json.dump(self.conf, open(CONF_FILE, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
        self.auto_backup()

    def auto_backup(self):
        """Backup lengkap terbaru otomatis (tidak ditulis kalau masih kosong, agar tidak menimpa)."""
        if not self.conf.get("accounts") and not self.sessions:
            return
        try:
            os.makedirs(BACKUP_DIR, exist_ok=True)
            export_backup(self.conf, self.sessions, os.path.join(BACKUP_DIR, "plive-backup-latest.json"))
        except Exception:
            pass

    def snapshot(self, tag):
        """Salinan cadangan bertanggal di folder 'backup' (disimpan 15 terakhir)."""
        if not self.conf.get("accounts") and not self.sessions:
            return
        try:
            os.makedirs(BACKUP_DIR, exist_ok=True)
            fn = f"plive-{tag}-{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
            export_backup(self.conf, self.sessions, os.path.join(BACKUP_DIR, fn))
            snaps = sorted((f for f in os.listdir(BACKUP_DIR)
                            if f.startswith("plive-") and f != "plive-backup-latest.json" and f.endswith(".json")),
                           key=lambda f: os.path.getmtime(os.path.join(BACKUP_DIR, f)))
            for f in snaps[:-15]:
                os.remove(os.path.join(BACKUP_DIR, f))
        except Exception:
            pass

    def auto_on(self, acc=None):
        """Live Abadi (centang sidebar) aktif untuk channel `acc`."""
        acc = acc or self.acc_var.get()
        return bool(get_chan(acc)["auto_on"]) if acc else False

    def sched_on(self, acc=None):
        """Jadwal (mingguan + acak harian) channel `acc` aktif - diatur tombol Aktifkan Jadwal."""
        acc = acc or self.acc_var.get()
        return bool(get_chan(acc)["sched_on"]) if acc else False

    def set_sched(self, acc, on):
        self.conf.setdefault("chan", {}).setdefault(acc, {})["sched_on"] = bool(on)
        self.save_conf()
        log(f"{'AKTIF' if on else 'NONAKTIF'} Jadwal [{chan_name(acc)}]: jadwal mingguan & acak harian "
            + ("berjalan sesuai jam" if on else "dihentikan (live yang sedang tayang dibiarkan sampai habis)"))
        self.refresh()

    def off_sched(self, accs=None):
        """Tombol 'Stop Jadwal': jadwal channel terpilih berhenti, live yang sedang tayang dibiarkan."""
        if accs is None:
            accs = self.pick_channels("Stop Jadwal", "Stop Jadwal",
                                      "Jadwal channel yang dicentang dimatikan. Live yang sedang tayang tetap jalan.")
        for acc in accs or []:
            if self.sched_on(acc):
                self.set_sched(acc, False)

    def load_data(self, path=DATA_FILE):
        if os.path.exists(path):
            try:
                self.sessions = json.load(open(path, encoding="utf-8"))
            except Exception as e:
                messagebox.showerror("Error", f"Gagal muat data: {e}")

    def save_data(self, path=DATA_FILE):
        json.dump(self.sessions, open(path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
        if path == DATA_FILE:
            self.auto_backup()
            self.queue_vertical()

    def queue_vertical(self):
        """Antrekan video lokal milik sesi vertikal supaya sudah jadi sebelum jam live."""
        try:
            for x in list(self.sessions):
                style, mode, src = x.get("vertical"), x.get("video_mode", ""), x.get("video_src", "")
                if not style or mode.startswith("GDrive"):
                    continue
                if mode.startswith("File"):
                    files = [src] if os.path.isfile(src) else []
                else:
                    files = local_files(src, VIDEO_EXT)
                for p in files:
                    key = (os.path.abspath(p), style, int(os.path.getmtime(p)))
                    if key not in _VERT_SEEN:
                        _VERT_SEEN.add(key)
                        VERT_QUEUE.put((p, style))
        except Exception as e:
            log(f"Antrean video vertikal gagal: {e}")

    # ---- UI
    # ---- UI
    def _nav(self, parent, glyph, text, cmd, danger=False):
        b = ttk.Button(parent, text=f"{glyph}   {text}", command=cmd,
                       style="NavDanger.TButton" if danger else "Nav.TButton")
        b.pack(fill="x", padx=10, pady=0)
        return b

    def _cap(self, parent, text):
        ttk.Label(parent, text=text, style="Cap.TLabel").pack(anchor="w", padx=22, pady=(11, 3))

    def build(self):
        root = ttk.Frame(self)
        root.pack(fill="both", expand=True)

        # ================= SIDEBAR
        side = ttk.Frame(root, style="Side.TFrame", width=236)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)
        ttk.Frame(root, width=1, style="Surface2.TFrame").pack(side="left", fill="y")

        brand = ttk.Frame(side, style="Side.TFrame", padding=(20, 16, 16, 2))
        brand.pack(fill="x")
        logo = tk.Canvas(brand, width=38, height=38, bg=P["side"], highlightthickness=0)
        logo.create_oval(1, 1, 37, 37, fill=P["accent"], outline="")
        logo.create_polygon(15, 11, 15, 27, 28, 19, fill="#ffffff", outline="")
        logo.create_oval(27, 2, 36, 11, fill=P["danger"], outline=P["side"], width=2)
        logo.pack(side="left")
        bt = ttk.Frame(brand, style="Side.TFrame")
        bt.pack(side="left", padx=(12, 0))
        ttk.Label(bt, text="Plive", style="Side.TLabel", font=F(16, True)).pack(anchor="w")
        ttk.Label(bt, text=APP_NAME.replace("LiveStreamer ", "versi "), style="SideMuted.TLabel").pack(anchor="w")

        self._cap(side, "AKUN AKTIF")
        self.acc_var = tk.StringVar()
        self.acc_disp = tk.StringVar()
        self.acc_map = {}
        self.acc_cb = ttk.Combobox(side, textvariable=self.acc_disp, state="readonly")
        self.acc_cb.pack(fill="x", padx=18)
        self.acc_info = ttk.Label(side, text="", style="SideMuted.TLabel", wraplength=196, justify="left")
        self.acc_info.pack(anchor="w", padx=20, pady=(6, 0))
        self.acc_cb.bind("<<ComboboxSelected>>", lambda e: (
            self.acc_var.set(self.acc_map.get(self.acc_disp.get(), "")), self.update_acc_info()))
        self.refresh_accounts()

        self._cap(side, "JADWAL")
        self._nav(side, "\uff0b", "Tambah Jadwal...", self.add)
        self._cap(side, "AKUN")
        self._nav(side, "\uff0b", "Tambah Akun...", self.add_account)
        self._nav(side, "\u270e", "Ubah Nama...", self.rename_account)
        self._nav(side, "\u2192", "Login / Tes", self.test_login)
        self._nav(side, "\u2699", "API YouTube...", self.api_manager)
        self._nav(side, "\u2715", "Hapus Akun...", self.delete_account, danger=True)
        self._cap(side, "CHANNEL")
        self._nav(side, "\u2692", "Stream Key...", lambda: self.channel_settings(tab=0))
        self._nav(side, "\u221e", "Live Abadi...", lambda: self.channel_settings(tab=2))
        self._nav(side, "\u2630", "Pengaturan Channel...", self.channel_settings)
        self._cap(side, "DATA")
        self._nav(side, "\u2193", "Import Backup", self.import_backup_ui)
        self._nav(side, "\u2191", "Export Backup", self.export_backup_ui)

        # bawah: Auto Live PER CHANNEL (tiap channel punya centang sendiri)
        bottom = ttk.Frame(side, style="Side.TFrame", padding=(18, 0, 18, 14))
        bottom.pack(side="bottom", fill="x")
        ttk.Separator(bottom).pack(fill="x", pady=(0, 10))
        ttk.Label(bottom, text="LIVE ABADI PER CHANNEL", style="Cap.TLabel").pack(anchor="w")
        ttk.Label(bottom, text="Centang = Live Abadi jalan.", style="SideMuted.TLabel").pack(anchor="w", pady=(2, 4))
        self.auto_box = ttk.Frame(bottom, style="Side.TFrame")
        self.auto_box.pack(fill="x")
        self.auto_vars = {}
        self._auto_sig = None
        self.update_auto_btn()
        self.update_acc_info()

        # ================= AREA UTAMA
        main = ttk.Frame(root, padding=(24, 20, 24, 12))
        main.pack(side="left", fill="both", expand=True)

        head = ttk.Frame(main)
        head.pack(fill="x")
        hl = ttk.Frame(head)
        hl.pack(side="left")
        ttk.Label(hl, text="Jadwal Live", style="Title.TLabel").pack(anchor="w")
        self.foot = ttk.Label(hl, text="", style="Muted.TLabel")
        self.foot.pack(anchor="w", pady=(2, 0))
        hr = ttk.Frame(head)
        hr.pack(side="right")
        self.clock_lbl = ttk.Label(hr, text="", style="Clock.TLabel")
        self.clock_lbl.pack(anchor="e")
        self.date_lbl = ttk.Label(hr, text="", style="Muted.TLabel")
        self.date_lbl.pack(anchor="e")

        cards = ttk.Frame(main)
        cards.pack(fill="x", pady=(16, 14))
        self.stat_live = StatCard(cards, "LIVE SEKARANG", P["ok"])
        self.stat_wait = StatCard(cards, "MENUNGGU", P["info"])
        self.stat_done = StatCard(cards, "SELESAI", P["accent"])
        self.stat_err = StatCard(cards, "ERROR", P["danger"])
        for i, c in enumerate((self.stat_live, self.stat_wait, self.stat_done, self.stat_err)):
            cards.columnconfigure(i, weight=1, uniform="stat")
            c.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 6, 0 if i == 3 else 6))

        tb = ttk.Frame(main)
        tb.pack(fill="x", pady=(0, 10))
        ttk.Button(tb, text="\uff0b  Tambah Jadwal", style="Accent.TButton", command=self.add).pack(side="left")
        ttk.Frame(tb, width=10).pack(side="left")
        for text, cmd, sty in [("Edit", self.edit, "Tool"), ("Duplikasi", self.dup, "Tool"),
                               ("Hapus", self.delete, "ToolDanger")]:
            ttk.Button(tb, text=text, command=cmd, style=f"{sty}.TButton").pack(side="left", padx=1)
        tb2 = ttk.Frame(main)
        # filter channel: pilih 1 channel supaya tabel hanya menampilkan jadwal channel itu
        self.chan_filter = tk.StringVar(value=ALL_CH)
        self._seen = set()
        self.filter_cb = ttk.Combobox(tb, textvariable=self.chan_filter, values=[ALL_CH], state="readonly", width=22)
        self.filter_cb.pack(side="right")
        ttk.Label(tb, text="\u25bd  Channel", style="Muted.TLabel", font=F(9, True)).pack(side="right", padx=(0, 6))
        self.filter_cb.bind("<<ComboboxSelected>>", lambda e: (self.filter_cb.selection_clear(), self.refresh()))

        tb2.pack(fill="x", pady=(0, 10), after=tb)
        for text, cmd, sty in [("\u25b6  Aktifkan Jadwal", self.start_now, "Tool"),
                               ("\u2759\u2759  Stop Jadwal", self.off_sched, "Tool"),
                               ("\u25a0  Stop Live", self.stop, "Tool"),
                               ("\u2716  Stop All", self.stop_everything, "ToolDanger")]:
            ttk.Button(tb2, text=text, command=cmd, style=f"{sty}.TButton").pack(side="left", padx=(0, 2))

        # --- status bawah
        sbar = ttk.Frame(main)
        sbar.pack(side="bottom", fill="x", pady=(10, 0))
        ff = find_ffmpeg()
        ttk.Label(sbar, style="Muted.TLabel", font=F(9),
                  text=("\u25cf  ffmpeg siap" if ff else "\u25cf  ffmpeg TIDAK ditemukan - live tidak bisa jalan"),
                  foreground=P["ok"] if ff else P["danger"]).pack(side="left")
        for name, cap in (("ram", "RAM"), ("cpu", "CPU")):
            lbl = ttk.Label(sbar, text="--", style="Muted.TLabel", font=F(9, mono=True), width=4, anchor="e")
            lbl.pack(side="right")
            bar = ttk.Progressbar(sbar, style="Meter.Horizontal.TProgressbar", maximum=100, mode="determinate", length=70)
            bar.pack(side="right", padx=(6, 6))
            ttk.Label(sbar, text=cap, style="Muted.TLabel", font=F(9)).pack(side="right")
            ttk.Frame(sbar, width=14).pack(side="right")
            setattr(self, name + "_lbl", lbl)
            setattr(self, name + "_bar", bar)

        pw = ttk.PanedWindow(main, orient="horizontal")     # kiri: tabel jadwal | kanan: LIVE + log
        pw.pack(fill="both", expand=True)

        # --- tabel
        tcard = tk.Frame(pw, bg=P["surface"], highlightthickness=1, highlightbackground=P["border"])
        mid = ttk.Frame(tcard, style="Card.TFrame")
        mid.pack(fill="both", expand=True, padx=1, pady=1)
        self.tree = ttk.Treeview(mid, columns=[c[0] for c in self.COLS], show="headings", selectmode="extended")
        self.tree.configure(displaycolumns=[c[0] for c in self.COLS if c[0] != "channel"])
        for cid, text, w in self.COLS:
            self.tree.heading(cid, text=text, anchor="center" if cid == "aksi" else "w")
            self.tree.column(cid, width=w, anchor="center" if cid == "aksi" else "w",
                             stretch=(cid != "aksi"), minwidth=w if cid == "aksi" else 30)
        sb = ttk.Scrollbar(mid, orient="vertical", command=self.tree.yview, style="Card.Vertical.TScrollbar")
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="left", fill="y")
        for kind, (fg, bg, _) in STATUS_STYLE.items():
            for par in (0, 1):
                self.tree.tag_configure(f"{kind}{par}", foreground=fg, background=bg or ROW_BG[par])
        self.empty_lbl = ttk.Label(self.tree, style="Card.TLabel", justify="center", foreground=P["muted"],
                                   text="Belum ada jadwal\nKlik  \uff0b Tambah Jadwal  untuk membuat live pertama.")
        self.daily_map = {}   # iid baris Mode Acak Harian (tanpa sesi) -> (akun, jam)
        self._ri = 0
        self._kc = {}
        self.collapsed = set()
        self.tree.bind("<Double-1>", lambda e: None if str(self.tree.identify_row(e.y)).startswith("grp:") else self.edit())
        self.tree.bind("<Return>", lambda e: self.edit())
        self.tree.bind("<Delete>", lambda e: self.delete())
        self.tree.bind("<Control-a>", self.select_all)
        self.tree.bind("<Control-A>", self.select_all)
        self.tree.bind("<Button-3>", self.tree_menu)
        self.tree.bind("<<TreeviewSelect>>", self.no_group_select)
        self.tree.tag_configure("grp", background=P["surface2"], foreground=P["text"], font=F(10, True))
        self.tree.bind("<Button-1>", self.aksi_click, add="+")
        self.bind("<Control-n>", lambda e: self.add())
        pw.add(tcard, weight=3)

        # --- kolom kanan: panel "SEDANG LIVE" (atas) + log aktivitas (bawah)
        rp = ttk.PanedWindow(pw, orient="vertical")
        pw.add(rp, weight=2)

        vcard = tk.Frame(rp, bg=P["surface"], highlightthickness=1, highlightbackground=P["border"])
        vh = ttk.Frame(vcard, style="Card.TFrame", padding=(14, 8, 10, 6))
        vh.pack(fill="x")
        ttk.Label(vh, text="SEDANG LIVE", style="CardCap.TLabel").pack(side="left")
        self.live_cnt = ttk.Label(vh, text="0 tayang", style="Muted.TLabel", font=F(9, True))
        self.live_cnt.pack(side="right")
        vb = ttk.Frame(vcard, style="Card.TFrame")
        vb.pack(fill="both", expand=True, padx=1, pady=(0, 1))
        self.live_tree = ttk.Treeview(vb, columns=("ch", "judul", "key", "dur"), show="headings",
                                      selectmode="browse", height=5)
        for cid, text, w, st in (("ch", "Channel", 90, True), ("judul", "Judul", 150, True),
                                 ("key", "Key", 56, False), ("dur", "Durasi", 66, False)):
            self.live_tree.heading(cid, text=text, anchor="w")
            self.live_tree.column(cid, width=w, anchor="w", stretch=st, minwidth=40)
        vsb = ttk.Scrollbar(vb, orient="vertical", command=self.live_tree.yview, style="Card.Vertical.TScrollbar")
        self.live_tree.configure(yscrollcommand=vsb.set)
        self.live_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="left", fill="y")
        self.live_tree.tag_configure("lv", foreground=P["ok"])
        self.live_empty = ttk.Label(self.live_tree, style="Card.TLabel", justify="center", foreground=P["muted"],
                                    text="Tidak ada channel yang sedang live")
        self.live_tree.bind("<Double-1>", self.open_live_yt)
        rp.add(vcard, weight=1)

        # --- log
        lcard = tk.Frame(rp, bg=P["surface"], highlightthickness=1, highlightbackground=P["border"])
        lh = ttk.Frame(lcard, style="Card.TFrame", padding=(14, 8, 10, 6))
        lh.pack(fill="x")
        ttk.Label(lh, text="LOG AKTIVITAS", style="CardCap.TLabel").pack(side="left")
        ttk.Button(lh, text="Bersihkan", style="Mini.TButton", command=self.clear_log).pack(side="right")
        ttk.Button(lh, text="Salin", style="Mini.TButton", command=self.copy_log).pack(side="right", padx=(0, 6))
        lb = ttk.Frame(lcard, style="Card.TFrame")
        lb.pack(fill="both", expand=True, padx=1, pady=(0, 1))
        self.logbox = ScrolledText(lb, height=9, width=44, state="disabled", font=F(9, mono=True), wrap="word",
                                   bg="#0a0e14", fg="#c3cedd", padx=14, pady=8, highlightthickness=0)
        self.logbox.pack(fill="both", expand=True)
        self.logbox.tag_configure("live", foreground=P["ok"], font=F(9, True, mono=True))
        self.logbox.tag_configure("step", foreground="#7fb0ff", font=F(9, True, mono=True))
        self.logbox.tag_configure("dim", foreground=P["faint"])
        self.logbox.tag_configure("err", foreground="#ff9a9a", background="#2c1a1f")
        self.logbox.tag_configure("warn", foreground=P["warn"])
        self.logbox.tag_configure("ok", foreground="#6ee7b7")
        rp.add(lcard, weight=2)

        self.sys_tick()

    @staticmethod
    def _fmt_elapsed(sec):
        sec = max(0, int(sec))
        return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"

    def update_live_panel(self):
        """Isi panel 'SEDANG LIVE': semua channel/live yang statusnya LIVE sekarang (diperbarui tiap detik)."""
        rows = {}
        now = time.time()
        for rid, r in list(RUNNING.items()):
            if self.rstat.get(rid) != "LIVE":
                continue
            ss = r.s
            lines = (ss.get("title_src") or "").splitlines()
            title = r.title or ss.get("_title") or (lines[0] if lines else "") or "Live Stream"
            jam = re.match(r"(\d\d)(\d\d)", rid.partition(":")[2])
            if jam:
                title = f"{jam[1]}:{jam[2]}  {title}"
            key = self.keys.get(rid, "") or ""
            rows[rid] = (chan_name(ss.get("api")) if ss.get("api") else "-", title,
                         ("\u2026" + key[-4:]) if key else "-",
                         self._fmt_elapsed(now - r.t_live) if r.t_live else "-")
        tv = self.live_tree
        for iid in tv.get_children():
            if iid not in rows:
                tv.delete(iid)
        for iid, vals in sorted(rows.items(), key=lambda kv: (kv[1][0].lower(), kv[0])):
            if tv.exists(iid):
                tv.item(iid, values=vals)
            else:
                tv.insert("", "end", iid=iid, values=vals, tags=("lv",))
        chans = len({v[0] for v in rows.values()})
        self.live_cnt.config(text=(f"{len(rows)} tayang \u00b7 {chans} channel" if rows else "0 tayang"))
        if rows:
            self.live_empty.place_forget()
        else:
            self.live_empty.place(relx=0.5, rely=0.5, anchor="center")

    def open_live_yt(self, e=None):
        """Dobel klik baris di panel LIVE -> buka siaran itu di browser."""
        iid = self.live_tree.focus()
        r = RUNNING.get(iid)
        if r and r.bid:
            import webbrowser
            webbrowser.open(f"https://www.youtube.com/watch?v={r.bid}")

    def clear_log(self):
        self.logbox.config(state="normal")
        self.logbox.delete("1.0", "end")
        self.logbox.config(state="disabled")

    def copy_log(self):
        self.clipboard_clear()
        self.clipboard_append(self.logbox.get("1.0", "end-1c"))


    def ask_login(self, url, holder):
        """Dipanggil dari thread login: tampilkan dialog tempel di thread utama, tunggu hasilnya."""
        res, ev = {"v": None}, threading.Event()

        def show():
            try:
                res["v"] = PasteLoginDialog(self, url, holder).wait()
            except Exception as ex:
                log(f"Dialog login gagal: {ex}")
            finally:
                ev.set()
        self.after(0, show)
        ev.wait()
        return res["v"]

    def update_auto_btn(self):
        """Gambar ulang daftar centang Auto Live (satu baris per channel). Hanya jika ada yang berubah."""
        if not hasattr(self, "auto_box"):
            return
        accs = list(self.conf["accounts"])
        sig = tuple((a, chan_name(a), self.auto_on(a), bool(get_chan(a)["eternal"]["on"])) for a in accs)
        if sig == self._auto_sig:
            return
        self._auto_sig = sig
        for w in self.auto_box.winfo_children():
            w.destroy()
        self.auto_vars = {}
        if not accs:
            ttk.Label(self.auto_box, text="Belum ada channel", style="SideMuted.TLabel").pack(anchor="w")
            return
        host = self.auto_box
        if len(accs) > 4:     # banyak channel: daftar bisa digulir
            sc = ScrollFrame(self.auto_box, bg=P["side"], pad=(0, 0), body_style="Side.TFrame")
            sc.canvas.configure(height=4 * 29)
            sc.pack(fill="x")
            host = sc.body
        for a in accs:
            on = self.auto_on(a)
            v = tk.BooleanVar(value=on)
            self.auto_vars[a] = v
            row = ttk.Frame(host, style="Side.TFrame")
            row.pack(fill="x")
            nm = chan_name(a)
            ttk.Checkbutton(row, text=(nm if len(nm) <= 17 else nm[:16] + "\u2026"), variable=v,
                            style="Side.TCheckbutton", command=lambda a=a: self.confirm_auto(a)
                            ).pack(side="left", fill="x", expand=True)
            tag = ("\u221e " if get_chan(a)["eternal"]["on"] else "") + ("ON" if on else "OFF")
            ttk.Label(row, text=tag, style="SideMuted.TLabel",
                      foreground=P["ok"] if on else P["faint"]).pack(side="right", padx=(4, 0))

    def auto_summary(self, acc):
        c = get_chan(acc)
        n_w = sum(1 for s in self.sessions if s.get("api") == acc and not s.get("daily"))
        n_d = sum(1 for s in self.sessions if s.get("api") == acc and s.get("daily"))
        return (f"\u2022 Live Abadi: {'ON (tayang terus 24 jam)' if c['eternal']['on'] else 'BELUM diaktifkan di Pengaturan Channel'}\n"
                f"\u2022 Jadwal mingguan ({n_w} sesi) & Acak Harian tidak terpengaruh - diatur tombol Aktifkan Jadwal")

    def confirm_auto(self, acc):
        """Centang/lepas Auto Live satu channel -> selalu minta konfirmasi manual dengan ringkasan isinya."""
        want = self.auto_vars[acc].get()
        nm = chan_name(acc)
        if want:
            ok = messagebox.askyesno(
                f"Aktifkan Live Abadi - {nm}",
                f"Aktifkan Live Abadi untuk channel [{nm}]?\n\n{self.auto_summary(acc)}\n\n"
                "Channel lain tidak terpengaruh.", parent=self)
        else:
            ok = messagebox.askyesno(
                f"Matikan Live Abadi - {nm}",
                f"Matikan Live Abadi untuk channel [{nm}]?\n\nLive Abadi channel ini berhenti. "
                "Jadwal mingguan tetap jalan.\n\nChannel lain tidak terpengaruh.",
                parent=self)
        if not ok:
            self.auto_vars[acc].set(not want)
            return
        self.set_auto(acc, want)

    def set_auto(self, acc, on):
        """Nyalakan/matikan Auto Live untuk SATU channel."""
        self.conf.setdefault("chan", {}).setdefault(acc, {})["auto_on"] = bool(on)
        self.save_conf()
        self.update_auto_btn()
        aid = chan_aid(acc)
        if on:
            for rid in [r for r in PAUSED if aid in str(r)]:
                PAUSED.discard(rid)
            log(f"START Live Abadi [{chan_name(acc)}]: live abadi channel ini aktif")
        else:
            for rid in list(RUNNING):
                if rid.startswith("ET-") and aid in rid:
                    RUNNING[rid].stop()
            log(f"STOP Live Abadi [{chan_name(acc)}]: live abadi channel ini dihentikan (jadwal mingguan tetap jalan)")
        self.refresh()

    def toggle_auto(self, acc=None):
        acc = acc or self.acc_var.get()
        if not acc:
            return messagebox.showinfo("Info", "Pilih/tambah channel dulu")
        self.set_auto(acc, not self.auto_on(acc))

    def refresh_accounts(self):
        self.acc_map = {}
        for a in self.conf["accounts"]:
            d = chan_name(a)
            if d in self.acc_map:
                d = f"{d} ({os.path.basename(a)[:24]})"
            self.acc_map[d] = a
        self.acc_cb["values"] = list(self.acc_map)
        if self.acc_var.get() not in self.conf["accounts"]:
            self.acc_var.set(self.conf["accounts"][0] if self.conf["accounts"] else "")
        cur = self.acc_var.get()
        self.acc_disp.set(next((d for d, a in self.acc_map.items() if a == cur), ""))
        self.update_acc_info()

    def update_acc_info(self):
        a = self.acc_var.get()
        self.update_auto_btn()
        if not a:
            self.acc_info.config(text="Belum ada akun - klik Tambah Akun", foreground=P["warn"])
            return
        st = token_state(a)
        okk = st.startswith("sudah login")
        self.acc_info.config(text=("\u25cf  " + st[0].upper() + st[1:]),
                             foreground=P["ok"] if okk else P["warn"])

    def log_accounts(self):
        for a in self.conf["accounts"]:
            lst = pool(a)
            if len(lst) <= 1:
                log(f"Akun {chan_name(a)}: {token_state(lst[0] if lst else a)}")
            else:
                log(f"Channel {chan_name(a)}: {len(lst)} API - " + "; ".join(
                    f"{api_label(x, a)} " + ("PENUH" if quota_is_full(x) else token_state(x)) for x in lst))

    def delete_account(self):
        """Hapus 1 akun/channel lengkap: semua API + token + pengaturan + sesi milik channel itu."""
        chan = self.acc_var.get()
        if not chan:
            return messagebox.showinfo("Info", "Pilih akun yang mau dihapus dulu")
        apis = pool(chan)
        mine = [x for x in self.sessions if x.get("api") == chan]
        live = [rid for rid, r in list(RUNNING.items()) if r.s.get("api") == chan]
        msg = (f"Hapus akun '{chan_name(chan)}' SELURUHNYA?\n\n"
               f"- {len(apis)} API YouTube + token login-nya\n"
               f"- Pengaturan channel (stream key, acak harian, live abadi)\n"
               f"- {len(mine)} sesi/jadwal milik channel ini\n")
        if live:
            msg += f"- {len(live)} live yang sedang berjalan akan DIHENTIKAN\n"
        msg += "\nCadangan otomatis dibuat dulu di folder 'backup'. Tidak bisa dibatalkan dari aplikasi."
        if not messagebox.askyesno("Hapus Akun", msg, icon="warning"):
            return
        name = chan_name(chan)
        self.snapshot("sebelum-hapus-akun")
        for rid in live:
            try:
                RUNNING[rid].stop()
            except Exception:
                pass
        self.sessions = [x for x in self.sessions if x.get("api") != chan]
        for p in apis:
            remove_api(chan, p)
        aid = chan_aid(chan)
        for rid in [k for k in list(ETERNAL_NEXT) if aid in str(k)]:
            ETERNAL_NEXT.pop(rid, None)
        for rid in [k for k in list(PAUSED) if aid in str(k)]:
            PAUSED.discard(rid)
        self.bags.pop(chan, None)
        self.conf["accounts"] = [a for a in self.conf["accounts"] if a != chan]
        for k in ("chan", "plans", "names", "apis"):
            (self.conf.get(k) or {}).pop(chan, None)
        try:
            d = getattr(self, "api_dlg", None)
            if d is not None and d.winfo_exists():
                d.destroy()
        except Exception:
            pass
        self.save_conf()
        self.save_data()
        self.acc_var.set("")
        self.refresh_accounts()
        self.refresh()
        log(f"Akun {name} dihapus ({len(apis)} API, {len(mine)} sesi). Cadangan ada di folder 'backup'")

    def api_manager(self):
        chan = self.acc_var.get()
        if not chan:
            return messagebox.showinfo("Info", "Pilih/tambah channel dulu")
        try:
            d = getattr(self, "api_dlg", None)
            if d is not None and d.winfo_exists():
                d.destroy()
        except Exception:
            pass
        self.api_dlg = ApiDialog(self, chan)

    def rename_account(self):
        p = self.acc_var.get()
        if not p:
            return messagebox.showinfo("Info", "Pilih/tambah akun dulu")
        n = simpledialog.askstring("Ubah Nama Channel", "Nama channel untuk akun ini:",
                                   initialvalue=chan_name(p), parent=self)
        if n is None:
            return
        names = self.conf.setdefault("names", {})
        if n.strip():
            names[p] = n.strip()
        else:
            names.pop(p, None)
        self.save_conf()
        self.refresh_accounts()
        self.refresh()
        log(f"Nama akun diubah: {chan_name(p)}")

    def add_account(self):
        dlg = AccountDialog(self, title="Tambah Channel (API pertama)")
        if not dlg.result:
            return
        p, do_login, name = dlg.result
        cid = secret_cid(p)
        other = next((a for a in self.conf["accounts"]
                      if cid and any(secret_cid(x) == cid for x in pool(a))), None)
        if other and not messagebox.askyesno(
                "Client ID sama", f"Client ID ini sudah dipakai di channel '{chan_name(other)}'.\n\n"
                "Tetap tambahkan sebagai channel BARU yang terpisah? (token login-nya sendiri, "
                "tidak digabung dengan channel itu)", parent=self):
            try:
                os.remove(p)
            except OSError:
                pass
            return
        same = next((a for a in self.conf["accounts"] if _bn(a).lower() == _bn(p).lower()), None)
        if same:
            p = same
            log(f"Akun {chan_name(p)} sudah ada - tidak ditambahkan dobel")
        else:
            self.conf["accounts"].append(p)
            self.conf.setdefault("chan", {}).setdefault(p, {})["auto_on"] = False   # Live Abadi: centang manual di sidebar
            self.conf["chan"][p]["sched_on"] = False    # jadwal: tombol Aktifkan Jadwal
            self.save_conf()
            log(f"[{chan_name(p)}] jadwal & Live Abadi masih OFF - tekan Aktifkan Jadwal / centang Live Abadi di sidebar bila sudah siap")
        if name:
            self.conf.setdefault("names", {})[p] = name
            self.save_conf()
        self.acc_var.set(p)
        self.refresh_accounts()
        self.refresh()
        st = token_state(p)
        log(f"Akun {chan_name(p)} ditambahkan ({st})")
        if do_login and not st.startswith("sudah login"):
            self.test_login()

    def channel_settings(self, api=None, tab=0):
        api = api or self.acc_var.get()
        if not api:
            return messagebox.showinfo("Info", "Pilih/tambah akun dulu")
        dlg = ChannelDialog(self, api, tab)
        if dlg.result:
            old = get_chan(api)["daily"]
            old_rounds = get_chan(api)["rounds"]
            dlg.result["auto_on"] = get_chan(api)["auto_on"]     # saklar Live Abadi channel dipertahankan
            dlg.result["sched_on"] = get_chan(api)["sched_on"]   # saklar Jadwal channel dipertahankan
            self.conf.setdefault("chan", {})[api] = dlg.result
            sched = ("on", "hours", "min_ev", "max_ev", "shift", "per_hour", "jitter")
            if dlg.result.get("rounds") != old_rounds:
                self.conf.setdefault("round_plan", {}).pop(api, None)   # acak ulang putaran hari ini
            if any(dlg.result["daily"].get(k) != old.get(k) for k in sched):
                self.conf.setdefault("plans", {}).pop(api, None)  # susun ulang jadwal acak hari ini
            self.save_conf()
            log(f"Pengaturan channel {chan_name(api)} disimpan")
            self.refresh()

    def test_login(self, cred=None):
        chan = self.acc_var.get()
        if not chan and not cred:
            return messagebox.showinfo("Info", "Pilih/tambah akun dulu")
        if cred:
            p = cred
        else:
            lst = pool(chan)
            p = next((x for x in lst if not token_state(x).startswith("sudah login")), None) \
                or (lst[0] if lst else chan)
        st = token_state(p)
        # Tanpa pertanyaan: login baru = izin YouTube saja. Token lama yang sudah berizin Drive tetap dipertahankan.
        use_drive = (st == "sudah login")

        def work():
            try:
                from googleapiclient.discovery import build
                if st.startswith("sudah login") and use_drive == (st == "sudah login"):
                    log("Token login sudah ada - tidak perlu login ulang, hanya verifikasi koneksi...")
                else:
                    log("Login: dialog akan muncul (" + ("YouTube + Google Drive" if use_drive else "YouTube saja")
                        + "). Salin link ke browser yang login akun Google PEMILIK channel, "
                        "lalu tempel URL hasil redirect (localhost) ke dialog...")
                creds = get_creds(p, interactive=True, need_drive=use_drive)
                yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
                ch = yt.channels().list(part="snippet", mine=True).execute()
                names = ", ".join(i["snippet"]["title"] for i in ch.get("items", []))
                log(f"Login YouTube OK ({api_label(p)}): {names or '(tidak ada channel)'}")
                set_api_status(p, bool(names), ("OK - " + names) if names else "Login OK tapi akun ini tidak punya channel YouTube",
                               (ch.get("items") or [{}])[0].get("id", ""))
                if use_drive:
                    try:
                        drv = build("drive", "v3", credentials=creds, cache_discovery=False)
                        u = drv.about().get(fields="user(emailAddress)").execute()
                        log(f"Google Drive OK: {u['user']['emailAddress']}")
                    except Exception as e:
                        log(f"Google Drive belum bisa dipakai: {e}  -> aktifkan 'Google Drive API' di Google Cloud Console project ini")
                self.auto_backup()
            except Exception as e:
                log(f"Login gagal: {e}")
                set_api_status(p, False, api_error_text(p, e))
        threading.Thread(target=work, daemon=True).start()

    def session_status(self, s):
        sid = s["id"]
        rids = children(sid)
        active = [r for r in rids if r in self.rstat]
        live = [r for r in active if self.rstat[r] == "LIVE"]
        if live:
            return "LIVE" if len(live) == 1 else f"LIVE x{len(live)}"
        if active:
            return self.rstat[active[0]]
        return self.status.get(sid, "Menunggu Jadwal")

    def slot_entry(self, s, t):
        p = (self.conf.get("slot_plan") or {}).get(s["id"]) or {}
        if p.get("date") != dt.datetime.now().strftime("%Y-%m-%d"):
            return None
        return (p.get("slots") or {}).get(t)

    def _load_drive_list(self, fid):
        if fid in self.drive_lists and (self.drive_lists[fid] is None
                                        or time.time() - self.drive_times.get(fid, 0) < 600):
            return
        self.drive_lists.setdefault(fid, None)
        self.drive_times[fid] = time.time()

        def go():
            try:
                lst = _pub_list(fid)
            except Exception as ex:
                log(f"Daftar folder Drive gagal dimuat (coba lagi 60 detik): {ex}")
                time.sleep(60)
                self.drive_lists.pop(fid, None)
                self.plan_dirty = True
                return
            if not lst:
                log("Folder Drive terbaca kosong (cek folder dibagikan 'Siapa saja yang memiliki link')")
                time.sleep(60)
                self.drive_lists.pop(fid, None)
                self.plan_dirty = True
                return
            log(f"Folder Drive dimuat: {len(lst)} file -> jatah acak per jadwal dibuat")
            self.drive_lists[fid] = lst
            self.plan_dirty = True    # tabel diperbarui oleh sys_tick (thread utama)
        threading.Thread(target=go, daemon=True).start()

    def _plan_media(self, mode, src, exts, kind, used=()):
        """Jatah 1 file untuk 1 jadwal (shuffle-bag, tanpa ulang). Return (pick, nama) atau None."""
        if mode == "GDriveFolder" and DRIVE_PUBLIC:
            fid = drive_id(src)
            if not fid:
                return None
            self._load_drive_list(fid)          # muat / segarkan di latar
            lst = self.drive_lists.get(fid)
            if lst is None:
                return None
            files = [f for f in lst if f[1].lower().endswith(exts)]
            if not files:
                return None
            name, ids = "D|" + fid + "|" + ",".join(exts[:2]), [f[0] for f in files]
            # utamakan yang belum dijatah hari ini; baru boleh berulang bila semua sudah terpakai
            got = bag_pick(name, ids, ok=lambda i: i not in used) or bag_pick(name, ids)
            return (got, next((f[1] for f in files if f[0] == got), got)) if got else None
        if mode.startswith("File") or mode.startswith("GDrive"):
            return None
        files = local_files(src, exts)
        name = local_bag(src, exts)
        got = (bag_pick(name, files, ok=lambda i: i not in used) or bag_pick(name, files)) if files else None
        return (got, os.path.basename(got)) if got else None

    def build_slot_plan(self):
        """Acak & jatah di AWAL: tiap jadwal hari ini langsung dapat stream key, video, thumbnail (tanpa ulang)."""
        with self.plan_lock:
            now = dt.datetime.now()
            today = now.strftime("%Y-%m-%d")
            sp = self.conf.setdefault("slot_plan", {})
            ids = {x["id"] for x in self.sessions}
            changed = False
            for sid in [k for k in sp if k not in ids]:
                del sp[sid]
                changed = True
            for s in self.sessions:
                if s.get("daily") or DAYS[now.weekday()] not in s["days"]:
                    continue
                if max(1, to_int(s.get("copies"), 1)) > 1:
                    continue         # live serentak: tiap live dijatah saat mulai
                times = self.session_times(s)
                p = sp.get(s["id"])
                if not p or p.get("date") != today:
                    p = sp[s["id"]] = {"date": today, "slots": {}}
                    changed = True
                slots = p["slots"]
                for t in [t for t in slots if t not in times]:
                    del slots[t]
                    changed = True
                keys = parse_keys(get_chan(s["api"])["keys"])
                hhmm = now.strftime("%H:%M")
                for t in times:
                    if t < hhmm and t not in slots:
                        continue      # jam sudah lewat: jangan habiskan jatah acak
                    if self.round_skipped(s, t):
                        slots.pop(t, None)
                        continue
                    e = slots.setdefault(t, {})
                    fired = f"{today} {t}" in s.get("fired", [])
                    if fired:
                        continue
                    if keys and not e.get("key"):
                        e["key"] = bag_pick("K|" + s["api"], keys)
                        changed = True
                    for kind, exts in (("video", VIDEO_EXT), ("thumb", IMG_EXT)):
                        source = f"{s[kind + '_mode']}|{s[kind + '_src']}"
                        if e.get(kind + "_from") != source:      # sumber media diganti -> acak ulang
                            for x in (kind, kind + "_name", "_logged"):
                                e.pop(x, None)
                            e[kind + "_from"] = source
                            changed = True
                        if e.get(kind):
                            continue
                        used = {x.get(kind) for p2 in sp.values() if p2.get("date") == today
                                for x in p2.get("slots", {}).values()}
                        r = self._plan_media(s[kind + "_mode"], s[kind + "_src"], exts, kind, used)
                        if r:
                            e[kind], e[kind + "_name"] = r
                            changed = True
                    if e and not e.get("_logged") and (e.get("key") or e.get("video")):
                        e["_logged"] = 1
                        log(f"Rencana acak {t}: key ...{(e.get('key') or '----')[-4:]} | video {e.get('video_name', '-')}"
                            f" | thumbnail {e.get('thumb_name', '-')}", s["id"])
                        changed = True
            if changed:
                self.save_conf()

    def planned_key(self, s):
        c = get_chan(s["api"])
        keys = parse_keys(c["keys"])
        copies = max(1, to_int(s.get("copies"), 1))
        if len(keys) > 1:
            return f"\U0001f500 acak dari {len(keys)} key" + (f" (x{copies})" if copies > 1 else "")
        if keys:
            return keys[0] + (f" +{copies - 1}" if copies > 1 else "")
        return "(dibuat otomatis)" if c.get("keys_auto") else "(stream baru)"

    def slot_title(self, s, t, today):
        k = (s["id"], today, t)
        if k not in self.plan_cache:
            self.plan_cache[k] = pick_title(s)
        return self.plan_cache[k]

    def eternal_gate(self, ee):
        """Live abadi boleh mulai nyala sekarang? (Jam mulai & Hari; kosong = selalu)."""
        st = ee.get("start") or ""
        if not st:
            return True
        now = dt.datetime.now()
        return DAYS[now.weekday()] in ee.get("days", DAYS) and now.strftime("%H:%M") >= st

    def eternal_status(self, api, rid):
        if rid in self.rstat:
            return self.rstat[rid]
        if not self.auto_on(api):
            return "Auto OFF"
        if rid in PAUSED:
            return "Dihentikan (Stop manual)"
        if not self.eternal_gate(get_chan(api)["eternal"]):
            return "Menunggu jam mulai"
        if rid in ETERNAL_NEXT and time.time() < ETERNAL_NEXT[rid]:
            return "Error - ulang otomatis" if self.status.get(rid) == "Error" else "Menyalakan ulang..."
        return self.status.get(rid, "Menunggu")

    def put_row(self, iid, values):
        """Tambah 1 baris tabel: status diberi ikon + warna, latar selang-seling."""
        st = values[-1]
        kind = status_kind(st)
        values = list(values)
        values[0] = fmt_no(values[0])
        values[4] = fmt_days(values[4])
        values[7] = mask_key(values[7])
        values[3] = fmt_video(values[3])
        vals = list(values[:-1]) + [f"{STATUS_STYLE[kind][2]}  {st}", "\u22ef"]
        self._seen.add(str(values[1]))
        flt = self.chan_filter.get()
        if flt != ALL_CH and str(values[1]) != flt:
            return   # disaring: bukan channel yang dipilih di dropdown
        grp = "grp:" + str(values[1])
        if not self.tree.exists(grp):
            self.tree.insert("", "end", iid=grp, values=[""] * len(self.COLS), tags=("grp",),
                             open=grp not in self.collapsed)
        self.tree.insert(grp, "end", iid=iid, values=vals, tags=(f"{kind}{self._ri % 2}",))
        self._kc[kind] = self._kc.get(kind, 0) + 1
        self._ri += 1

    def daily_base(self, acc):
        """Sesi dasar untuk Mode Acak Harian yang jalan sendiri (tanpa sesi yang dicentang)."""
        b = new_session()
        b.update(id="DL-" + chan_aid(acc), api=acc, channel=chan_name(acc), daily=True)
        return b

    def daily_session(self, acc, base):
        """Gabungkan isi tab 'Konten Live' Mode Acak Harian ke sesi dasar; kolom kosong = ikut sesi."""
        d = get_chan(acc)["daily"]
        c = dict(base)
        if d["c_title"].strip():
            c["title_src"], c["title_mode"] = d["c_title"].strip(), "Manual"
        if d["c_desc"].strip():
            c["desc"] = d["c_desc"].strip()
        for kind in ("video", "thumb"):
            if d[f"c_{kind}_src"].strip():
                c[f"{kind}_mode"], c[f"{kind}_src"] = d[f"c_{kind}_mode"], d[f"c_{kind}_src"].strip()
        if d["c_category"] in CATEGORIES:
            c["category"] = d["c_category"]
        if d["c_tags"].strip():
            c["tags"] = d["c_tags"].strip()
        if d["c_privacy"] in ("public", "unlisted", "private"):
            c["privacy"] = d["c_privacy"]
        if d["c_dur_on"]:
            c["hours"], c["minutes"] = max(0, to_int(d["c_hours"], 0)), max(0, to_int(d["c_minutes"], 0))
            c["nonstop"] = bool(d["c_nonstop"])
            c["hours_max"], c["minutes_max"] = max(0, to_int(d.get("c_hours_max"), 0)), max(0, to_int(d.get("c_minutes_max"), 0))
            c["end_early"], c["end_early_min"] = max(0, to_int(d.get("c_end_early"), 0)), max(0, to_int(d.get("c_end_early_min"), 0))
        if d.get("c_trim_on"):
            for k in ("trim_on", "trim_min", "trim_max", "trim_stop", "trim_exact", "trim_full"):
                c[k] = d.get("c_" + k, c.get(k))
        if to_int(d["c_copies"], 0) >= 1:
            c["copies"] = min(50, to_int(d["c_copies"], 1))
        if tr_active(d):
            c.update(tr_on=bool(d.get("tr_on")), tr_src=d.get("tr_src") or "id", tr_langs=list(d.get("tr_langs") or []),
                     tr_title=d.get("tr_title", ""), tr_desc=d.get("tr_desc", ""))
        return c

    def standalone_daily(self, acc):
        """Mode Acak Harian aktif + Video diisi di tab Konten Live + tidak ada sesi yang dicentang."""
        d = get_chan(acc)["daily"]
        return bool(d["on"] and d["c_video_src"].strip()
                    and not any(x["api"] == acc and x.get("daily") for x in self.sessions))

    def refresh(self):
        sel = self.tree.selection()
        self.tree.delete(*self.tree.get_children())
        self._ri = 0
        self._kc = {}
        self._seen = set()
        self.daily_map = {}
        for g in self.tree.get_children():
            if g.startswith("grp:") and not self.tree.item(g, "open"):
                self.collapsed.add(g)
        today = dt.datetime.now().strftime("%Y-%m-%d")
        try:
            self.build_slot_plan()
        except Exception as ex:
            log(f"Rencana acak gagal: {ex}")
        for i, s in enumerate(self.sessions, 1):
            v = self.daily_session(s["api"], s) if s.get("daily") else s   # tampilkan isi yang benar-benar dipakai
            dur = dur_label(v)
            vid = ("GDrive acak" if v["video_mode"] == "GDriveFolder" else "GDrive") if v["video_mode"].startswith("GDrive") else (os.path.basename(v["video_src"]) or "-")
            copies = max(1, to_int(v.get("copies"), 1))
            times = [] if s.get("daily") else self.session_times(s)
            if not times:
                days, tm = ("Acak harian", "acak") if s.get("daily") else ("-", s["start"])
                title = (v["title_src"].splitlines() or [""])[0] if v["title_mode"] == "Manual" else "(file) " + os.path.basename(v["title_src"])
                self.put_row(s["id"], (
                    i, s["channel"], title, vid, days, tm, dur,
                    self.keys.get(s["id"], "") or self.planned_key(s), self.session_status(s)))
                continue
            days = "Setiap hari" if len(s["days"]) == 7 else ",".join(d[:3] for d in s["days"])
            for n, t in enumerate(times, 1):
                tag = slot_tag(t)
                active = [r for r in children(s["id"]) if r in self.rstat and r.partition(":")[2].startswith(tag)]
                if active:
                    live = [r for r in active if self.rstat[r] == "LIVE"]
                    st = (("LIVE" if len(live) == 1 else f"LIVE x{len(live)}") if live else self.rstat[active[0]])
                    ks = [self.keys.get(r, "") for r in active if self.keys.get(r)]
                    key = (ks[0] + (f" +{len(ks) - 1}" if len(ks) > 1 else "")) if ks else self.planned_key(s)
                elif f"{today} {t}" in s.get("fired", []):
                    st, key = "Sudah jalan hari ini", self.planned_key(s)
                elif DAYS[dt.datetime.now().weekday()] in s["days"] and self.round_skipped(s, t):
                    st, key = "Dilewati (putaran)", self.planned_key(s)
                elif not self.sched_on(s.get("api")):
                    st, key = "Jadwal OFF", self.planned_key(s)    # belum ditekan Aktifkan Jadwal -> tidak jalan
                elif DAYS[dt.datetime.now().weekday()] in s["days"] and t < dt.datetime.now().strftime("%H:%M"):
                    st, key = f"Terlewat {t}", self.planned_key(s)
                else:
                    st, key = f"Menunggu {t}", self.planned_key(s)
                title = self.slot_title(s, t, today)
                if copies > 1:
                    title = f"[x{copies}] " + title
                pe = self.slot_entry(s, t) or {}
                if pe.get("key") and not active:
                    key = pe["key"]
                svid = pe.get("video_name") or vid
                self.put_row(f"{s['id']}@{t}", (
                    f"{i}.{n}", s["channel"], title, svid, days, t + (f" x{copies}" if copies > 1 else ""),
                    dur, key, st))
        # Mode Acak Harian yang jalan sendiri dari tab 'Konten Live' (tidak ada sesi yang dicentang)
        for acc in self.conf["accounts"]:
            if not self.standalone_daily(acc):
                continue
            v = self.daily_session(acc, self.daily_base(acc))
            sid = v["id"]
            dur = dur_label(v)
            vid = ("GDrive acak" if v["video_mode"] == "GDriveFolder" else "GDrive") if v["video_mode"].startswith("GDrive") else (os.path.basename(v["video_src"]) or "-")
            title = (v["title_src"].splitlines() or ["Live Stream"])[0] or "Live Stream"
            copies = max(1, to_int(v.get("copies"), 1))
            plan = (self.conf.get("plans") or {}).get(acc) or {}
            times = plan.get("times", []) if plan.get("date") == today else []
            key0 = self.planned_key({"api": acc, "copies": copies})
            if not times:
                iid = f"{sid}@"
                self.daily_map[iid] = (acc, None)
                self.put_row(iid, ("~", chan_name(acc)[:16], title, vid, "Acak harian", "acak", dur, key0,
                                   "Menunggu jadwal acak" if self.sched_on(acc) else "Jadwal OFF"))
                continue
            for n, t in enumerate(times, 1):
                tag = slot_tag(t)
                active = [r for r in children(sid) if r in self.rstat and r.partition(":")[2].startswith(tag)]
                if active:
                    live = [r for r in active if self.rstat[r] == "LIVE"]
                    st = (("LIVE" if len(live) == 1 else f"LIVE x{len(live)}") if live else self.rstat[active[0]])
                    ks = [self.keys.get(r, "") for r in active if self.keys.get(r)]
                    key = (ks[0] + (f" +{len(ks) - 1}" if len(ks) > 1 else "")) if ks else key0
                elif t in plan.get("done", []):
                    st, key = "Sudah jalan hari ini", key0
                else:
                    st, key = (f"Menunggu {t}" if self.sched_on(acc) else "Jadwal OFF"), key0
                iid = f"{sid}@{t}"
                self.daily_map[iid] = (acc, t)
                self.put_row(iid, (f"~{n}", chan_name(acc)[:16], (f"[x{copies}] " if copies > 1 else "") + title, vid,
                                   "Acak harian", t + (f" x{copies}" if copies > 1 else ""), dur, key, st))
        self.aid_map = {}
        n_et = 0
        for acc in self.conf["accounts"]:
            ee = get_chan(acc)["eternal"]
            rid = "ET-" + chan_aid(acc)
            self.aid_map[rid] = acc
            if not ee["on"]:
                continue
            n_et += 1
            title = (ee["title"].splitlines() or ["(ikut sesi pertama channel)"])[0]
            vid = "GDrive" if ee["video_mode"].startswith("GDrive") else (os.path.basename(ee["video_src"]) or "(ikut sesi)")
            self.put_row(rid, (
                "\u221e", chan_name(acc)[:16], title, vid, "Live Abadi", ee.get("start") or "24 jam", "nonstop",
                self.keys.get(rid, "") or self.planned_key({"api": acc, "copies": 1}), self.eternal_status(acc, rid)))
        flt = self.chan_filter.get()
        if flt != ALL_CH and flt not in self._seen:   # channel yang difilter sudah tidak punya baris -> tampilkan semua
            self.chan_filter.set(ALL_CH)
            return self.refresh()
        self.filter_cb.config(values=[ALL_CH] + sorted(self._seen, key=str.lower))
        self.finish_groups()
        self.update_auto_btn()
        keep = [i for i in sel if self.tree.exists(i) and not i.startswith("grp:")]
        if keep:
            self.tree.selection_set(keep)
        live = sum(1 for v in self.rstat.values() if v == "LIVE")
        n_daily = sum(1 for a in self.conf["accounts"] if get_chan(a)["daily"]["on"])
        kc = self._kc
        total = self._ri
        self.stat_live.set(live, "sedang tayang" if live else "tidak ada yang tayang")
        self.stat_wait.set(kc.get("wait", 0) + kc.get("prep", 0),
                           (f"{kc.get('prep', 0)} sedang disiapkan" if kc.get("prep") else "menunggu jam mulai"))
        self.stat_done.set(kc.get("done", 0), "sudah jalan hari ini")
        self.stat_err.set(kc.get("err", 0), "perlu dicek di log" if kc.get("err") else "semua aman")
        self.foot.config(text=f"{total} baris   \u00b7   {len(self.sessions)} jadwal   \u00b7   "
                              f"{n_daily} channel acak harian   \u00b7   {n_et} live abadi   \u00b7   "
                              "dobel klik = edit   \u00b7   klik kanan = menu")
        if total:
            self.empty_lbl.place_forget()
        else:
            self.empty_lbl.place(relx=0.5, rely=0.5, anchor="center")

    @staticmethod
    def _time_key(v):
        m = re.match(r"\s*(\d{1,2}):(\d{2})", str(v))
        return (0, int(m.group(1)) * 60 + int(m.group(2))) if m else (1, 0)

    def finish_groups(self):
        """Urutkan baris tiap channel menurut jam, lalu isi ringkasan di baris judul grup."""
        ti = [c[0] for c in self.COLS].index("time")
        si = [c[0] for c in self.COLS].index("status")
        for g in self.tree.get_children():
            kids = list(self.tree.get_children(g))
            kids.sort(key=lambda k: self._time_key(self.tree.set(k, "time")))
            for n, k in enumerate(kids):
                self.tree.move(k, g, n)
            live = sum(1 for k in kids if self.tree.set(k, "status").lstrip("\u25cf ").startswith("LIVE"))
            err = sum(1 for k in kids if "\u2716" in self.tree.set(k, "status"))
            opened = self.tree.item(g, "open")
            name = g[4:]
            parts = [f"{len(kids)} jadwal"]
            accs = self.group_accounts(g)
            if accs:
                n_on = sum(1 for a in accs if self.sched_on(a))
                parts.append("\u25cf ON" if n_on == len(accs) else "\u25cb OFF" if not n_on else "sebagian")
            if live:
                parts.append(f"{live} live")
            if err:
                parts.append(f"{err} error")
            vals = [""] * len(self.COLS)
            vals[2] = ("\u25be  " if opened else "\u25b8  ") + name.upper()
            for j, p_ in enumerate(parts):
                vals[3 + j] = p_
            self.tree.item(g, values=vals)

    def current(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Info", "Pilih satu baris dulu")
            return None
        return next((s for s in self.sessions if s["id"] == sel[0].split("@")[0]), None)

    def sel_slot(self):
        """Jam (HH:MM) kalau baris terpilih adalah baris slot jadwal, selain itu None."""
        sel = self.tree.selection()
        return sel[0].split("@")[1] if sel and "@" in sel[0] else None

    def sel_daily(self):
        """(akun, jam atau None) bila baris terpilih adalah baris Mode Acak Harian tanpa sesi."""
        sel = self.tree.selection()
        return self.daily_map.get(sel[0]) if sel else None

    def sel_eternal(self):
        """(rid, akun) bila baris terpilih adalah baris Live Abadi, selain itu None."""
        sel = self.tree.selection()
        if sel and sel[0] in self.aid_map:
            return sel[0], self.aid_map[sel[0]]
        return None

    # ---- actions
    def session_from_tpl(self, api):
        """Sesi baru berisi pengaturan tersimpan MILIK channel `api` saja (channel A tidak bercampur dengan B).
        Channel yang belum pernah disetting dapat form kosong."""
        s = new_session()
        s["api"] = api
        s["channel"] = (self.conf.get("names") or {}).get(api, "")
        tpl = (self.conf.get("session_tpl") or {}).get(api)
        if tpl:   # pengaturan terakhir channel ini (tetap ada walau semua jadwal sudah dihapus)
            keep = {k: v for k, v in tpl.items() if k not in ("id", "last_run", "fired", "api", "channel")}
            s.update(json.loads(json.dumps(keep)))
        s["daily"] = False
        return s

    def add(self):
        api = self.acc_var.get()
        while True:
            dlg = SessionDialog(self, self.conf["accounts"], self.session_from_tpl(api), is_new=True)
            if dlg.switch_api is None:
                break
            api = dlg.switch_api      # ganti channel di dalam dialog -> muat ulang pengaturan channel itu
        if dlg.result:
            self.remember_tpl(dlg.result)
            self.sessions.append(dlg.result)
            self.save_data()
            self.refresh()

    def remember_tpl(self, sess):
        """Simpan isi sesi sebagai 'pengaturan terakhir' per channel di config (tidak ikut terhapus bersama jadwal)."""
        try:
            t = {k: v for k, v in sess.items() if k not in ("id", "last_run", "fired")}
            t = json.loads(json.dumps(t))
            tpls = self.conf.setdefault("session_tpl", {})
            tpls[sess.get("api", "")] = t
            self.save_conf()
        except Exception as ex:
            log(f"Gagal simpan pengaturan terakhir: {ex}")

    def edit(self):
        dm = self.sel_daily()
        if dm:
            return self.channel_settings(dm[0], tab=1)
        et = self.sel_eternal()
        if et:
            return self.channel_settings(et[1], tab=2)
        s = self.current()
        if not s:
            return
        t = self.sel_slot()
        if t and len(parse_times(s["start"])[0]) > 1:
            return self.edit_slot(s, t)
        self.edit_session(s)

    def edit_all(self):
        """Edit seluruh sesi (semua jam sekaligus)."""
        if self.sel_daily() or self.sel_eternal():
            return self.edit()
        s = self.current()
        if s:
            self.edit_session(s)

    def edit_session(self, s):
        dlg = SessionDialog(self, self.conf["accounts"], s)
        if dlg.result:
            self.plan_cache.clear()
            (self.conf.get("slot_plan") or {}).pop(s["id"], None)
            s.update(dlg.result)
            self.remember_tpl(s)
            self.save_data()
            self.refresh()

    def edit_slot(self, s, t):
        """Edit 1 jam saja. Bila ada yang diubah, jam itu dipisah jadi sesi sendiri; jam lain tidak berubah."""
        today = dt.datetime.now().strftime("%Y-%m-%d")
        src = ((self.conf.get("sess_plan") or {}).get(s["id"]) or {}).get("base") or {}
        base = base_of_slot(s, t, src)
        if not base:
            return self.edit_session(s)
        waiting = lambda r: r in RUNNING and RUNNING[r].s.get("_slot") and not RUNNING[r].bid
        if any(r.partition(":")[2].startswith(slot_tag(t)) and not waiting(r) for r in children(s["id"])):
            return messagebox.showinfo("Info", f"Jam {t} sedang disiapkan / live. Stop dulu atau tunggu selesai, "
                                               "baru diedit.", parent=self)
        one = json.loads(json.dumps(s))
        one.update(id=uuid.uuid4().hex, start=base, fired=[], last_run="")
        note = f"\u2139  Anda mengedit jam {base} saja. Jam lain di sesi ini tidak berubah."
        if sess_randomized(s):
            note += f" Baris {t} adalah hasil acak dari jam dasar {base}."
        dlg = SessionDialog(self, self.conf["accounts"], one, slot_note=note)
        new = dlg.result
        if not new or session_fields(new) == session_fields(one):
            return
        if s not in self.sessions or base not in parse_times(s["start"])[0]:
            return
        with self.plan_lock:
            old_times = self.session_times(s)
            sp = self.conf.setdefault("sess_plan", {})
            src = (sp.get(s["id"]) or {}).get("base") or {}
            gone = [x for x in old_times if base_of_slot(s, x, src) == base]
            fired = set(s.get("fired", []))
            for r in children(s["id"]):      # belum jadi event: jangan dihitung sudah tayang
                if waiting(r):
                    fired.discard(f"{RUNNING[r].s['_slot'][2]} {RUNNING[r].s['_slot'][3]}")
            rest = [b for b in parse_times(s["start"])[0] if b != base]
            if not rest:
                return
            same_time = parse_times(new["start"])[0] == [base]
            new.update(daily=False, fired=[f"{today} {x}" for x in gone if same_time and f"{today} {x}" in fired])
            s["start"] = "\n".join(rest)
            # jam acak hari ini dipertahankan, baik untuk sesi lama maupun sesi hasil pisahan
            if sess_randomized(s):
                keep = [x for x in old_times if x not in gone]
                sp[s["id"]] = {"date": today, "sig": sess_sig(s), "times": keep,
                               "base": {x: src[x] for x in keep if x in src}}
            same_rule = sess_sig(new)[1:] == sess_sig(s)[1:]
            if same_time and same_rule and sess_randomized(new):
                sp[new["id"]] = {"date": today, "sig": sess_sig(new), "times": gone,
                                 "base": {x: base for x in gone}}
            slots = self.conf.setdefault("slot_plan", {})
            old_plan = (slots.get(s["id"]) or {}).get("slots") or {}
            moved = {x: old_plan.pop(x) for x in gone if x in old_plan}
            media = ("api", "video_mode", "video_src", "thumb_mode", "thumb_src")
            if same_time and moved and all(new.get(k) == s.get(k) for k in media):
                slots[new["id"]] = {"date": today, "slots": moved}
            rp = (self.conf.get("round_plan") or {}).get(s.get("api"))
            if rp:
                rp["skip"] = [k.replace(s["id"] + "@", new["id"] + "@") if k.split("@")[1] in gone else k
                              for k in rp.get("skip", [])]
            self.sessions.insert(self.sessions.index(s) + 1, new)
        self.plan_cache.clear()
        self.remember_tpl(dict(new, start="\n".join(parse_times(s["start"] + "\n" + new["start"])[0])))
        self.save_data()
        self.save_conf()
        self.refresh()
        log(f"Jam {base} dipisah dan disimpan sendiri; {len(rest)} jam lain tidak berubah", new["id"])

    def sel_session_ids(self):
        """ID sesi unik dari semua baris terpilih (baris Live Abadi dilewati)."""
        ids = []
        for iid in self.tree.selection():
            if iid in self.aid_map:
                continue
            sid = iid.split("@")[0]
            if sid not in ids:
                ids.append(sid)
        return ids

    def select_all(self, e=None):
        self.tree.selection_set([k for g in self.tree.get_children() for k in self.tree.get_children(g)])
        return "break"

    def no_group_select(self, e=None):
        sel = self.tree.selection()
        if any(i.startswith("grp:") for i in sel):
            self.tree.selection_set([i for i in sel if not i.startswith("grp:")])

    def toggle_group(self, g):
        opened = not self.tree.item(g, "open")
        self.tree.item(g, open=opened)
        (self.collapsed.discard if opened else self.collapsed.add)(g)
        self.finish_groups()

    def sys_tick(self):
        try:
            cpu, ram = sys_usage()
            for name, val in (("cpu", cpu), ("ram", ram)):
                getattr(self, name + "_lbl").config(text=f"{val:.0f}%")
                bar = getattr(self, name + "_bar")
                bar["value"] = val
                bar.config(style=("MeterHot" if val >= 90 else "MeterWarn" if val >= 75 else "Meter")
                           + ".Horizontal.TProgressbar")
        except Exception:
            pass
        try:
            self.update_live_panel()
        except Exception:
            pass
        now = dt.datetime.now()
        self.clock_lbl.config(text=now.strftime("%H:%M:%S"))
        off = int(now.astimezone().utcoffset().total_seconds() // 60)
        self.date_lbl.config(text=f"{date_id(now)}  \u00b7  jam PC UTC{'-' if off < 0 else '+'}"
                                  f"{abs(off) // 60:02d}:{abs(off) % 60:02d}")
        if self.plan_dirty:
            self.plan_dirty = False
            try:
                self.refresh()
            except Exception:
                pass
        self.after(1000, self.sys_tick)

    def aksi_click(self, e):
        """Klik tombol ▸ di kolom Aksi -> menu aksi untuk baris itu."""
        if self.tree.identify_region(e.x, e.y) != "cell":
            return
        g = self.tree.identify_row(e.y)
        if g and g.startswith("grp:"):
            self.toggle_group(g)
            return "break"
        if self.tree.identify_column(e.x) != f"#{len(self.tree['displaycolumns'])}":
            return
        iid = self.tree.identify_row(e.y)
        if not iid:
            return
        self.tree.selection_set(iid)
        self.tree.focus(iid)
        bx = self.tree.bbox(iid, f"#{len(self.tree['displaycolumns'])}")
        if bx:
            e.x_root, e.y_root = self.tree.winfo_rootx() + bx[0], self.tree.winfo_rooty() + bx[1] + bx[3]
        self.tree_menu(e)
        return "break"

    def tree_menu(self, e):
        iid = self.tree.identify_row(e.y)
        if iid.startswith("grp:"):
            return self.channel_menu(e, iid)
        if iid and iid not in self.tree.selection():
            self.tree.selection_set(iid)
        self.tree.focus_set()
        n = len(self.tree.selection())
        st = "normal" if n else "disabled"
        m = tk.Menu(self, tearoff=0)
        m.add_command(label="Edit", state=st, command=self.edit)
        m.add_command(label="Edit Semua Jam (satu sesi)", state=st, command=self.edit_all)
        m.add_command(label="Duplikasi" + (f" ({n} baris)" if n > 1 else ""), state=st, command=self.dup)
        m.add_command(label="Hapus" + (f" ({n} baris)" if n > 1 else ""), state=st, command=self.delete)
        m.add_separator()
        m.add_command(label="Aktifkan Jadwal (live sesuai jam)", state=st, command=self.start_now)
        m.add_command(label="Nonaktifkan Jadwal", state=st, command=self.off_sched)
        m.add_command(label="Live Sekarang (langsung tayang)...", state=st, command=self.live_now)
        m.add_command(label="Stop Live", state=st, command=self.stop)
        m.add_separator()
        m.add_command(label="Pilih Semua (Ctrl+A)", command=self.select_all)
        try:
            m.tk_popup(e.x_root, e.y_root)
        finally:
            m.grab_release()

    def channel_menu(self, e, g):
        """Klik kanan judul channel -> aksi untuk channel itu saja."""
        accs = self.group_accounts(g)
        if not accs:
            return
        nm = ", ".join(chan_name(a) for a in accs)
        m = tk.Menu(self, tearoff=0)
        for text, cmd in [("Aktifkan Jadwal", self.start_now), ("Stop Jadwal", self.off_sched),
                          ("Stop Live", self.stop_channels), ("Stop All", self.stop_everything)]:
            m.add_command(label=f"{text} [{nm}]", command=lambda cmd=cmd: cmd(accs))
        try:
            m.tk_popup(e.x_root, e.y_root)
        finally:
            m.grab_release()

    def dup(self):
        if not self.tree.selection():
            return messagebox.showinfo("Info", "Pilih satu baris dulu")
        ids = self.sel_session_ids()
        if not ids:
            return messagebox.showinfo("Info", "Live Abadi diatur lewat Pengaturan Channel")
        for s in [x for x in self.sessions if x["id"] in ids]:
            c = json.loads(json.dumps(s))
            c["id"] = uuid.uuid4().hex
            c["last_run"] = ""
            c["fired"] = []
            self.sessions.append(c)
        self.save_data()
        self.refresh()

    def delete(self):
        if not self.tree.selection():
            return
        et_rows = [i for i in self.tree.selection() if i in self.aid_map]
        ids = self.sel_session_ids()
        targets = [x for x in self.sessions if x["id"] in ids]
        if not targets and not et_rows:
            if self.sel_daily():
                messagebox.showinfo("Info", "Baris Mode Acak Harian dimatikan lewat Pengaturan Channel > "
                                            "Mode Acak Harian (hapus centang 'Aktifkan').")
            return
        parts = []
        if targets:
            parts.append(f"Hapus {len(targets)} sesi terpilih?" if len(targets) > 1 else "Hapus sesi ini?")
        if et_rows:
            parts.append(f"Matikan Live Abadi untuk {len(et_rows)} channel? (pengaturannya tetap tersimpan)")
        if not messagebox.askyesno("Hapus", "\n\n".join(parts)):
            return
        if targets:
            self.snapshot("sebelum-hapus")
            for x in targets:
                for rid in children(x["id"]):
                    r = RUNNING.get(rid)
                    if r:
                        r.stop()
                self.sessions.remove(x)
            self.save_data()
            log(f"{len(targets)} sesi dihapus (cadangan ada di folder 'backup')")
        for rid in et_rows:
            acc = self.aid_map[rid]
            c = get_chan(acc)
            c["eternal"]["on"] = False
            self.conf.setdefault("chan", {})[acc] = c
            if rid in RUNNING:
                RUNNING[rid].stop()
            log(f"Live Abadi {chan_name(acc)} dimatikan")
        if et_rows:
            self.save_conf()
        self.refresh()

    def future_slot_extra(self, t):
        """Slot jam t (HH:MM) belum tiba -> tanya: tunggu jadwal ({'_sched_at'}), mulai sekarang ({}), batal (None)."""
        try:
            at = dt.datetime.now().replace(hour=int(t[:2]), minute=int(t[3:5]), second=0, microsecond=0)
        except Exception:
            return {}
        if at <= dt.datetime.now() + dt.timedelta(seconds=30):
            return {}
        ans = messagebox.askyesnocancel(
            "Belum waktunya live",
            f"Jadwal slot ini baru tiba pukul {t}.\n\n"
            f"Ya   = siapkan sekarang, event YouTube baru dibuat pukul {t}\n"
            "Tidak = mulai live SEKARANG (event dibuat sekarang)\n"
            "Batal = jangan lakukan apa-apa")
        if ans is None:
            return None
        return {"_sched_at": at.timestamp()} if ans else {}

    def row_account(self, iid):
        """Akun (channel) milik baris tabel `iid`, atau None."""
        if iid in self.daily_map:
            return self.daily_map[iid][0]
        if iid in self.aid_map:
            return self.aid_map[iid]
        s = next((x for x in self.sessions if x["id"] == iid.split("@")[0]), None)
        return s.get("api") if s else None

    def group_accounts(self, g):
        """Channel milik baris-baris di bawah judul grup `g`."""
        accs = []
        for iid in self.tree.get_children(g):
            a = self.row_account(iid)
            if a and a not in accs:
                accs.append(a)
        return accs

    def context_accounts(self):
        """Channel yang dicentang otomatis di dialog: dari baris terpilih, kalau tak ada dari filter
        Channel. 'Semua channel' tanpa baris terpilih -> tidak ada (harus dipilih sendiri)."""
        accs = []
        for iid in self.tree.selection():
            a = self.row_account(iid)
            if a and a not in accs:
                accs.append(a)
        if accs or self.chan_filter.get() == ALL_CH:
            return accs
        for g in self.tree.get_children():
            accs += [a for a in self.group_accounts(g) if a not in accs]
        return accs

    def channel_live_count(self, acc):
        return sum(1 for r in list(RUNNING.values()) if r.s.get("api") == acc and not self.is_waiting(r))

    def pick_channels(self, title, ok_text, info):
        """Dialog centang channel. Return list channel yang dipilih, atau None bila batal."""
        accs = list(self.conf["accounts"])
        if not accs:
            messagebox.showinfo("Info", "Belum ada channel", parent=self)
            return None
        preset = self.context_accounts()
        win = tk.Toplevel(self)
        win.title(title)
        win.transient(self)
        win.resizable(False, False)
        box = ttk.Frame(win, padding=16)
        box.pack(fill="both", expand=True)
        ttk.Label(box, text=info, wraplength=360, justify="left").pack(anchor="w", pady=(0, 10))
        picks, result = {}, {"v": None}
        for a in accs:
            picks[a] = tk.BooleanVar(win, value=a in preset)
            ttk.Checkbutton(box, variable=picks[a],
                            text=f"{chan_name(a)}   (jadwal {'ON' if self.sched_on(a) else 'OFF'}, "
                                 f"{self.channel_live_count(a)} live)").pack(anchor="w", pady=2)

        def mark(v):
            for var in picks.values():
                var.set(v)

        def done():
            chosen = [a for a in accs if picks[a].get()]
            if not chosen:
                return messagebox.showinfo("Info", "Centang minimal 1 channel", parent=win)
            result["v"] = chosen
            win.destroy()

        top = ttk.Frame(box)
        top.pack(fill="x", pady=(10, 0))
        ttk.Button(top, text="Pilih semua", command=lambda: mark(True)).pack(side="left")
        ttk.Button(top, text="Kosongkan", command=lambda: mark(False)).pack(side="left", padx=6)
        bot = ttk.Frame(box)
        bot.pack(fill="x", pady=(12, 0))
        ttk.Button(bot, text=ok_text, style="Accent.TButton", command=done).pack(side="right")
        ttk.Button(bot, text="Batal", command=win.destroy).pack(side="right", padx=6)
        win.bind("<Escape>", lambda e: win.destroy())
        center_window(win)
        win.grab_set()
        self.wait_window(win)
        return result["v"]

    @staticmethod
    def is_waiting(r):
        """True bila live masih menunggu jamnya (event YouTube belum dibuat)."""
        return not r.bid and r.s.get("_sched_at", 0) - EVENT_LEAD > time.time()

    def stop_channels(self, accs, everything=False):
        """Hentikan live milik channel `accs` saja.
        everything=False (Stop Live): hanya yang sedang tayang / disiapkan, antrean jadwal tetap.
        everything=True  (Stop All) : jadwal & Live Abadi channel itu juga dimatikan."""
        for acc in accs:
            if everything:
                if self.sched_on(acc):
                    self.set_sched(acc, False)
                if self.auto_on(acc):
                    self.set_auto(acc, False)
            elif self.auto_on(acc) and get_chan(acc)["eternal"]["on"]:
                PAUSED.add("ET-" + chan_aid(acc))      # supaya tidak langsung menyala lagi
            n = 0
            for r in list(RUNNING.values()):
                if r.s.get("api") != acc:
                    continue
                # antrean jadwal yang belum jadi event dibatalkan oleh scheduler (cancel_stale),
                # sehingga bisa jalan lagi kalau jadwal diaktifkan kembali sebelum jamnya
                if self.is_waiting(r) and (not everything or r.s.get("_slot")):
                    continue
                r.stop()
                n += 1
            log(f"{'Stop All' if everything else 'Stop Live'} [{chan_name(acc)}]: {n} live dihentikan")
        self.refresh()

    def stop_everything(self, accs=None):
        if accs is None:
            accs = self.pick_channels("Stop All", "Stop All",
                                      "Untuk channel yang dicentang: semua live dihentikan, jadwal dan "
                                      "Live Abadi dimatikan. Channel lain tidak terpengaruh.")
        if accs:
            self.stop_channels(accs, everything=True)

    def upcoming_times(self, acc, limit=8):
        """Jam live otomatis berikutnya untuk channel `acc` (jadwal mingguan + rencana acak harian hari ini)."""
        now = dt.datetime.now()
        out = set()
        for s in self.sessions:
            if s.get("api") != acc or s.get("daily"):
                continue
            times = parse_times(s["start"])[0]
            rnd = sess_randomized(s)
            if rnd:
                times = self.session_times(s)      # hari ini saja; hari lain belum diacak
            for d in range(0, 8):
                if rnd and d > 0:
                    break
                day = now + dt.timedelta(days=d)
                if DAYS[day.weekday()] not in s["days"]:
                    continue
                for tt in times:
                    if d == 0 and self.round_skipped(s, tt):
                        continue
                    at = day.replace(hour=int(tt[:2]), minute=int(tt[3:]), second=0, microsecond=0)
                    if at > now:
                        out.add(at)
        plan = (self.conf.get("plans") or {}).get(acc)
        if get_chan(acc)["daily"]["on"] and plan and plan.get("date") == now.strftime("%Y-%m-%d"):
            for tt in plan.get("times", []):
                if tt not in plan.get("done", []):
                    at = now.replace(hour=int(tt[:2]), minute=int(tt[3:]), second=0, microsecond=0)
                    if at > now:
                        out.add(at)
        return sorted(out)[:limit]

    def start_now(self, accs=None):
        """Tombol 'Aktifkan Jadwal': memastikan jadwal channel berjalan sesuai jam yang diatur.
        TIDAK memulai live sekarang - live baru mulai saat jam jadwalnya tiba."""
        if accs is None:
            accs = self.pick_channels("Aktifkan Jadwal", "Aktifkan",
                                      "Centang channel yang mau live sesuai jam. Yang tidak dicentang tidak diubah.")
        if not accs:
            return
        now = dt.datetime.now()
        report = []
        for acc in accs:
            nm = chan_name(acc)
            if not self.sched_on(acc):
                self.set_sched(acc, True)
            up = self.upcoming_times(acc)
            if up:
                lbl = ", ".join((a.strftime("%H:%M") if a.date() == now.date()
                                 else ("besok " if (a.date() - now.date()).days == 1 else a.strftime("%d/%m "))
                                 + a.strftime("%H:%M")) for a in up)
                report.append(f"[{nm}] AKTIF. Live otomatis berikutnya: {lbl}")
            else:
                report.append(f"[{nm}] AKTIF, tapi belum ada jam jadwal yang akan datang (cek Hari & Jam di jadwal)")
            if get_chan(acc)["eternal"]["on"]:
                report[-1] += "\n      (Live Abadi diatur terpisah lewat centang di sidebar: " + ("ON" if self.auto_on(acc) else "OFF") + ")"
            log(report[-1].replace("\n      ", " "))
        self.refresh()
        if report:
            messagebox.showinfo("Jadwal aktif", "\n\n".join(report) +
                                "\n\nTidak ada live yang dimulai sekarang. Live mulai otomatis di jam-jam di atas "
                                "selama aplikasi tetap terbuka.", parent=self)

    def use_running_slot(self, sid, t):
        """True bila jam t sudah punya live (jadi tidak boleh dibuat lagi). Yang masih menunggu jamnya
        bisa dipercepat."""
        rids = [r for r in children(sid) if r.partition(":")[2].startswith(slot_tag(t)) and r in RUNNING]
        if not rids:
            return False
        waiting = [RUNNING[r] for r in rids if RUNNING[r].s.get("_sched_at", 0) - EVENT_LEAD > time.time()
                   and not RUNNING[r].bid]
        if not waiting:
            messagebox.showinfo("Sudah jalan", f"Jam {t} sudah punya live. 1 jam = 1 live.", parent=self)
        elif messagebox.askyesno("Sudah disiapkan", f"Live jam {t} sudah disiapkan dan akan mulai pukul {t}.\n\n"
                                 "Mulai SEKARANG saja (tanpa membuat live kedua)?", parent=self):
            for r in waiting:
                r.s["_sched_at"] = 0
            log(f"Jam {t} dimulai sekarang (manual)", sid)
        return True

    def live_now_slot(self, s, t):
        if self.use_running_slot(s["id"], t):
            return
        ex = self.future_slot_extra(t)
        if ex is None:
            return
        now = dt.datetime.now()
        today = now.strftime("%Y-%m-%d")
        key = f"{today} {t}"
        if max(1, to_int(s.get("copies"), 1)) == 1:
            pe = self.slot_entry(s, t) or {}
            ex.update({"_title": self.slot_title(s, t, today), "_key": pe.get("key"),
                       "_video_pick": pe.get("video"), "_thumb_pick": pe.get("thumb")})
        if key not in s.get("fired", []):
            s["fired"] = [k for k in s.get("fired", []) if k[:10] >= today] + [key]   # jadwal tidak mengulang
            self.save_data()
        log(f"Live Sekarang (manual) untuk jam {t}", s["id"])
        return launch_many(s, tag=slot_tag(t), extra=ex)

    def live_now(self):
        """Live LANGSUNG sekarang untuk baris terpilih (bukan menunggu jadwal) - minta konfirmasi dulu."""
        if not self.tree.selection():
            return messagebox.showinfo("Info", "Pilih satu baris dulu")
        if not messagebox.askyesno("Live sekarang",
                                   "Ini akan LANGSUNG membuat live sekarang untuk baris terpilih, "
                                   "tidak menunggu jam jadwal.\n\nLanjut?", parent=self):
            return
        self._live_now_impl()

    def _live_now_impl(self):
        dm = self.sel_daily()
        if dm:
            s = self.daily_session(dm[0], self.daily_base(dm[0]))
            if not dm[1]:
                return launch_many(s, tag="nowm" + uuid.uuid4().hex[:2])
            if self.use_running_slot(s["id"], dm[1]):
                return
            ex = self.future_slot_extra(dm[1])
            if ex is None:
                return
            plan = (self.conf.get("plans") or {}).get(dm[0]) or {}
            if dm[1] in plan.get("times", []) and dm[1] not in plan.get("done", []):
                plan.setdefault("done", []).append(dm[1])     # jadwal tidak menyalakan jam ini lagi
                self.save_conf()
            log(f"Live Sekarang (manual) untuk jam {dm[1]}", s["id"])
            return launch_many(s, tag=slot_tag(dm[1]), extra=ex or None)
        et = self.sel_eternal()
        if et and not get_chan(et[1])["eternal"]["on"]:
            return messagebox.showinfo("Info", "Live Abadi belum diaktifkan. Klik Edit / klik 2x baris ini, lalu centang 'Live abadi'.")
        if et:
            PAUSED.discard(et[0])
            ETERNAL_NEXT.pop(et[0], None)
            if not self.auto_on(et[1]):
                # Live Abadi hanya berjalan saat Auto Live channel-nya aktif -> nyalakan otomatis
                log(f"Live Abadi: Auto Live [{chan_name(et[1])}] dinyalakan otomatis")
                self.toggle_auto(et[1])
            return log("Live abadi akan dinyalakan sebentar lagi")
        s = self.current()
        if s:
            t = self.sel_slot()
            if t:
                return self.live_now_slot(s, t)
            if children(s["id"]):
                return log("Sesi masih berjalan", s["id"])
            launch_many(s)

    def stop(self):
        """Tombol 'Stop Live': baris terpilih saja; kalau tak ada baris terpilih, pilih channel."""
        if not self.tree.selection():
            accs = self.pick_channels("Stop Live", "Stop Live",
                                      "Hentikan live yang sedang tayang di channel yang dicentang. "
                                      "Jadwalnya tetap aktif.")
            if accs:
                self.stop_channels(accs)
            return
        dm = self.sel_daily()
        if dm:
            sid = "DL-" + chan_aid(dm[0])
            rids = [r for r in children(sid) if not dm[1] or r.partition(":")[2].startswith(slot_tag(dm[1]))]
            for rid in rids:
                RUNNING[rid].stop()
            if rids:
                log(f"Stop diminta ({len(rids)} live)", sid)
            return
        et = self.sel_eternal()
        if et:
            PAUSED.add(et[0])
            if et[0] in RUNNING:
                RUNNING[et[0]].stop()
            log("Stop live abadi diminta", et[0])
            return self.refresh()
        s = self.current()
        if s:
            t = self.sel_slot()
            rids = [r for r in children(s["id"]) if not t or r.partition(":")[2].startswith(slot_tag(t))]
            for rid in rids:
                RUNNING[rid].stop()
            if rids:
                log(f"Stop diminta ({len(rids)} live)", s["id"])

    def export_backup_ui(self):
        p = filedialog.asksaveasfilename(
            title="Simpan backup lengkap", defaultextension=".json",
            initialfile="plive-backup-" + dt.datetime.now().strftime("%Y%m%d") + ".json",
            filetypes=[("JSON", "*.json")])
        if not p:
            return
        try:
            na, nt, missing = export_backup(self.conf, self.sessions, p)
        except Exception as e:
            return messagebox.showerror("Error", f"Backup gagal: {e}")
        msg = f"Backup disimpan: {len(self.sessions)} sesi, {na} akun, {nt} token login."
        if missing:
            msg += "\nFile client_secret tidak ditemukan untuk: " + ", ".join(missing)
        msg += "\n\nJAGA file ini: isinya Client Secret & token login. Jangan dibagikan."
        log(msg.replace("\n\n", " ").replace("\n", " "))
        messagebox.showinfo("Export Backup", msg)

    def import_backup_ui(self):
        if RUNNING:
            return messagebox.showinfo("Info", "Hentikan semua live yang sedang jalan dulu (tombol Stop), "
                                               "lalu Import Backup.")
        p = filedialog.askopenfilename(title="Pilih file backup", filetypes=[("JSON", "*.json")])
        if not p:
            return
        if not messagebox.askyesno("Import Backup",
                                   "Jadwal & pengaturan yang ada sekarang akan DIGANTI isi backup. Lanjut?"):
            return
        self.snapshot("sebelum-import")
        try:
            sessions, conf, ns, nt = import_backup(p)
        except Exception as e:
            return messagebox.showerror("Error", f"Import gagal: {e}")
        self.sessions = sessions
        self.plan_cache.clear()
        self.bags.clear()
        if conf is not None:
            self.conf.clear()   # objek sama dengan CONF global, jadi isi saja ulang
            self.conf.update(conf)
            self.conf.setdefault("accounts", [])
            self.conf.setdefault("chan", {})
            self.conf.setdefault("plans", {})
            self.conf.setdefault("auto_on", True)
            self.acc_var.set("")
        self.save_conf()
        self.save_data()
        self.refresh_accounts()
        self.update_auto_btn()
        self.refresh()
        log(f"Import selesai: {len(sessions)} sesi, {ns} akun, {nt} token login")
        self.log_accounts()
        if nt:
            log("Tidak perlu login ulang. Tekan Aktifkan Jadwal (dan centang Live Abadi di sidebar bila perlu).")

    # ---- background
    def scheduler(self):
        while True:
            try:
                now = dt.datetime.now()
                self.tick_weekly(now)          # tiap sesi dicek saklar Jadwal channel-nya sendiri
                for acc in list(self.conf["accounts"]):
                    if self.sched_on(acc):
                        self.tick_daily(acc, now)
                    if self.auto_on(acc):
                        self.tick_eternal(acc)
            except Exception as e:
                log(f"Scheduler error: {e}")
            time.sleep(5)

    def session_times(self, s, day=None):
        """Jam tayang tanggal `day` (default hari ini) untuk sesi s: jam mulai apa adanya, atau hasil acak (disimpan sehari penuh)."""
        base = parse_times(s["start"])[0]
        if not sess_randomized(s):
            return base
        with self.plan_lock:
            today = dt.datetime.now().strftime("%Y-%m-%d")
            sig = sess_sig(s)
            sp = self.conf.setdefault("sess_plan", {})
            day = day or today
            key = s["id"] if day == today else s["id"] + "#next"
            ok = lambda x: bool(x and x.get("date") == day and x.get("sig") == sig)
            p = sp.get(key)
            if day == today and not ok(p) and ok(sp.get(s["id"] + "#next")):
                p = sp[s["id"]] = sp.pop(s["id"] + "#next")      # jadwal "besok" kemarin = hari ini
                self.save_conf()
            if not ok(p):
                src = {}
                times = gen_session_times(s, src)
                sp[key] = p = {"date": day, "sig": sig, "times": times,
                                   "base": {t: src[t] for t in times if t in src}}
                self.save_conf()
                log(f"Jadwal acak {'hari ini' if day == today else 'besok'}: {len(times)} event -> " + (", ".join(times) or "(kosong)"), s["id"])
            return list(p["times"])

    def ensure_round_plan(self, acc, now):
        """Putaran live per hari: dari semua jadwal channel hari ini, pilih acak N (Min..Maks) yang tayang.
        Hasil disimpan di conf['round_plan'][acc] = {date, n, total, skip: ['sid@HH:MM', ...]}."""
        rd = get_chan(acc)["rounds"]
        if not rd.get("on"):
            return None
        today = now.strftime("%Y-%m-%d")
        plans = self.conf.setdefault("round_plan", {})
        p = plans.get(acc)
        if p and p.get("date") == today:
            return p
        slots, forced = [], []
        for s in self.sessions:
            if s.get("api") != acc or s.get("daily") or DAYS[now.weekday()] not in s["days"]:
                continue
            for t in self.session_times(s):
                slots.append(f"{s['id']}@{t}")
                if f"{today} {t}" in s.get("fired", []):
                    forced.append(f"{s['id']}@{t}")      # sudah jalan -> terhitung 1 putaran
        lo = max(0, to_int(rd.get("min"), 0))
        hi = max(lo, to_int(rd.get("max"), lo))
        n = min(len(slots), random.randint(lo, hi))
        n = max(n, len(forced))
        rest = [x for x in slots if x not in forced]
        chosen = set(forced) | set(random.sample(rest, max(0, n - len(forced))))
        p = plans[acc] = {"date": today, "n": n, "total": len(slots),
                          "skip": [x for x in slots if x not in chosen]}
        self.save_conf()
        log(f"Putaran live [{chan_name(acc)}]: hari ini {n} dari {len(slots)} jadwal"
            + (f" (dilewati: {', '.join(x.split('@')[1] for x in p['skip'])})" if p["skip"] else ""))
        return p

    def round_skipped(self, s, t):
        """True bila slot jam t milik sesi s dilewati oleh rencana putaran hari ini."""
        p = (self.conf.get("round_plan") or {}).get(s.get("api"))
        today = dt.datetime.now().strftime("%Y-%m-%d")
        return bool(p and p.get("date") == today and f"{s['id']}@{t}" in p.get("skip", [])
                    and get_chan(s["api"])["rounds"].get("on"))

    def prep_seconds(self):
        return max(0, min(180, to_int(self.conf.get("prep_minutes"), PREP_MINUTES))) * 60

    def slot_sig(self, s):
        f = session_fields(s)
        f.pop("start")
        return json.dumps(f, sort_keys=True, default=str)

    def cancel_stale(self, now):
        """Batalkan persiapan yang belum jadi event bila jadwal dimatikan / diubah, lalu jadwalkan ulang."""
        for rid, r in list(RUNNING.items()):
            slot = r.s.get("_slot")
            if not slot or r.bid or r.stop_flag:
                continue
            kind, pid, date, t, sig = slot
            if r.s.get("_sched_at", 0) - now.timestamp() <= EVENT_LEAD:
                continue
            if kind == "daily":
                plan = (self.conf.get("plans") or {}).get(pid) or {}
                if self.sched_on(pid) and get_chan(pid)["daily"]["on"] and t in plan.get("times", []):
                    continue
                if t in plan.get("done", []):
                    plan["done"].remove(t)
            else:
                s = next((x for x in self.sessions if x["id"] == pid), None)
                if s:
                    day = dt.datetime.strptime(date, "%Y-%m-%d")
                    if self.sched_on(s.get("api")) and not s.get("daily") and DAYS[day.weekday()] in s["days"] \
                            and self.slot_sig(s) == sig and t in self.session_times(s, date) \
                            and not (date == now.strftime("%Y-%m-%d") and self.round_skipped(s, t)):
                        continue
                    s["fired"] = [k for k in s.get("fired", []) if k != f"{date} {t}"]
                    self.save_data()
            r.requeue = True
            r.stop()

    def tick_weekly(self, now):
        if not hasattr(self, "_off_warned"):
            self._off_warned = {}
        today = now.strftime("%Y-%m-%d")
        lead = self.prep_seconds()
        for acc in {s.get("api") for s in self.sessions}:
            try:
                self.ensure_round_plan(acc, now)
            except Exception as ex:
                log(f"Rencana putaran gagal: {ex}")
        self.cancel_stale(now)
        # hari ini, dan besok bila jam persiapannya sudah melewati tengah malam
        days = [now] + ([now + dt.timedelta(seconds=lead)] if (now + dt.timedelta(seconds=lead)).date() != now.date()
                        else [])
        for s in list(self.sessions):
            if s.get("daily"):
                continue  # waktunya diatur Mode Acak Harian
            for day in days:
                date = day.strftime("%Y-%m-%d")
                if DAYS[day.weekday()] not in s["days"]:
                    continue
                if date != today and get_chan(s["api"])["rounds"].get("on"):
                    continue  # putaran harian baru disusun setelah ganti hari
                for hhmm in self.session_times(s, date):
                    at = dt.datetime.strptime(f"{date} {hhmm}", "%Y-%m-%d %H:%M")
                    if -60 < (at - now).total_seconds() <= lead:
                        self.start_slot(s, date, hhmm, at, now)

    def start_slot(self, s, date, hhmm, at, now):
        key = f"{date} {hhmm}"
        if key in s.get("fired", []):
            return
        if not self.sched_on(s.get("api")):
            if (at - now).total_seconds() <= 0 and key not in self._off_warned.setdefault(s["id"], set()):
                self._off_warned[s["id"]].add(key)
                log(f"Jadwal {hhmm} DILEWATI: jadwal channel [{chan_name(s.get('api'))}] belum diaktifkan - "
                    "tekan tombol Aktifkan Jadwal", s["id"])
            return
        today = now.strftime("%Y-%m-%d")
        if date == today and self.round_skipped(s, hhmm):
            return      # jadwal ini tidak terpilih di putaran hari ini
        rid = f"{s['id']}:{slot_tag(hhmm)}"
        if any(r == rid or r.startswith(rid + "x") for r in list(RUNNING)):
            return      # live di jam ini masih berjalan / sedang dibatalkan, dicek lagi nanti
        try:
            self.build_slot_plan()
        except Exception as ex:
            log(f"Rencana acak dilewati: {ex}")
        s["fired"] = [k for k in s.get("fired", []) if k[:10] >= today] + [key]
        s["last_run"] = today
        self.save_data()
        log(f"Jadwal {hhmm}: mulai disiapkan, live dimulai tepat pukul {hhmm}", s["id"])
        copies = max(1, to_int(s.get("copies"), 1))
        extra = {"_title": self.slot_title(s, hhmm, date)} if copies == 1 else {}
        extra["_sched_at"] = at.timestamp()
        extra["_slot"] = ("week", s["id"], date, hhmm, self.slot_sig(s))
        if copies == 1 and date == today:
            pe = self.slot_entry(s, hhmm) or {}
            extra.update({"_key": pe.get("key"), "_video_pick": pe.get("video"), "_thumb_pick": pe.get("thumb")})
        launch_many(s, tag=slot_tag(hhmm), extra=extra)

    def tick_daily(self, acc, now):
        d = get_chan(acc)["daily"]
        if not d["on"]:
            return
        today = now.strftime("%Y-%m-%d")
        plan = self.conf.setdefault("plans", {}).get(acc)
        if not plan or plan.get("date") != today:
            times = gen_daily_times(d)
            plan = {"date": today, "times": times, "done": []}
            self.conf["plans"][acc] = plan
            self.save_conf()
            log(f"Mode Acak Harian [{chan_name(acc)}]: {len(times)} event hari ini -> "
                + (", ".join(times) or "(kosong - isi jam dasar)"))
        for t in plan["times"]:
            if t in plan["done"]:
                continue
            hh, mm = int(t[:2]), int(t[3:])
            late = (now - now.replace(hour=hh, minute=mm, second=0, microsecond=0)).total_seconds()
            if -self.prep_seconds() <= late < 120:
                plan["done"].append(t)
                self.save_conf()
                self.fire_daily(acc, t)

    def fire_daily(self, acc, t):
        pool = [x for x in self.sessions if x["api"] == acc and x.get("daily")]
        if pool:
            bag = [i for i in self.bags.get(acc, []) if any(x["id"] == i for x in pool)]
            if not bag:
                bag = [x["id"] for x in pool]
                random.shuffle(bag)
            sid = bag.pop()
            self.bags[acc] = bag
            base = next(x for x in pool if x["id"] == sid)
        else:
            base = self.daily_base(acc)
        s = self.daily_session(acc, base)
        if not s["video_src"].strip():
            return log(f"Acak harian {t} [{chan_name(acc)}]: belum ada Video. Isi di tab 'Konten Live' "
                       "(Pengaturan Channel > Mode Acak Harian) atau centang 'Ikut Mode Acak Harian' di sebuah sesi")
        log(f"Acak harian {t}: memulai live", s["id"])
        at = dt.datetime.now().replace(hour=int(t[:2]), minute=int(t[3:5]), second=0, microsecond=0).timestamp()
        date = dt.datetime.now().strftime("%Y-%m-%d")
        launch_many(s, tag=t.replace(":", "") + uuid.uuid4().hex[:3],
                    extra={"_sched_at": at, "_slot": ("daily", acc, date, t, "")})

    def eternal_session(self, acc):
        """Susun sesi live abadi; field yang kosong mengikuti sesi pertama channel (akun) ini."""
        ee = get_chan(acc)["eternal"]
        mine = [x for x in self.sessions if x["api"] == acc]
        base = next((x for x in mine if x.get("daily")), mine[0] if mine else None)
        s = new_session()
        s.update(id="ET-" + chan_aid(acc), channel="Live Abadi", api=acc, nonstop=True,
                 privacy=ee["privacy"], category=ee["category"], tags=ee["tags"], _eternal=True,
                 tr_on=bool(ee.get("tr_on")), tr_src=ee.get("tr_src") or "id", tr_langs=list(ee.get("tr_langs") or []),
                 tr_title=ee.get("tr_title", ""), tr_desc=ee.get("tr_desc", ""))
        for k, fb in (("title", "title_src"), ("desc", "desc")):
            v = ee[k]
            s[fb] = v if v.strip() else (base.get(fb, "") if base else "")
        for kind in ("video", "thumb"):
            if ee[kind + "_src"].strip():
                s[kind + "_mode"], s[kind + "_src"] = ee[kind + "_mode"], ee[kind + "_src"]
            elif base:
                s[kind + "_mode"], s[kind + "_src"] = base[kind + "_mode"], base[kind + "_src"]
        return s

    def tick_eternal(self, acc):
        ee = get_chan(acc)["eternal"]
        rid = "ET-" + chan_aid(acc)
        if not ee["on"]:
            if rid in RUNNING:
                RUNNING[rid].stop()
            return
        if rid in RUNNING or rid in PAUSED or time.time() < ETERNAL_NEXT.get(rid, 0):
            return
        if not self.eternal_gate(ee):
            return
        log(f"Live abadi [{chan_name(acc)}]: memulai", rid)
        launch(self.eternal_session(acc))

    def pump(self):
        try:
            while True:
                line = log_q.get_nowait()
                self.logbox.config(state="normal")
                tg = log_tag(line)
                self.logbox.insert("end", line + "\n", (tg,) if tg else ())
                self.logbox.see("end")
                self.logbox.config(state="disabled")
        except queue.Empty:
            pass
        changed = False
        try:
            while True:
                rid, st, key = ui_q.get_nowait()
                pid = rid.split(":")[0]
                if st in self.FINAL:
                    self.rstat.pop(rid, None)
                    self.status[pid] = st
                else:
                    self.rstat[rid] = st
                if key is not None:
                    self.keys[pid] = key
                    self.keys[rid] = key
                changed = True
        except queue.Empty:
            pass
        if changed:
            self.refresh()
        self.after(300, self.pump)


if __name__ == "__main__":
    App().mainloop()
