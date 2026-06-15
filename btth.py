from rich.table import Table
from rich.prompt import Prompt
from rich.console import Console

console = Console()

class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    # PROPERTY
    @property
    def price (self):
        return self.__price
    
    @price.setter
    def price(self, value):
        self.__price = self.validate_price(value)

    # INSTANCE METHOD
    def toggle_available(self):
        self.is_available = not self.is_available

    @staticmethod
    def validate_price(value):
        if value <= 0:
            raise ValueError("Giá phải > 0")
        return value
    
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def find_item(item_id):
    return next((item for item in menu if item.code == item_id), None)

def view_menu():
    table = Table(title="DANH SÁCH ĐỒ UỐNG")
    columns = ["Mã món", "Tên món", "Giá bán", "Trạng thái" ]

    for col in columns:
        table.add_column(col)

    for item in menu:
        status = "ĐANG BÁN" if item.is_available == True else "NGỪNG BÁN"

        table.add_row(item.code , item.name, str(item.price), status)

    console.print(table)

def add_drink():
    while True:
        id = Prompt.ask("Nhập mã món")
        if not id:
            console.print("[red]ID không được trống![/red]")
            continue

        item = find_item(id)

        if item:
            console.print("[red]Mã món đã tồn tại trong hệ thống![/red]")
            return
        
        break
        
    name = Prompt.ask("Nhập tên món")
    while True:
        try:
            price = int(Prompt.ask("Nhập giá bán"))
            price = Drink.validate_price(price)
            break
        except ValueError as e:
            console.print(f"[red]{e}[/red]")

    menu.append(Drink[id,name,price])
    console.print("[green]Thêm món thành công![/green]")

    

def update_status():
    while True:
        id = Prompt.ask("Nhập mã món")
        if not id:
            console.print("[red]ID không được trống![/red]")
            continue

        item = find_item(id)

        if not item:
            console.print("[red]Không tìm thấy thông tin món trong hệ thống![/red]")
            return
        
        break

    item.toggle_available()
    status = "NGỪNG BÁN" if not item.is_available else "ĐANG BÁN"
    console.print(f"""
Đã cập nhật trạng thái món {item.name}.
Trạng thái hiện tại: {status}
""")

def exit_app():
    console.print("[red]Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee![/red]")
    return

def main():
    menu = """
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===
1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình
==============================================
"""
    action = {
        "1": view_menu,
        "2": add_drink,
        "3": update_status,
        "4": exit_app
    }
    while True:
        console.print(menu)

        choice = Prompt.ask("Chọn chức năng (1-4)", choices= ["1", "2", "3", "4"], show_choices=False)

        action[choice]()

if __name__ == "__main__":
    main()
