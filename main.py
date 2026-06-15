# Hệ thống Thẻ thành viên Rikkei Coffee
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        # khắc phục lỗ hổng 1
        self.__points = points 

        self.points = points
    
    # đóng gói kiểm duyệt dl
    @property
    def points(self) -> int:
        return self.__points
    
    @points.setter
    def points(self, new_points: int) -> None:
        if isinstance(new_points, int) and new_points >= 0:
            self.__points = new_points
        else:
            print(f"Dữ liệu điểm nhập vào không hợp lệ")
    
    def add_points(self, amount: int) -> None:
        if isinstance(amount, int) and amount > 0:
            self.points = self.__points + amount
        else:
            print("Số điểm cộng thêm phải là số nguyên lớn hơn 0")

    # khắc phục lỗ hổng 2
    @staticmethod
    def is_eligible_for_voucher(self, bill_amount):
        if not isinstance(bill_amount, (int, float)) or bill_amount < 0:
            print("Số tiền hóa đơn không hợp lệ")
            return False
        return bill_amount >= 200000

# --- KỊCH BẢN THAO TÁC LỖI CỦA THU NGÂN ---

card1 = MemberCard("Le Van C", 100)

# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi
card1.points = -50 
# card1.points = "một trăm" (Sẽ gây crash hệ thống nếu chạy)

# 2. Thu ngân muốn kiểm tra nhanh một hóa đơn 250k có được tặng voucher không
# Phải gọi qua object card1 (rất vô lý vì hóa đơn này của một khách vãng lai)
result = card1.is_eligible_for_voucher(250000) 

# Nếu thu ngân cố tình gọi trực tiếp từ Class sẽ bị lỗi TypeError:
# MemberCard.is_eligible_for_voucher(250000) 

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")