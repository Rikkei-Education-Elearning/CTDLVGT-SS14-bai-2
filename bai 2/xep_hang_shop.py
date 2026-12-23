import re


def normalize(code):
    return code.strip().upper() if isinstance(code, str) else ""


def is_valid_code(code):
    return re.fullmatch(r"SL\d{3}", code) is not None


class ShopRanking:
    def __init__(self):
        self.shops = []  # Danh sách (code, rating), luôn theo thứ hạng.
        self.by_code = {}  # Tra cứu shop tồn tại trong O(1) trung bình.

    @staticmethod
    def _before(a, b):
        return a[1] > b[1] or (a[1] == b[1] and a[0] < b[0])

    @staticmethod
    def _valid_rating(rating):
        return isinstance(rating, (int, float)) and not isinstance(rating, bool) and 0 <= rating <= 5

    def _insert(self, shop):
        self.shops.append(shop)
        i = len(self.shops) - 2
        while i >= 0 and self._before(shop, self.shops[i]):
            self.shops[i + 1] = self.shops[i]
            i -= 1
        self.shops[i + 1] = shop

    def add(self, code, rating):
        code = normalize(code)
        if not is_valid_code(code):
            print(f"Mã không hợp lệ: {code}")
            return False
        if not self._valid_rating(rating):
            print(f"Điểm không hợp lệ: {rating}")
            return False
        if code in self.by_code:
            print(f"Shop đã có: {code}")
            return False
        shop = (code, rating)
        self.by_code[code] = rating
        self._insert(shop)
        print(f"Đã thêm {code}: {rating} sao")
        return True

    def update(self, code, rating):
        code = normalize(code)
        if not self._valid_rating(rating):
            print(f"Điểm không hợp lệ: {rating}")
            return False
        if code not in self.by_code:
            print(f"Không có shop {code}")
            return False
        old_rating = self.by_code[code]
        # Xóa vị trí cũ rồi chèn lại, tránh để cùng một shop xuất hiện hai lần.
        for i, shop in enumerate(self.shops):
            if shop[0] == code:
                del self.shops[i]
                break
        self.by_code[code] = rating
        self._insert((code, rating))
        print(f"Đã cập nhật {code}: {old_rating} -> {rating} sao")
        return True

    def top(self, k):
        if k <= 0:
            return []
        return [f"{i}. {code} {rating} sao" for i, (code, rating) in enumerate(self.shops[:k], 1)]

    def rank_of(self, code):
        code = normalize(code)
        for i, (shop_code, _) in enumerate(self.shops, 1):
            if shop_code == code:
                return f"{code} đứng thứ {i}/{len(self.shops)}"
        return f"Không có shop {code}"


if __name__ == "__main__":
    ranking = ShopRanking()
    ranking.add("SL101", 4.6)
    ranking.add("SL102", 4.9)
    ranking.add("SL103", 4.6)
    ranking.add("SL1A4", 4.2)
    ranking.add("SL104", 5.3)
    ranking.add("SL101", 4.8)
    ranking.add("SL105", 3.8)
    print("\n".join(ranking.top(3)))
    ranking.update("SL105", 4.95)
    ranking.update("SL999", 4.0)
    print(f"{ranking.rank_of('SL103')} | {ranking.rank_of('SL105')}")
    print(ranking.top(0), len(ranking.shops))
