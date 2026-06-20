from tabulate import tabulate


class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount

        self.total_revenue = 0
        self.revenue_type = ""

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = (self.price * self.quantity_sold) - self.discount
        self.total_revenue = revenue if revenue > 0 else 0

    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif 5000000 <= self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif 20000000 <= self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"


def input_string(msg: str):
    while True:
        val = input(msg).strip()
        if not val:
            print("Lỗi: Không được để trống")
            continue
        return val


def input_float(msg: str):
    while True:
        try:
            val = float(input(msg))
            if val >= 0:
                return val
            print("Lỗi: Giá trị phải lớn hơn hoặc bằng 0")
        except ValueError:
            print("Lỗi: Dữ liệu không hợp lệ")


def input_int(prompt: str):
    while True:
        try:
            val = int(input(prompt))
            if 0 <= val <= 10000:
                return val
            print("Lỗi: Số lượng phải từ 0 đến 10000.")
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")


def display_menu():
    print("\n" + "=" * 16 + " MENU " + "=" * 16)
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thống kê doanh thu")
    print("7. Thoát")
    print("=" * 38)


class ProductManager:
    def __init__(self):
        self.products = []
        self._load_mock_data()

    def _load_mock_data(self):
        self.products.append(Product("SP001", "Laptop Dell", 15000000, 3, 2000000))
        self.products.append(Product("SP002", "Chuột Logitech", 350000, 20, 500000))
        self.products.append(Product("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000))
        self.products.append(Product("SP004", "Màn hình Samsung", 4500000, 5, 0))
        self.products.append(Product("SP005", "Tai nghe Sony", 2500000, 1, 0))

    def _get_product_id(self, product_id: str):
        return next(
            (product for product in self.products if product_id == product.id), None
        )

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm hiện đang trống")
            return

        data = [
            [
                p.id,
                p.name,
                f"{p.price:,.0f}",
                p.quantity_sold,
                f"{p.discount:,.0f}",
                f"{p.total_revenue:,.0f}",
                p.revenue_type,
            ]
            for p in self.products
        ]

        table = tabulate(
            data,
            headers=[
                "Mã SP",
                "Tên sản phẩm",
                "Giá bán",
                "SL bán",
                "Giảm giá",
                "Doanh thu",
                "Phân loại",
            ],
            tablefmt="grid",
        )

        print(table)

    def add_product(self):
        print("\n=== THÊM SẢN PHẨM MỚI ===")

        while True:
            p_id = input_string("Nhập ID sản phẩm: ").strip().upper()

            if self._get_product_id(p_id):
                print("Mã sản phẩm đã tồn tại yêu cầu nhập mã khác")
            else:
                break

        p_name = input_string("Nhập tên sản phẩm: ")
        p_price = input_float("Nhập giá bán: ")
        p_qty = input_int("Nhập số lượng đã bán (0 - 10000): ")
        p_discount = input_float("Nhập giảm giá: ")

        new_product = Product(p_id, p_name, p_price, p_qty, p_discount)
        self.products.append(new_product)
        print("Thêm sản phẩm thành công!")

    def update_product(self):
        print("\n=== CẬP NHẬP SẢN PHẨM ===")
        p_id = input_string("Nhập id của sản phẩm: ").strip().upper()

        product = self._get_product_id(p_id)

        if not product:
            print("Không tìm thấy sản phẩm")
            return

        product.price = input_float("Nhập giá bán mới: ")
        product.quantity_sold = input_int("Nhập số lượng đã bán mới (0 - 10000): ")
        product.discount = input_float("Nhập giảm giá mới: ")
        product.calculate_revenue()
        product.classify_revenue()
        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        print("\n=== XÓA SẢN PHẨM ===")
        p_id = input_string("Nhập id sản phẩm: ").strip().upper()

        product = self._get_product_id(p_id)

        if not product:
            print("Không tìm thấy sản phẩm")
            return

        confirm = (
            input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip().lower()
        )
        if confirm == "y":
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")
        elif confirm == "n":
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_product(self):
        print("\n=== TÌM KIẾM SẢN PHẨM ===")
        key_word = input_string("Nhập từ khóa tìm kiếm: ").strip().lower()

        results = [
            product for product in self.products if key_word in product.name.lower()
        ]

        if not results:
            print("Không có sản phẩm nào")
            return

        print("\n--- KẾT QUẢ TÌM KIẾM ---")
        for p in results:
            print(f"- {p.id}: {p.name} (Doanh thu: {p.total_revenue:,.0f} VND)")

    def statistics(self):
        if not self.products:
            print("\nChưa có dữ liệu để thống kê!")
            return

        stats = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}

        for p in self.products:
            if p.revenue_type in stats:
                stats[p.revenue_type] += 1

        print("\n--- THỐNG KÊ DOANH THU ---")
        print("Tổng số sản phẩm bán Thấp:", stats["Thấp"])
        print("Tổng số sản phẩm bán Trung bình:", stats["Trung bình"])
        print("Tổng số sản phẩm bán Khá:", stats["Khá"])
        print("Tổng số sản phẩm bán Cao:", stats["Cao"])

    def run(self):
        """Hàm điều khiển toàn bộ luồng chạy của chương trình"""
        while True:
            display_menu()
            choice = input("Nhập lựa chọn của bạn: ").strip()

            match choice:
                case "1":
                    self.show_all()
                case "2":
                    self.add_product()
                case "3":
                    self.update_product()
                case "4":
                    self.delete_product()
                case "5":
                    self.search_product()
                case "6":
                    self.statistics()
                case "7":
                    print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 7!")


def main():
    manager = ProductManager()
    manager.run()


if __name__ == "__main__":
    main()
