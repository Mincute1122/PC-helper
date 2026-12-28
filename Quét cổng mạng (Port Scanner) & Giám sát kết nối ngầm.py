import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

CONG_PHO_BIEN = {
    21: "FTP (Truyền tệp)",
    22: "SSH (Điều khiển từ xa)",
    23: "Telnet (Cảnh báo bảo mật kém)",
    80: "HTTP (Web Server)",
    443: "HTTPS (Web bảo mật)",
    445: "SMB (Chia sẻ thư mục Windows)",
    554: "RTSP (Luồng Camera IP)",
    3306: "MySQL Database",
    3389: "RDP (Remote Desktop)",
    8080: "HTTP Proxy / Web phụ"
}

def quet_cong():
    muc_tieu = entry_ip.get().strip()
    if not muc_tieu:
        return

    btn_quet.config(state="disabled")
    txt_log.delete(1.0, tk.END)
    txt_log.insert(tk.END, f"[*] Đang quét các cổng dịch vụ trên: {muc_tieu}...\n\n")

    def tac_vu():
        so_cong_mo = 0
        for port, mo_ta in CONG_PHO_BIEN.items():
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            ket_qua = sock.connect_ex((muc_tieu, port))
            if ket_qua == 0:
                txt_log.insert(tk.END, f"[MỞ]   Cổng {port:<5} -> {mo_ta}\n")
                so_cong_mo += 1
            sock.close()
        
        txt_log.insert(tk.END, f"\n=== Hoàn tất: Phát hiện {so_cong_mo} cổng đang mở trên {muc_tieu} ===")
        btn_quet.config(state="normal")

    threading.Thread(target=tac_vu, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Quét Cổng Dịch Vụ Mạng (LAN / Localhost)")
    root.geometry("540x360")

    frame = tk.Frame(root, padx=15, pady=10)
    frame.pack(fill="x")

    tk.Label(frame, text="Địa chỉ IP / Tên miền:").pack(side="left")
    entry_ip = tk.Entry(frame, width=22, font=("Arial", 10))
    entry_ip.insert(0, "127.0.0.1")
    entry_ip.pack(side="left", padx=8)

    btn_quet = tk.Button(frame, text="Quét Cổng", bg="#0066cc", fg="white", font=("Arial", 9, "bold"), command=quet_cong)
    btn_quet.pack(side="left")

    txt_log = scrolledtext.ScrolledText(root, font=("Consolas", 9))
    txt_log.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    root.mainloop()
