#1. Tạo frame
import pandas as pd
import matplotlib.pyplot as plt
tieude = ["Họ và tên:", "Điểm chuyên cần:", "Điểm giữa kì:", "Điểm cuối kì:"]
nguoi1 = ["Vy", 7, 8, 10]
nguoi2 = ["Nhi", 9, 8, 7]
nguoi3 = ["Ngân", 8, 6.5, 8]
nguoi4 = ["Ngọc", 6, 9, 7.5]
nguoi5 = ["Đạt", 3.8, 6, 5.6]
nguoi6 = ["Duy", 10, 8, 9]
nguoi7 = ["Nguyên", 10, 10, 9]
nguoi8 = ["Anh", 7, 6.5, 7.5]
nguoi9 = ["Hiếu", 4.5, 6.5, 5]
nguoi10 = ["Huy", 10, 8.5, 7]
ds = [nguoi1, nguoi2,  nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]
#2. Tính điểm tổng kết
df = pd.DataFrame(ds, columns=["Họ và tên", "Điểm chuyên cần", "Điểm giữa kì", "Điểm cuối kì"])
df["Tong_ket"]=(df["Điểm chuyên cần"]*0.2 + df["Điểm giữa kì"]*0.3 + df["Điểm cuối kì"]*0.5).round(2)
#3. Xếp loại sinh viên 
def tinh(nguoi):
  dtk = round(nguoi[1]*0.2+nguoi[2]*0.3+nguoi[3]*0.5)
  for i in range(4):
   print(tieude[i], nguoi[i])
  print("Điểm tổng kết: ", dtk)
  if 8.5<= dtk:
    print("Xin chúc mừng bạn, bạn đã đạt được loại Giỏi")
  elif 7<= dtk<8.5:
    print("Bạn đã đạt được loại Khá")
  elif 5<= dtk<7:
    print("Bạn đã đạt loại trung bình")
  else:
    print("Rất tiếc bạn đã đạt lạo yếu")
  print("************")
for item in ds:
  tinh(item)
#4. Thống kê
dtb = round(df["Tong_ket"].mean(),2)
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"]>=5).sum()
print("\n Điểm trung bình lớp:", dtb)
print("Sinh viên cao điểm nhất:", sv_cao_nhat['Họ và tên'], "-", sv_cao_nhat['Tong_ket'])
print("Sinh viên thấp điểm nhất:", sv_thap_nhat['Họ và tên'], "-", sv_thap_nhat['Tong_ket'])
print("Số sinh viên đạt:", so_sv_dat)
#5. Trực quan hóa
import matplotlib.pyplot as plt
plt.figure(figsize=(10,5))
plt.bar(df["Họ và tên"], df["Tong_ket"])
plt.title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
plt.xlabel("Họ tên sinh viên")
plt.ylabel("Điểm tổng kết")
plt.ylim(0,10)
plt.xticks(rotation=45)
plt.show()