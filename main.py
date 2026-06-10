# 1. Xem danh sách đơn hàng
def view_orders(order_list):
    if not order_list:
        print("Chưa có đơn hàng nào trong hệ thống.")
        return
    print("\nDANH SÁCH ĐƠN HÀNG HIỆN CÓ:")
    print("-" * 80)
    print(f"{'Mã đơn':<10} | {'Tên đại lý':<20} | {'Tổng tiền':>16} | {'Trạng thái':<15} | {'Ngày tạo'}")
    print("-" * 80)
    for order in order_list:
        status = "Đã thanh toán" if order["is_paid"] else "Chưa thanh toán"
        print(f"{order['order_id']:<10} | {order['agent_name']:<20} | {order['total_amount']:>12,.0f} VND | {status:<15} | {order['created_date']}")
    print("-" * 80)

# 2. Tạo mới đơn hàng
def create_order(order_list):
    order_id = f"ORD{len(order_list) + 1:03d}"
    agent_name = input("Nhập tên đại lý: ")
    total_amount = float(input("Nhập tổng tiền đơn hàng (VND): "))
    created_date = input("Nhập ngày tạo (vd: 10/06/2026 19:30): ")
    order = {
        "order_id": order_id,
        "agent_name": agent_name,
        "total_amount": total_amount,
        "is_paid": False,
        "created_date": created_date
    }
    order_list.append(order)
    print(f"Đã tạo đơn hàng mới: {order_id}")

# 3. Cập nhật trạng thái thanh toán
def update_payment_status(order_list):
    order_id = input("Nhập mã đơn cần cập nhật: ")
    for order in order_list:
        if order["order_id"] == order_id:
            order["is_paid"] = True
            print(f"Đơn hàng {order_id} đã được cập nhật trạng thái thanh toán.")
            return
    print("Không tìm thấy đơn hàng với mã đã nhập.")

# 4. Tính tổng doanh thu & chiết khấu
def calculate_revenue_and_discount(order_list):
    if not order_list:
        print("Không có dữ liệu để tính toán.")
        return
    total_revenue = sum(order["total_amount"] for order in order_list)
    discount = total_revenue * 0.1  # giả sử chiết khấu 10%
    print(f"\nTổng doanh thu: {total_revenue:,.0f} VND")
    print(f"Chiết khấu (10%): {discount:,.0f} VND")


def main():
    order_list = [
        {
            "order_id": "ORD001",
            "agent_name": "Đại lý Minh Tâm",
            "total_amount": 1500000,
            "is_paid": True,
            "created_date": "01/06/2026 09:30"
        },
        {
            "order_id": "ORD002",
            "agent_name": "Đại lý Phương Nam",
            "total_amount": 2750000,
            "is_paid": False,
            "created_date": "02/06/2026 14:15"
        },
        {
            "order_id": "ORD003",
            "agent_name": "Đại lý Hòa Bình",
            "total_amount": 3200000,
            "is_paid": True,
            "created_date": "05/06/2026 10:45"
        },
        {
            "order_id": "ORD004",
            "agent_name": "Đại lý Thành Công",
            "total_amount": 2100000,
            "is_paid": False,
            "created_date": "07/06/2026 16:20"
        }
    ]


    while True:
        print("\n=== QUẢN LÝ ĐƠN HÀNG - AGENT ORDER ===")
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        choice = input("Mời chọn chức năng (1-5): ")

        match choice:
            case "1":
                view_orders(order_list)
            case "2":
                create_order(order_list)
            case "3":
                update_payment_status(order_list)
            case "4":
                calculate_revenue_and_discount(order_list)
            case "5":
                print("Thoát chương trình. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại.")

main()