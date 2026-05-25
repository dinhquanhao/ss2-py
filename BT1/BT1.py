print("--- HỆ THỐNG PHÂN LOẠI CẤP CỨU ---")
heart_rate = int(input("Nhập nhịp tim bệnh nhân (bpm): "))

if heart_rate > 120:
    print("Mức ưu tiên: Đỏ - Tình trạng nguy kịch! Cần xử lý ngay.")
elif heart_rate > 100:
    print("Mức ưu tiên: Vàng - Bất thường. Cần theo dõi sát.")
elif heart_rate < 60:
    print("Mức ưu tiên: XANH DƯƠNG - Nhịp tim chậm. Cần siêu âm.")
else:
    print("Mức ưu tiên: XANH LÁ - Ổn định. Vui lòng chờ ở sảnh.")

print("Quá trình phân loại đã hoàn tất.")


