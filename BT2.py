# 1. Phân tích lỗi trong code hiện tại

# transaction.strip() không thay đổi chuỗi gốc
# → Chuỗi (str) trong Python là immutable. Phương thức strip() trả về chuỗi mới nhưng không gán lại biến nên transaction vẫn giữ nguyên khoảng trắng thừa.
# split("-") là sai hoàn toàn
# → Dấu phân cách thực tế là " | " (pipe có khoảng trắng hai bên).
# → Trong "PYTHON-01" có dấu -, nên split("-") làm hỏng cấu trúc:Pythonparts = ["  nguyEN vAn a | PYTHON", "01 | 15000000 | paid  "]→ Dẫn đến index sai, lấy dữ liệu lệch.
# Không strip từng phần sau khi split → Tên học viên và các trường khác vẫn còn khoảng trắng thừa.
# Không chuyển amount sang số → Không thể format tiền với dấu phẩy hàng nghìn (15,000,000).
# Không gán lại kết quả các phương thức chuỗi.

# ==================== CODE ĐÃ SỬA ====================

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# Bước 1: Xóa khoảng trắng thừa hai đầu
transaction = transaction.strip()

# Bước 2: Tách theo delimiter đúng
parts = transaction.split(" | ")

# Bước 3: Kiểm tra đủ 4 phần
if len(parts) != 4:
    print("Lỗi: Chuỗi giao dịch không đúng định dạng!")
else:
    # Chuẩn hóa từng trường
    student_name = parts[0].strip().title()
    course_code = parts[1].strip()
    amount_str = parts[2].strip()
    status = parts[3].strip().upper()

    # Chuyển amount sang số để format
    try:
        amount = int(amount_str)
        amount_formatted = f"{amount:,}".replace(",", ".")
        # Hoặc: format(amount, ",d").replace(",", ".")
    except ValueError:
        amount_formatted = amount_str  # fallback

    # In kết quả theo yêu cầu
    print("Học viên:", student_name)
    print("Khóa học:", course_code)
    print("Số tiền:", amount_formatted, "VND")
    print("Trạng thái:", status)