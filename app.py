PHI_DONG_GOI = 8000
 
mon = [ 
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10}, 
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5}, 
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20}, 
] 
 
gio_hang = {}  # mã món -> số lượng trong giỏ 
 
 
def tim_mon(ma_mon):
    for m in mon:
        if m["ma"] == ma_mon:
            return m
    return None


def them_vao_gio(ma_mon, so_luong):
    m = tim_mon(ma_mon)
    if m is None:
        return False
    tong = gio_hang.get(ma_mon, 0) + so_luong
    if tong > m["con_lai"]:
        return False
    gio_hang[ma_mon] = tong
    return True
    

 

def xem_gio_hang(): 
    
    if not gio_hang:
        print("Giỏ hàng đang trống")
        return 0
    tong_tien = 0
    # ... phần còn lại giữ nguyên
    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        m = tim_mon(ma_mon)
        thanh_tien = m["gia"] * so_luong
        print(f"{m['ten']} x {so_luong} = {thanh_tien}")
        tong_tien += thanh_tien
    return tong_tien
 
 
def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1
    phai_tra = xem_gio_hang() + PHI_DONG_GOI
    if tien_khach_dua < phai_tra:
        return -1
    for ma_mon, so_luong in gio_hang.items():
        tim_mon(ma_mon)["con_lai"] -= so_luong
    gio_hang.clear()
    return tien_khach_dua - phai_tra
 
 
if __name__ == "__main__": 
    print("Đặt món căng tin")