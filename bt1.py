student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

'''
student_name.strip() không làm thay đổi trực tiếp biến vì chuỗi (string) trong Python là immutable (bất biến).

.strip()
.title()
.upper()
.lower()

không sửa trực tiếp chuỗi gốc mà tạo ra một chuỗi mới.
'''
