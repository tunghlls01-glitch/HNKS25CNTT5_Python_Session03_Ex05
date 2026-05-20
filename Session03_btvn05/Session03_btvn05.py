'''
phân tích:
-- thiết kế input:
    user_id (str) điều kiện không rỗng
    name (str) điều kiện không rỗng
    salry (float) điều kiện lớn hơn 0
    score (float) điều kiện khoảng 1.0-5.0
    experience (int) điều kiện lớn hơn hoặc bằng 0
-- phác thảo:
    Bắt đầu 
    -- KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI
       - nhập mã (check điều kiện trên nếu đúng thoát vòng lặp, sai in thông báo nhập lại)
       - nhập tên (check điều kiện trên nếu đúng thoát vòng lặp, sai in thông báo nhập lại)
       - nhập lương (check điều kiện trên nếu đúng thoát vòng lặp, sai in thông báo nhập lại)
       - nhập điểm (check điều kiện trên nếu đúng thoát vòng lặp, sai in thông báo nhập lại)
       - nhập kinh nghiệm (check điều kiện trên nếu đúng thoát vòng lặp, sai in thông báo nhập lại)
    -- E-PROFILE CẬP NHẬT   
        in ra: mã, tên, lương, điểm, kinh nghiệm
    --  IT SYSTEM LOG  
        in ra các type của từng trường: mã, tên, lương, điểm, kinh nghiệm
    -- muốn nhập tiếp nhân viên tiếp theo không 
        y là có => nhập lại
        n là không => in tạm biệt và kết thúc.
    
'''
while True:
    print("===========================================")
    print("  KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI  ")
    print("===========================================")
    print("[Nhập thông tin nhân viên]")
    
    # check id không rỗng không rác
    while True:
        user_id = input("Enter Employee ID: ")
        if user_id.strip() != "":
            break
        else:
            print("[!] Lỗi: Mã nhân viên không được để trống. Vui lòng nhập lại!")
    # check name không rỗng không rác
    while True:
        name = input("Enter Full Name: ")
        if name.strip() != "":
            break
        else:
            print("[!] Lỗi: Tên nhân viên không được để trống. Vui lòng nhập lại!") 
    # check lương không âm  
    while True:
        salary = float(input("Enter current Salary in VND (number > 0): "))
        if salary > 0:
            break
        else:
            print("[!] Lỗi: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
    # check điểm 1.0 đến 5.0
    while True:
        score = float(input("Enter Performance Score (1.0 to 5.0): "))
        if (score >= 1.0 and score <= 5.0):
            break
        else:
            print("[!] Lỗi: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0. Vui lòng nhập lại!")
    # check năm kinh nghiệm lớn hơn 0
    while True:
        experience = int(input("Enter Year of Experience (Integer >= 0): "))
        if experience >= 0:
            break
        else:
            print("[!] Lỗi: năm kinh nghiệm không thể là số âm. Vui lòng nhập lại!")
    

    print("===========================================")
    print("            E-PROFILE CẬP NHẬT             ")
    print("===========================================")

    print(f"ID: {user_id}")
    print(f"Name: {name}")
    print(f"Salary: {salary}")
    print(f"KPI Score: {score}")
    print(f"Experience: {experience}")

    print("===========================================")
    print("              IT SYSTEM LOG                ")
    print("===========================================")

    print("employee_id           |", type(user_id))
    print("employee_name         |", type(name))
    print("current_salary        |", type(salary))
    print("performance_score     |", type(score))
    print("experience_years      |", type(experience))

    n = input("Do you want to enter another employee? (y/n):" ).lower()
    if n.strip() != "y":
        print("Đang tắt Kiosk... Tạm biệt")
        break