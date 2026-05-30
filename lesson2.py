# bao gồm employee_id, full_name, department, status
# dictionary truy cập bằng key, không truy cập bằng index như list
# không
# employee_id = employee["employee_id"]
# trong dictionary không có key "name"
# full_name
# vì key đúng là "status" chứ không phải "employee_status"
# employee["status"] = "official"
# dictionary không có phương thức append()
# không
# employee["base_salary"] = 15000000
# dictionary không có key "team"
# department

# code hoàn chỉnh 
# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)