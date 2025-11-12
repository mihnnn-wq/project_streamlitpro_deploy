import streamlit as st

st.set_page_config(layout="wide")
if "du_lieu" not in st.session_state:
    st.session_state.du_lieu = []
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

st.title(" THÊM MẶT HÀNG MỚI")
st.divider()
with st.expander("Thêm mặt hàng mới", expanded=True):
    
    with st.form("form_them_san_pham"):
        col_sp = st.columns(1)
        
        with col_sp[0]:
            ten_san_pham = st.text_input(
                "Tên sản phẩm ",
            )
            
            so_luong_ban = st.number_input(
                "Số lượng bán",
                min_value=0,
                value=0,
                step=1
            )
            
            
            danh_muc = st.selectbox(
                "Danh mục *",
                options=["", "Quần áo", "Giày dép", "Điện tử"],
            )
            gia_ban = st.text_input(
                "Giá bán ",
                placeholder="VD: 250,000 VND"
            )
            
            tinh_trang = st.selectbox(
                "Tình trạng",
                options=["Còn hàng", "Sắp hết hàng", "Hết hàng"]
            )
        submit_button = st.form_submit_button(
            "Thêm mặt hàng",
            use_container_width=True
        )
        
    if submit_button:
        errors = []
        if not ten_san_pham or ten_san_pham.strip() == "":
            errors.append("Tên sản phẩm không được để trống")
        if not gia_ban or gia_ban.strip() == "":
            errors.append("Giá bán không được để trống")
        
        if errors:
            for error in errors:
                st.warning(f" {error}")
        else:
                san_pham_moi = {
                    "Tên sản phẩm": ten_san_pham,
                    "Số lượng bán": so_luong_ban,
                    "Danh mục": danh_muc,
                    "Giá bán": gia_ban,
                    "Tình trạng": tinh_trang
                }
        st.session_state.du_lieu.append(san_pham_moi)
        st.success("Đã thêm thành công!")

st.divider()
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
        sp for sp in st.session_state.du_lieu
        if tu_khoa in sp["Tên sản phẩm"].lower() or tu_khoa in sp["Danh mục"].lower()
    ]
else:
    san_pham_loc = st.session_state.du_lieu

if san_pham_loc:
    st.write(f"Hiển thị {len(san_pham_loc)} / {len(st.session_state.du_lieu)} sản phẩm")
    st.table(san_pham_loc)
