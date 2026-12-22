# 1. IMPORT THƯ VIỆN
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 2. CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    layout="wide"
)

# 3. TẠO DỮ LIỆU SINH VIÊN
data = {
    "Ho_ten": [
        "Nguyễn Văn An",
        "Trần Thanh Bình",
        "Ngô Huỳnh Chi",
        "Nguyễn Đức Trung",
        "Cao Hồ Khánh Vy",
        "Phạm Thanh Nhàn",
        "Nguyễn Đức Phúc",
        "Huỳnh Vân Trang",
        "Ngô Thị Hồng Trân",
        "Huỳnh Ngọc Yến Lan"
    ],
    "Chuyen_can": [9, 8, 10, 7, 8, 9, 6, 10, 9, 10],
    "Giua_ky": [8, 7, 9, 8, 7, 6, 8, 9, 7, 9],
    "Cuoi_ky": [9, 8, 8, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 4. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)

# 5. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Đánh số thứ tự từ 1 đến 10
df.index = range(1, len(df) + 1)

# 6. TIÊU ĐỀ WEBSITE
st.title(" QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng quản lý và thống kê kết quả học tập")

# 7. HIỂN THỊ BẢNG ĐIỂM
st.subheader("Bảng điểm 10 sinh viên")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# 8. THỐNG KÊ KẾT QUẢ
st.subheader("Thống kê kết quả")

diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

cot1, cot2, cot3, cot4 = st.columns(4)

cot1.metric("Điểm trung bình", round(diem_tb, 2))
cot2.metric("Điểm cao nhất", sv_cao_nhat["Tong_ket"])
cot3.metric("Điểm thấp nhất", sv_thap_nhat["Tong_ket"])
cot4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write("**Sinh viên cao nhất:**", sv_cao_nhat["Ho_ten"])
st.write("**Sinh viên thấp nhất:**", sv_thap_nhat["Ho_ten"])

# 9. CHỌN SINH VIÊN ĐỂ XEM CHI TIẾT
st.subheader(" Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("**Họ tên:**", sv["Ho_ten"])

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Chuyên cần", sv["Chuyen_can"])
c2.metric("Giữa kỳ", sv["Giua_ky"])
c3.metric("Cuối kỳ", sv["Cuoi_ky"])
c4.metric("Tổng kết", sv["Tong_ket"])
c5.metric("Xếp loại", sv["Xep_loai"])

# 10. VẼ BIỂU ĐỒ CỘT
st.subheader(" Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 5))

ax.bar(df["Ho_ten"], df["Tong_ket"])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

st.pyplot(fig)

# 11. THÔNG TIN NGƯỜI TẠO
st.divider()
st.caption("Người thực hiện: Cao Hồ Khánh Vy")
st.caption("MSSV:082308001842")

