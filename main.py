dieu_khien = True

danh_sach_hoc_sinh = []

while dieu_khien == True:
    hoc_sinh = {}

    hoc_sinh["ten"] = input("Nhap ten hoc sinh: ")
    hoc_sinh["tuoi"] = int(input("Nhap tuoi hoc sinh: "))
    hoc_sinh["lop"] = input("Nhap lop hoc sinh: ")

    dia_chi = {}
    dia_chi["so"] = input("Nhap so nha: ")
    dia_chi["duong"] = input("Nhap ten duong: ")

    hoc_sinh["dia_chi"] = dia_chi

    danh_sach_hoc_sinh.append(hoc_sinh)

    tiep_tuc = input("Ban co tiep tuc nhap nua hay khong (y/n)?: ")

    if tiep_tuc == "n":
        dieu_khien = False

print(danh_sach_hoc_sinh)