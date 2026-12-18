import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

#1. Cấu hình trang Web App
st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="📚", layout="wide")

#2. Tạo dữ liệu 10 sinh viên (dữ liệu mẫu)
data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha", "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8.0, 9.0, 7.5, 9.5, 8.0, 6.5, 9.0, 7.0, 8.5, 9.5],
    "Giua_ky":    [7.5, 8.0, 7.0, 8.5, 7.0, 6.0, 8.5, 7.5, 8.0, 9.0],
    "Cuoi_ky":    [8.0, 8.5, 6.5, 9.0, 7.5, 6.5, 9.0, 7.0, 8.0, 9.5],
}

df = pd.DataFrame(data)

#3. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

#4. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

#5. Tiêu đề và bảng điểm
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.caption("Ứng dụng minh họa sử dụng Python, Pandas, Matplotlib và Streamlit.")
st.subheader("Bảng điểm của 10 sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

#6. Thống kê điểm của lớp
diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
c2.metric("Điểm cao nhất", f'{sv_max["Tong_ket"]:.2f}', sv_max["Ho_ten"])
c3.metric("Điểm thấp nhất", f'{sv_min["Tong_ket"]:.2f}', sv_min["Ho_ten"])
c4.metric("Số sinh viên đạt", f"{so_sv_dat}/{len(df)}")

#7. Chọn sinh viên và xem điểm chi tiết
st.subheader("Tra cứu điểm theo sinh viên")
ten_sv = st.selectbox("Chọn một sinh viên:", df["Ho_ten"].tolist())
sv = df.loc[df["Ho_ten"] == ten_sv].iloc[0]

d1, d2, d3, d4, d5 = st.columns(5)
d1.metric("Chuyên cần", f'{sv["Chuyen_can"]:.1f}')
d2.metric("Giữa kỳ", f'{sv["Giua_ky"]:.1f}')
d3.metric("Cuối kỳ", f'{sv["Cuoi_ky"]:.1f}')
d4.metric("Tổng kết", f'{sv["Tong_ket"]:.2f}')
d5.metric("Xếp loại", sv["Xep_loai"])

#8. Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 4.8))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.4)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

#9. Thông tin người tạo ứng dụng (điền MSSV thật trước khi triển khai)
st.markdown("---")
st.caption("Người tạo ứng dụng: Trần Thị Hoài Giang | MSSV: 049308010234")
