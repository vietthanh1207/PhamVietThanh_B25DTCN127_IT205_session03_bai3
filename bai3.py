for i in range (1,4):
    id = input ("mã nhân viên: ")
    name = input ("Họ và tên nhân viên: ")
    phong_ban = input ("Phòng ban công tác: ")

    if id == "" or name == "":
        print ("[CẢNH BÁO] Dữ liệu tên hoạc mã không hợp lệ! Hủy bỏ tạo hồ sơ nhân viên này")
    elif id == " " or name == " ":
        print ("[CẢNH BÁO] Dữ liệu tên hoạc mã không hợp lệ! Hủy bỏ tạo hồ sơ nhân viên này")
    else:
        print ("nhân viên         : ",i)
        print ("mã nhân viên      : ",id)
        print ("Họ và tên         : ",name)
        print ("Phòng ban công tác: ",phong_ban)
print("\nChương trình đã kết thúc! Xin cảm ơn")
 