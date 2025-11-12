import streamlit as st

st.set_page_config(layout="wide")
st.markdown("""
    <style>
        [data-testid="stSidebarNav"] {
            display: none;
        }
    </style>
""", unsafe_allow_html=True)
st.sidebar.header("Cửa hàng ABC")
st.sidebar.subheader("MENU CHÍNH")
st.sidebar.page_link("app.py", label="Bảng điều khiển")
st.sidebar.page_link("pages/bang_dieu_khien.py", label="Trang chủ")
st.sidebar.page_link("pages/app_product.py", label="Thêm mặt hàng")
st.sidebar.page_link("pages/bao_cao.py", label="Báo cáo bán hàng")
st.sidebar.page_link("pages/nhanvien.py", label="Doanh thu và lợi nhuận")
st.sidebar.page_link("pages/khachhang.py", label="Nhân viên và khách hàng")

st.title("BẢNG ĐIỀU KHIỂN DOANH THU CỬA HÀNG")
st.caption("Theo dõi doanh thu, đơn hàng, khách hàng và sản phẩm bán chạy")
col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container():
        st.markdown("""
            <div style='background-color: #e8f5e9; padding: 15px 20px; 
                        border-radius: 10px; margin-bottom: 15px;'>
                <p style='color: #4caf50; font-size: 16px; font-weight: 600; 
                          margin: 0;'>Doanh thu tháng này</p>
            </div>
        """, unsafe_allow_html=True)
    st.metric(label="Tổng doanh thu tháng này", value="900,000,000 VNĐ", delta="+ 10%")
    st.button("Xem chi tiết doanh thu")
with col2:
    with st.container():
        st.markdown("""
            <div style='background-color: #e3f2fd; padding: 15px 20px; 
                        border-radius: 10px; margin-bottom: 15px;'>
                <p style='color: #2196f3; font-size: 16px; font-weight: 600; 
                          margin: 0;'>Đơn hàng</p>
            </div>
        """, unsafe_allow_html=True)
    st.metric(label="Số đơn hàng", value="1200", delta="+ 5%")
    st.button("Xem chi tiết đơn hàng")
with col3:
    with st.container():
        st.markdown("""
            <div style='background-color: #fff3e0; padding: 15px 20px; 
                        border-radius: 10px; margin-bottom: 15px;'>
                <p style='color: #ff9800; font-size: 16px; font-weight: 600; 
                          margin: 0;'>Khách hàng mới</p>
            </div>
        """, unsafe_allow_html=True)
    st.metric(label="Khách hàng đăng kí mới", value="350", delta="- 1%")
    st.button("Xem chi tiết khách hàng")
with col4:
     with st.container():
        st.markdown("""
            <div style='background-color: #fce4ec; padding: 15px 20px; 
                        border-radius: 10px; margin-bottom: 15px;'>
                <p style='color: #e91e63; font-size: 16px; font-weight: 600; 
                          margin: 0;'>Sản phẩm bán chạy</p>
            </div>
        """, unsafe_allow_html=True)
        st.metric(label="Sản phẩm bán ra", value="1023", delta="0%")
        st.button("Xem sản phẩm chi tiết",)

st.markdown("<hr />", unsafe_allow_html=True)
col_doanh_thu_ngay, col_doanh_thu_thang = st.columns(2)
with col_doanh_thu_ngay:
    st.title("Biểu đồ doanh thu theo ngày")
    doanh_thu_theo_ngay = {
        "March": 55_000_000,
        "Mar 02": 35_000_000,
        "Mon 03": 65_000_000,
        "Tue 04": 62_000_000,
        "Wed 05": 38_000_000,
        "Thu 06": 58_000_000,
        "Fri 07": 25_000_000,
        "Sat 08": 52_000_000,
        "Mar 09": 75_000_000,
        "Mon 10": 55_000_000,
        "Tue 11": 42_000_000,
        "Wed 12": 28_000_000,
        "Thu 13": 48_000_000,
        "Fri 14": 62_000_000,
        "Sat 15": 38_000_000,
    }
    
    st.area_chart(doanh_thu_theo_ngay)

with col_doanh_thu_thang:
    st.title("Doanh thu 6 tháng gần nhất")
    doanh_thu_thang = {
        "Tháng 5": 380,
        "Tháng 6": 425,
        "Tháng 7": 410,
        "Tháng 8": 465,
        "Tháng 9": 490,
        "Tháng 10": 458
    }
    
    st.bar_chart(doanh_thu_thang)
    
st.markdown("<hr />", unsafe_allow_html=True)
st.subheader("TOP 5 SẢN PHẨM BÁN CHẠY")
san_pham = [
    {
        "Tên sản phẩm": "Áo thun nam cổ tròn",
        "Số lượng bán": 3690,
        "Danh mục": "Quần áo",
        "Giá bán": "250,000 VND",
        "Tình trạng": "Còn hàng"
    },
    {
        "Tên sản phẩm": "Giày sneaker nữ trắng",
        "Số lượng bán": 28509,
        "Danh mục": "Giày dép",
        "Giá bán": "650,000 VND",
        "Tình trạng": "Còn hàng"
    },
    {
        "Tên sản phẩm": "Laptop 15 inch",
        "Số lượng bán": 2100,
        "Danh mục": "Điện tử",
        "Giá bán": "4,800,000 VND",
        "Tình trạng": "Còn hàng"
    },
    {
        "Tên sản phẩm": "Tai nghe Bluetooth 5.0",
        "Số lượng bán": 1500,
        "Danh mục": "Điện tử",
        "Giá bán": "850,000 VND",
        "Tình trạng": "Còn hàng"
    },
    {
        "Tên sản phẩm": "Áo sơ mi cao cấp nữ",
        "Số lượng bán": 1830,
        "Danh mục": "Quần áo",
        "Giá bán": "290,000 VND",
        "Tình trạng": "Sắp hết hàng"
    }
]

tim_kiem = st.text_input(
    "Tìm kiếm sản phẩm:"
)


if tim_kiem:
    tu_khoa = tim_kiem.lower()
    san_pham_loc = [
        sp for sp in san_pham 
        if tu_khoa in sp["Tên sản phẩm"].lower() or tu_khoa in sp["Danh mục"].lower()
    ]
else:
    san_pham_loc = san_pham


if san_pham_loc:
    st.table(san_pham_loc)
# Phân cách
st.divider()


