from abc import ABC, abstractmethod
from dataclasses import dataclass

# Model Sederhana
@dataclass
class Order:
    customer_name: str
    total_price: float
    status: str = "Open"

# === KODE BURUK (SEBELUM REFACTOR) ===
class OrderManager: # Melanggar SRP, OCP, DIP
    def process_checkout(self, order: Order, payment_method: str):
        print(f"Memulai checkout untuk {order.customer_name}...")

        # LOGIKA PEMBAYARAN (Pelanggaran OCP/DIP)
        if payment_method == "credit_card":
            # Hardcoded implementasi pembayaran di sini
            print("Processing Credit Card...")
            payment_success = True
        elif payment_method == "bank_transfer":
            # Hardcoded implementasi pembayaran di sini
            print("Processing Bank Transfer...")
            payment_success = True
        else:
            print("Metode tidak valid.")
            payment_success = False
            return False

        # LOGIKA NOTIFIKASI (Pelanggaran SRP)
        if payment_success:
            self.send_notification(order)
            order.status = "Paid"
            return True

    def send_notification(self, order: Order):
        # Logika pengiriman notifikasi di sini
        print(f"Mengirim notifikasi ke {order.customer_name}...")