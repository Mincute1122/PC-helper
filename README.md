# Bộ công cụ Python tiện ích hệ thống & mạng

Tập hợp các script Python nhỏ gọn, giao diện GUI (Tkinter) hoặc console, hỗ trợ kiểm tra máy tính và mạng hàng ngày.

## Yêu cầu

- Python 3.8+
- Thư viện chuẩn: `tkinter` (thường có sẵn), `socket`, `subprocess`, `urllib`, `shutil`, `platform`...
- Riêng `chabot.py` cần cài thêm:
  ```bash
  pip install groq
  ```
  và điền API key của bạn vào file.

## Danh sách công cụ & Hướng dẫn sử dụng

### 1. Đo độ trễ (Ping) & Kiểm tra tốc độ tải mạng thực tế.py
**Mục đích:** Đo độ trễ (ping) tới Google DNS & Cloudflare, đồng thời đo tốc độ tải xuống thực tế.

**Cách chạy:**
```bash
python "Đo độ trễ (Ping) & Kiểm tra tốc độ tải mạng thực tế.py"
```
- Nhấn nút **BẮT ĐẦU KIỂM TRA MẠNG**.
- Kết quả hiện ngay trong cửa sổ log (ping + tốc độ Mbps).

---

### 2. Giám sát dung lượng ổ đĩa & Cảnh báo đầy bộ nhớ.py
**Mục đích:** Kiểm tra phần trăm dung lượng các ổ đĩa, cảnh báo khi vượt 85%, và liệt kê Top 10 file nặng nhất trên ổ sắp đầy.

**Cách chạy:**
```bash
python "Giám sát dung lượng ổ đĩa & Cảnh báo đầy bộ nhớ.py"
```
- Script tự chạy kiểm tra ngay khi mở.
- Nhấn nút để quét lại.
- Nếu có ổ đĩa vượt ngưỡng sẽ hiện cảnh báo + danh sách file lớn.

---

### 3. Quét cổng mạng (Port Scanner) & Giám sát kết nối ngầm.py
**Mục đích:** Quét các cổng dịch vụ phổ biến (FTP, SSH, HTTP, HTTPS, RDP, MySQL…) trên một IP/tên miền.

**Cách chạy:**
```bash
python "Quét cổng mạng (Port Scanner) & Giám sát kết nối ngầm.py"
```
- Nhập IP hoặc tên miền (mặc định `127.0.0.1`).
- Nhấn **Quét Cổng**.
- Kết quả hiện các cổng đang mở kèm mô tả dịch vụ.

---

### 4. Xuất báo cáo cấu hình phần cứng & Thông tin mạng.py
**Mục đích:** Thu thập thông tin máy (OS, CPU, IP, dung lượng ổ đĩa…) và xuất ra file `.txt`.

**Cách chạy:**
```bash
python "Xuất báo cáo cấu hình phần cứng & Thông tin mạng.py"
```
- Nhấn nút **QUÉT CẤU HÌNH & XUẤT BÁO CÁO**.
- Báo cáo được lưu thành file dạng `Bao_Cao_He_Thong_YYYYMMDD_HHMMSS.txt` ngay trong thư mục chạy script.

---

### 5. chabot.py
**Mục đích:** Chatbot AI đơn giản dùng Groq (trả lời tiếng Việt).

**Cách chạy:**
1. Mở file và thay `PUT_YOUR_AI_API_HERE` bằng API key Groq của bạn.
2. Chạy:
   ```bash
   python chabot.py
   ```
3. Gõ tin nhắn, nhập `exit` hoặc `quit` để thoát.

---

### 6. damlake0.py
**Mục đích:** Game Đấm – Lá – Kéo (Rock-Paper-Scissors) chơi với máy.

**Cách chạy:**
```bash
python damlake0.py
```
- Nhập `Dam`, `La` hoặc `Keo`.
- Nhập `Thoat` để dừng.

---

## Ghi chú

- Tất cả script GUI dùng Tkinter → chạy được trên Windows / Linux / macOS (miễn có Python + Tkinter).
- Các script quét ổ đĩa và port scanner chạy an toàn trên máy local, không cần quyền admin.
- Nên đặt tất cả file trong cùng một thư mục để dễ quản lý.

Chúc bạn dùng hiệu quả!
