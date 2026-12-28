import os
import platform
import socket
import shutil
import string
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, scrolledtext

def lay_thong_tin_he_thong():
    thong_tin = []
    thong_tin.append("=== BÁO CÁO CẤU HÌNH HỆ THỐNG & MẠNG ===")
    thong_tin.append(f"Thời gian kiểm tra : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    thong_tin.append(f"Tên máy tính (Host): {socket.gethostname()}")
    
    # Lấy địa chỉ IP nội bộ
    try:
        ip_noi_bo = socket.gethostbyname(socket.gethostname())
    except Exception:
        ip_noi_bo = "Không xác định"
    thong_tin.append(f"Địa chỉ IP nội bộ  : {ip_noi_bo}")
    
    thong_tin.append(f"Hệ điều hành       : {platform.system()} {platform.release()} (Build {platform.version()})")
    thong_tin.append(f"Kiến trúc          : {platform.machine()}")
    thong_tin.append(f"Bộ xử lý (CPU)     : {platform.processor()}")
    thong_tin.append(f"Số luồng CPU       : {os.cpu_count()} luồng")
    thong_tin.append("\n--- DUNG LƯỢNG CÁC Ổ ĐĨA ---")

    # Quét các ổ đĩa trên Windows (A-Z) hoặc phân vùng gốc trên Linux/Mac
    if os.name == "nt":
        for ky_tu in string.ascii_uppercase:
            o_dia = f"{ky_tu}:\\"
            if os.path.exists(o_dia):
                tong, da_dung, trong = shutil.disk_usage(o_dia)
                phan_tram = round((da_dung / tong) * 100, 1)
                thong_tin.append(
                    f"Ổ {ky_tu}: | Tổng: {tong // (2**30)} GB | "
                    f"Đã dùng: {da_dung // (2**30)} GB ({phan_tram}%) | "
                    f"Còn trống: {trong // (2**30)} GB"
                )
    else:
        tong, da_dung, trong = shutil.disk_usage("/")
        thong_tin.append(f"Phân vùng / : Tổng {tong // (2**30)} GB | Còn trống {trong // (2**30)} GB")

    return "\n".join(thong_tin)

def xuat_bao_cao():
    noi_dung = lay_thong_tin_he_thong()
    txt_hien_thi.delete(1.0, tk.END)
    txt_hien_thi.insert(tk.END, noi_dung)

    ten_tep = f"Bao_Cao_He_Thong_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(ten_tep, "w", encoding="utf-8") as f:
        f.write(noi_dung)
    messagebox.showinfo("Hoàn tất", f"Đã lưu báo cáo chi tiết tại:\n{os.path.abspath(ten_tep)}")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Xuất Báo Cáo Cấu Hình Máy Tính")
    root.geometry("560x380")

    tk.Button(root, text="QUÉT CẤU HÌNH & XUẤT BÁO CÁO (.TXT)", bg="#0066cc", fg="white", font=("Arial", 10, "bold"), pady=6, command=xuat_bao_cao).pack(fill="x", padx=15, pady=10)
    txt_hien_thi = scrolledtext.ScrolledText(root, font=("Consolas", 9))
    txt_hien_thi.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    
    xuat_bao_cao()
    root.mainloop()
