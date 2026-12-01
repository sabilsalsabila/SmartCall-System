import tkinter as tk
from tkinter import ttk
import serial
import threading
from datetime import datetime
import queue

# --- KONFIGURASI PORT ---
PORT = "COM4"      # Pastikan port ini sesuai dengan port Arduino RECEIVER Anda
BAUD = 9600

counter = 0
data_queue = queue.Queue()
arduino = None
is_connected = False

# --- PROSES KONEKSI SERIAL ---
try:
    # timeout=1 mencegah Python hang/membeku saat membuka koneksi port
    arduino = serial.Serial(PORT, BAUD, timeout=1)
    is_connected = True
    print(f"BERHASIL: Terhubung ke Arduino Receiver di {PORT}!")
except Exception as e:
    is_connected = False
    print(f"INFO: Gagal membuka {PORT} ({e}). Berjalan dalam mode offline.")


def listen():
    """Fungsi pembaca data Serial Arduino (Berjalan di background thread)"""
    global is_connected
    while True:
        if arduino and is_connected:
            try:
                raw_data = arduino.readline()
                if raw_data:
                    # Decode bytes menjadi teks dan hapus spasi/enter tersembunyi
                    data = raw_data.decode('utf-8', errors='ignore').strip()
                    if data:
                        # Masukkan data ke antrean (queue) untuk diproses di GUI
                        data_queue.put(data)
            except Exception as e:
                print(f"Koneksi serial terputus: {e}")
                is_connected = False
                break


def update_gui():
    """Fungsi pengupdate komponen GUI (Berjalan real-time di main thread)"""
    global counter
    
    try:
        # Ambil semua data yang ada di dalam antrean queue
        while not data_queue.empty():
            data = data_queue.get_nowait()
            
            # Tampilkan teks asli apapun yang masuk dari Arduino ke label Last Message
            messageLabel.config(text=data)
            
            # CEK SENSITIF: Jika data mengandung kata "CALL"
            if "CALL" in data:
                counter += 1
                
                # Perbarui komponen status, counter, dan waktu panggilan
                statusLabel.config(text="ORDER CALLED", foreground="red")
                counterLabel.config(text=str(counter))
                
                now = datetime.now().strftime("%H:%M:%S")
                timeLabel.config(text=now)
                
                # Masukkan riwayat ke dalam Activity Log
                log.insert(tk.END, f"{now}   CALL\n")
                log.see(tk.END)  # Otomatis scroll ke baris log paling bawah
                
    except Exception as e:
        print(f"Error update GUI: {e}")
        
    # Periksa data baru lagi setiap 100 milidetik (0.1 detik)
    window.after(100, update_gui)


def reset():
    """Fungsi untuk mereset ulang hitungan panggilan"""
    global counter
    counter = 0
    counterLabel.config(text="0")
    statusLabel.config(text="WAITING", foreground="black")
    messageLabel.config(text="-")
    timeLabel.config(text="-")


# --- PEMBUATAN ELEMEN GUI (TKINTER) ---
window = tk.Tk()
window.title("SmartCall System")
window.geometry("500x550")

# Judul Aplikasi
title = tk.Label(window, text="SMARTCALL SYSTEM", font=("Arial", 18, "bold"))
title.pack(pady=10)

ttk.Separator(window).pack(fill="x")

# Indikator Koneksi Hardware USB
tk.Label(window, text="Receiver Status", font=("Arial", 10, "bold")).pack(pady=(10, 0))
if is_connected:
    receiver = tk.Label(window, text="CONNECTED", fg="green", font=("Arial", 14, "bold"))
else:
    receiver = tk.Label(window, text="DISCONNECTED (CEK KABEL/PORT)", fg="red", font=("Arial", 12, "bold"))
receiver.pack()

# Pesan Terakhir dari Serial (Akan menampilkan 'RECEIVER READY' atau 'CALL')
tk.Label(window, text="Last Message", font=("Arial", 10)).pack(pady=(10, 0))
messageLabel = tk.Label(window, text="-", font=("Arial", 14))
messageLabel.pack()

# Status Pesanan
tk.Label(window, text="Order Status", font=("Arial", 10)).pack(pady=(10, 0))
statusLabel = tk.Label(window, text="WAITING", font=("Arial", 16, "bold"))
statusLabel.pack()

# Jumlah Hitungan Panggilan
tk.Label(window, text="Call Counter", font=("Arial", 10)).pack(pady=(10, 0))
counterLabel = tk.Label(window, text="0", font=("Arial", 24, "bold"))
counterLabel.pack()

# Jam Panggilan Terakhir
tk.Label(window, text="Last Call", font=("Arial", 10)).pack(pady=(10, 0))
timeLabel = tk.Label(window, text="-", font=("Arial", 14))
timeLabel.pack()

# Tombol Reset
button = tk.Button(window, text="RESET COUNTER", font=("Arial", 10, "bold"), command=reset, bg="#f0f0f0", padx=10, pady=5)
button.pack(pady=15)

# Log Riwayat Aktivitas
tk.Label(window, text="Activity Log", font=("Arial", 10, "bold")).pack()
log = tk.Text(window, height=12, width=55, font=("Courier New", 10))
log.pack(pady=5)


# --- MENJALANKAN THREAD & LOOP SYSTEM ---
# 1. Jalankan background thread untuk membaca port serial secara konstan
thread = threading.Thread(target=listen)
thread.daemon = True
thread.start()

# 2. Jalankan mesin penjadwal pengecekan data berkala untuk GUI
window.after(100, update_gui)

# 3. Mulai loop utama Tkinter
window.mainloop()