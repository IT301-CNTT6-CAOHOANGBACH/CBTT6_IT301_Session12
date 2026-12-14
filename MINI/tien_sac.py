import math


def tien_sac(kwh, gia_10=3500, gia_20=4000, gia_conlai=4500):
    if isinstance(kwh, bool) or not isinstance(kwh, (int, float)):
        raise ValueError("số kWh không hợp lệ")
    if not math.isfinite(kwh):
        raise ValueError("số kWh không hợp lệ")
    if kwh < 0:
        raise ValueError("số kWh không hợp lệ")

    def tinh(so_kwh):
        if so_kwh <= 10:
            return so_kwh * gia_10
        if so_kwh <= 30:
            return tinh(10) + (so_kwh - 10) * gia_20
        return tinh(30) + (so_kwh - 30) * gia_conlai

    return tinh(kwh)
