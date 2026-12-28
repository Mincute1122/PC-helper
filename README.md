#Danh sách công cụ & Hướng dẫn sử dụng#
1. Đo độ trễ (Ping) & Kiểm tra tốc độ tải mạng thực tế.pyMục đích: Đo độ trễ (ping) tới Google DNS & Cloudflare, đồng thời đo tốc độ tải xuống thực tế.Cách chạy:Bashpython "Đo độ trễ (Ping) & Kiểm tra tốc độ tải mạng thực tế.py"
Nhấn nút BẮT ĐẦU KIỂM TRA MẠNG.
Kết quả hiện ngay trong cửa sổ log (ping + tốc độ Mbps).
2. Giám sát dung lượng ổ đĩa & Cảnh báo đầy bộ nhớ.pyMục đích: Kiểm tra phần trăm dung lượng các ổ đĩa, cảnh báo khi vượt 85%, và liệt kê Top 10 file nặng nhất trên ổ sắp đầy.Cách chạy:Bashpython "Giám sát dung lượng ổ đĩa & Cảnh báo đầy bộ nhớ.py"
Script tự chạy kiểm tra ngay khi mở.
Nhấn nút để quét lại.
Nếu có ổ đĩa vượt ngưỡng sẽ hiện cảnh báo + danh sách file lớn.
3. Quét cổng mạng (Port Scanner) & Giám sát kết nối ngầm.pyMục đích: Quét các cổng dịch vụ phổ biến (FTP, SSH, HTTP, HTTPS, RDP, MySQL…) trên một IP/tên miền.Cách chạy:Bashpython "Quét cổng mạng (Port Scanner) & Giám sát kết nối ngầm.py"
Nhập IP hoặc tên miền (mặc định 127.0.0.1).
Nhấn Quét Cổng.
Kết quả hiện các cổng đang mở kèm mô tả dịch vụ.
4. Xuất báo cáo cấu hình phần cứng & Thông tin mạng.pyMục đích: Thu thập thông tin máy (OS, CPU, IP, dung lượng ổ đĩa…) và xuất ra file .txt.Cách chạy:Bashpython "Xuất báo cáo cấu hình phần cứng & Thông tin mạng.py"
Nhấn nút QUÉT CẤU HÌNH & XUẤT BÁO CÁO.
Báo cáo được lưu thành file dạng Bao_Cao_He_Thong_YYYYMMDD_HHMMSS.txt ngay trong thư mục chạy script.

Ghi chú
Tất cả script GUI dùng Tkinter → chạy được trên Windows / Linux / macOS (miễn có Python + Tkinter).
Các script quét ổ đĩa và port scanner chạy an toàn trên máy local, không cần quyền admin.
Nên đặt tất cả file trong cùng một thư mục để dễ quản lý.
Chúc bạn dùng hiệu quả!
