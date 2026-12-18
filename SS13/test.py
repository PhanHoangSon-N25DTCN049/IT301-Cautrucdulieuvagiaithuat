

danh_ba = [
    {"ho_ten": "Đào Trần Công Anh", "so_dien_thoai": "012"},
    {"ho_ten": "Phúc Nguyên", "so_dien_thoai": "234"},
    {"ho_ten": "Lê Thị C", "so_dien_thoai": "456"},
    {"ho_ten": "Nguyễn Văn D", "so_dien_thoai": "567"}
]

sdt = input("Nhập số điện thoại: ")

def tim_danh_ba(sdt):
    for i in danh_ba:
        if i["so_dien_thoai"] == str(sdt):
            return str(i["ho_ten"] + " Đang gọi cho bạn")
    
    return "Không có trong danh bạ"
    
print(tim_danh_ba(sdt))

