print("--- HỆ THỐNG SÀNG LỌC NGƯỜI HIẾN MÁU ---")
donor_age = int(input("Nhập tuổi người hiến: "))
donor_weight = float(input("Nhập cân nặng người hiến (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Kết quả: ĐỦ ĐIỀU KIỆN. Vui lòng đến phòng hiến máu.")
else:
    print("Kết quả: KHÔNG ĐỦ ĐIỀU KIỆN. Cảm ơn sự quan tâm của bạn.")