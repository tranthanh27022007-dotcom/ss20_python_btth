import logging

# ==========================
# CẤU HÌNH LOGGING
# ==========================
logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==========================
# DỮ LIỆU MẪU
# ==========================
ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]


def calculate_total_revenue(ticket_list):
    """
    Tính tổng doanh thu từ các vé Booked.
    """

    total_revenue = 0.0

    for ticket in ticket_list:
        if ticket["status"] == "Booked":
            total_revenue += ticket["price"]

    return total_revenue

