import os
import shutil
import string
import tkinter as tk
from tkinter import messagebox, scrolledtext

NGUONG_CANH_BAO = 85.0 # Cảnh báo khi ổ đĩa đầy trên 85%

def tim_top_tep_nang(o_dia, top_n=10):
    danh_sach_tep = []
    for root, _, files in os.walk(o_dia):
        for f in files:
            duong_dan = os.path.join(root, f)
            try:
                kich_thuoc = os.path.getsize(duong_dan)
                danh_sach_tep.append((kich_thuoc, duong_dan))
            except Exception:
                pass
    danh_sach_tep.sort(reverse=True, key=lambda x: x[0])
    return danh_sach_tep[:top_n]

def kiem_tra_o_dia():
    txt_ket_qua.delete(1.0, tk.END)
    co_canh_bao = False

    cac_o_dia = [f"{c}:\\" for c in string.ascii_uppercase if os.path.exists(f"{c}:\\")] if os.name == "nt" else ["/"]

    for o_dia in cac_o_dia:
        tong, da_dung, trong = shutil.disk_usage(o_dia)
        phan_tram = round((da_dung / tong) * 100, 1)
        trang_thai = "⚠️ NGUY HIỂM (SẮP ĐẦY)" if phan_tram >= NGUONG_CANH_BAO else "✅ An toàn"

        txt_ket_qua.insert(tk.END, f"Ổ đĩa [{o_dia}] - Đã dùng: {phan_tram}% ({trong // (2**30)} GB trống) -> {trang_thai}\n")

        if phan_tram >= NGUONG_CANH_BAO:
            co_canh_bao = True
            txt_ket_qua.insert(tk.END, f"   >>> Đang quét Top 10 tệp chiếm dung lượng lớn nhất trên {o_dia}...\n")
            root.update()
            for size, path in tim_top_tep_nang(o_dia):
                txt_ket_qua.insert(tk.END, f"       - {round(size / (2**30), 2)} GB : {path}\n")
            txt_ket_qua.insert(tk.END, "\n")

    if co_canh_bao:
        messagebox.showwarning("Cảnh báo dung lượng", f"Phát hiện ổ đĩa sử dụng vượt mức {NGUONG_CANH_BAO}%! Vui lòng xem danh sách tệp nặng để dọn dẹp.")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Giám Sát Dung Lượng Ổ Đĩa & Tìm Tệp Nặng")
    root.geometry("680x400")

    tk.Button(root, text="KIỂM TRA DUNG LƯỢNG & QUÉT TỆP CHIẾM BỘ NHỚ", bg="#d9534f", fg="white", font=("Arial", 10, "bold"), pady=6, command=kiem_tra_o_dia).pack(fill="x", padx=15, pady=10)
    txt_ket_qua = scrolledtext.ScrolledText(root, font=("Consolas", 9))
    txt_ket_qua.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    
    kiem_tra_o_dia()
    root.mainloop()
