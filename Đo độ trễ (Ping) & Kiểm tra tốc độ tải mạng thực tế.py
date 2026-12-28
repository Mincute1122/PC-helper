import time
import urllib.request
import subprocess
import platform
import threading
import tkinter as tk
from tkinter import scrolledtext

def do_ping(host):
    tham_so = "-n" if platform.system().lower() == "windows" else "-c"
    lenh = ["ping", tham_so, "4", host]
    try:
        ket_qua = subprocess.check_output(lenh, universal_newlines=True, stderr=subprocess.STDOUT)
        for dong in ket_qua.splitlines():
            if "Average" in dong or "Trung bình" in dong or "rtt" in dong:
                return dong.strip()
        return "Phản hồi thành công (xem chi tiết CMD)"
    except Exception:
        return "Mất kết nối / Hết thời gian chờ"

def do_toc_do_tai():
    # Tải tệp thử nghiệm 10MB từ máy chủ CDN tốc độ cao của Cloudflare
    url_test = "https://cloudflare.com"
    try:
        bat_dau = time.time()
        req = urllib.request.Request(url_test, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as response:
            du_lieu = response.read()
        thoi_gian = time.time() - bat_dau
        
        kich_thuoc_mb = len(du_lieu) / (1024 * 1024)
        toc_do_mbps = (len(du_lieu) * 8) / (thoi_gian * 1_000_000)
        return f"Đã tải {kich_thuoc_mb:.2f} MB trong {thoi_gian:.2f}s => Tốc độ: {toc_do_mbps:.2f} Mbps"
    except Exception as e:
        return f"Lỗi kiểm tra tốc độ tải: {e}"

def chay_kiem_tra():
    btn_test.config(state="disabled")
    log.delete(1.0, tk.END)
    
    def tac_vu():
        log.insert(tk.END, "[1/3] Đang kiểm tra độ trễ Ping tới Google DNS (8.8.8.8)...\n")
        log.insert(tk.END, f"  -> {do_ping('8.8.8.8')}\n\n")

        log.insert(tk.END, "[2/3] Đang kiểm tra độ trễ Ping tới Cloudflare (1.1.1.1)...\n")
        log.insert(tk.END, f"  -> {do_ping('1.1.1.1')}\n\n")

        log.insert(tk.END, "[3/3] Đang đo băng thông tải xuống thực tế (10MB)...\n")
        log.insert(tk.END, f"  -> {do_toc_do_tai()}\n")
        btn_test.config(state="normal")

    threading.Thread(target=tac_vu, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Công Cụ Đo Kiểm Tốc Độ & Độ Trễ Mạng")
    root.geometry("540x320")

    btn_test = tk.Button(root, text="BẮT ĐẦU KIỂM TRA MẠNG", bg="#28a745", fg="white", font=("Arial", 10, "bold"), pady=6, command=chay_kiem_tra)
    btn_test.pack(fill="x", padx=15, pady=10)

    log = scrolledtext.ScrolledText(root, font=("Consolas", 9))
    log.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    root.mainloop()
