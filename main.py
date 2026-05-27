# Nhịp tim > 120 nhịp/phút: Đỏ (RED) — Nguy kịch, cấp cứu ngay
# Nhịp tim > 100 nhịp/phút: Vàng (YELLOW) — Bất thường, cần theo dõi sát
# Nhịp tim < 60 nhịp/phút: Xanh dương (BLUE) — Nhịp tim chậm, cần kiểm tra thêm
# Nhịp tim từ 60 đến 100: Xanh lá (GREEN) — Ổn định, chờ theo thứ tự

print("---- EMERGENCY TRIAGE SYSTEM ----")

heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")