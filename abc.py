def tinh_tong_diem(danh_sach_diem):
    tong = 0
    for diem in danh_sach_diem:
        tong += diem

    return tong + 3

danh_sach_hoc_sinh = [
    {
        "ten": "An",
        "diem_tb": 5,
        "danh_sach_diem": [5, 6, 4],
        "hanh_kiem": "Kha"
    },
    {
        "ten": "Binh",
        "diem_tb": 6,
        "danh_sach_diem": [5, 6, 7],
        "hanh_kiem": "Tot"
    },
    {
        "ten": "Long",
        "diem_tb": 3,
        "danh_sach_diem": [3, 6, 0],
        "hanh_kiem": "Tot"
    }
]

for hoc_sinh in danh_sach_hoc_sinh:
    tong_diem = tinh_tong_diem(hoc_sinh["danh_sach_diem"])
    print(hoc_sinh["ten"], tong_diem)


for hoc_sinh in danh_sach_hoc_sinh:
    tong_diem = tinh_tong_diem(hoc_sinh["danh_sach_diem"])

    print(hoc_sinh["ten"], tong_diem)


for i in range(len(danh_sach_hoc_sinh)):
    tong_diem = tinh_tong_diem(danh_sach_hoc_sinh[i]["danh_sach_diem"])

    print(danh_sach_hoc_sinh[i]["ten"], tong_diem)

def tong_2_so(a, b):
    return a + b

tong_2_so(5, 7)
tong_2_so(6, 7)