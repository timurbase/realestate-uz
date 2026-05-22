import math
from decimal import Decimal


class PricePredictionEngine:
    """
    Ko'chmas mulk narxi prognoz tizimi.

    Asosiy formula: dP/dt = k(D - S)

    Bu yerda:
    - P(t) — ko'chmas mulk narxi vaqt bo'yicha
    - D — talab indeksi (0-100)
    - S — taklif indeksi (0-100)
    - k — bozor sezgirlik koeffitsiyenti

    Qo'shimcha ta'sirlar:
    - Inflyatsiya: P_inf(t) = P(t) * (1 + r/12)^t
    - Valyuta kursi: P_val(t) = P_inf(t) * (1 + c/1200)^t
    """

    def __init__(self, current_price_sqm, area, demand, supply,
                 inflation_rate, currency_impact, k=0.05):
        """
        Args:
            current_price_sqm: Joriy 1 m² narxi (so'm)
            area: Umumiy maydon (m²)
            demand: Talab indeksi (0-100)
            supply: Taklif indeksi (0-100)
            inflation_rate: Yillik inflyatsiya (foizda, masalan 12.0)
            currency_impact: Valyuta ta'siri (-10 dan +10 gacha)
            k: Bozor sezgirlik koeffitsiyenti (default: 0.05)
        """
        self.current_price_sqm = float(current_price_sqm)
        self.area = float(area)
        self.demand = float(demand)
        self.supply = float(supply)
        self.inflation_rate = float(inflation_rate)
        self.currency_impact = float(currency_impact)
        self.k = k

    def _demand_supply_factor(self):
        """
        Talab-taklif ta'sir koeffitsiyenti.
        dP/dt = k * (D - S)
        Normalizatsiya: (D - S) / 100 → [-1, 1] oralig'ida
        """
        return self.k * (self.demand - self.supply) / 100.0

    def _monthly_inflation_rate(self):
        """Oylik inflyatsiya koeffitsiyenti"""
        return self.inflation_rate / 100.0 / 12.0

    def _monthly_currency_rate(self):
        """Oylik valyuta ta'sir koeffitsiyenti"""
        return self.currency_impact / 100.0 / 12.0

    def predict_price_sqm(self, months):
        """
        Ma'lum oy uchun 1 m² narxini prognoz qilish.

        Hisoblash tartibi:
        1. Talab-taklif asosida narx o'zgarishi
        2. Inflyatsiya ta'siri
        3. Valyuta kursi ta'siri

        Yakuniy formula:
        P(t) = P₀ * (1 + ds_factor)^t * (1 + inf_rate)^t * (1 + cur_rate)^t
        """
        ds_factor = self._demand_supply_factor()
        inf_rate = self._monthly_inflation_rate()
        cur_rate = self._monthly_currency_rate()

        # Compound growth over months
        growth = (1 + ds_factor) ** months
        inflation = (1 + inf_rate) ** months
        currency = (1 + cur_rate) ** months

        predicted = self.current_price_sqm * growth * inflation * currency
        return round(predicted, 2)

    def predict_total(self, months):
        """Umumiy mulk narxi (maydon * 1m² narxi)"""
        return round(self.predict_price_sqm(months) * self.area, 2)

    def get_monthly_predictions(self, up_to_months=12):
        """
        Har oylik prognoz ma'lumotlari (Chart.js uchun).
        Returns list of dicts with month, price_sqm, total_price.
        """
        data = []
        for m in range(0, up_to_months + 1):
            price = self.predict_price_sqm(m)
            data.append({
                'month': m,
                'label': f"{m}-oy" if m > 0 else "Hozir",
                'price_sqm': price,
                'total': round(price * self.area, 2),
            })
        return data

    def get_full_prediction(self):
        """
        To'liq prognoz natijasi.
        """
        price_3m = self.predict_price_sqm(3)
        price_6m = self.predict_price_sqm(6)
        price_12m = self.predict_price_sqm(12)

        total_current = self.current_price_sqm * self.area
        total_3m = price_3m * self.area
        total_6m = price_6m * self.area
        total_12m = price_12m * self.area

        # O'sish foizlari
        change_3m = ((price_3m - self.current_price_sqm) / self.current_price_sqm) * 100
        change_6m = ((price_6m - self.current_price_sqm) / self.current_price_sqm) * 100
        change_12m = ((price_12m - self.current_price_sqm) / self.current_price_sqm) * 100

        monthly_data = self.get_monthly_predictions(12)

        return {
            'current_price_sqm': self.current_price_sqm,
            'area': self.area,
            'total_current': round(total_current, 2),
            'price_3m': price_3m,
            'price_6m': price_6m,
            'price_12m': price_12m,
            'total_3m': round(total_3m, 2),
            'total_6m': round(total_6m, 2),
            'total_12m': round(total_12m, 2),
            'change_3m': round(change_3m, 2),
            'change_6m': round(change_6m, 2),
            'change_12m': round(change_12m, 2),
            'monthly_data': monthly_data,
            'demand': self.demand,
            'supply': self.supply,
            'inflation_rate': self.inflation_rate,
            'currency_impact': self.currency_impact,
            'seller_recommendation': self.get_seller_recommendation(),
            'buyer_recommendation': self.get_buyer_recommendation(),
        }

    def get_seller_recommendation(self):
        """Sotuvchi uchun tavsiya"""
        change_6m = ((self.predict_price_sqm(6) - self.current_price_sqm) / self.current_price_sqm) * 100

        if change_6m > 8:
            return {
                'action': 'KUTISH',
                'color': 'warning',
                'icon': 'bi-hourglass-split',
                'title': '⏳ Kutish tavsiya etiladi',
                'message': f'Narx 6 oy ichida {change_6m:.1f}% ga o\'sishi kutilmoqda. '
                          f'Sotishni keyinroqqa qoldirish ko\'proq foyda keltiradi.',
                'details': [
                    'Bozorda talab yuqori',
                    'Narx o\'sish tendentsiyasi kuchli',
                    f'6 oyda taxminan {change_6m:.1f}% qo\'shimcha foyda',
                ]
            }
        elif change_6m > 3:
            return {
                'action': 'IXTIYORIY',
                'color': 'info',
                'icon': 'bi-info-circle',
                'title': '📊 O\'rtacha o\'sish',
                'message': f'Narx 6 oy ichida {change_6m:.1f}% ga o\'sishi kutilmoqda. '
                          f'Sotish yoki kutish — ikkalasi ham maqbul.',
                'details': [
                    'Bozor barqaror holatda',
                    'Katta o\'zgarish kutilmayapti',
                    'Shaxsiy ehtiyojingizga qarab qaror qiling',
                ]
            }
        else:
            return {
                'action': 'SOTISH',
                'color': 'success',
                'icon': 'bi-check-circle',
                'title': '✅ Hozir sotish yaxshi vaqt!',
                'message': f'Narx 6 oy ichida atigi {change_6m:.1f}% o\'zgarishi kutilmoqda. '
                          f'Hozirgi narxda sotish mantiqiy.',
                'details': [
                    'Narx o\'sishi sekinlashgan',
                    'Bozorda taklif ko\'paymoqda',
                    'Hozirgi narxdan foydalaning',
                ]
            }

    def get_buyer_recommendation(self):
        """Xaridor uchun tavsiya"""
        change_6m = ((self.predict_price_sqm(6) - self.current_price_sqm) / self.current_price_sqm) * 100

        if change_6m > 8:
            return {
                'action': 'OLISH',
                'color': 'success',
                'icon': 'bi-check-circle',
                'title': '✅ Hozir olish yaxshi vaqt!',
                'message': f'Narx 6 oy ichida {change_6m:.1f}% ga o\'sishi kutilmoqda. '
                          f'Hozirgi narxda sotib olish tejamkorroq.',
                'details': [
                    'Narx tezlik bilan o\'smoqda',
                    'Keyinroq qimmatlashishi kutilmoqda',
                    f'Hozir olsangiz {change_6m:.1f}% tejaysiz',
                ]
            }
        elif change_6m > 3:
            return {
                'action': 'IXTIYORIY',
                'color': 'info',
                'icon': 'bi-info-circle',
                'title': '📊 O\'rtacha o\'sish',
                'message': f'Narx 6 oy ichida {change_6m:.1f}% ga o\'sishi kutilmoqda. '
                          f'Olish yoki kutish — ikkalasi ham maqbul.',
                'details': [
                    'Bozor barqaror holatda',
                    'Katta o\'zgarish kutilmayapti',
                    'Shaxsiy ehtiyojingizga qarab qaror qiling',
                ]
            }
        else:
            return {
                'action': 'KUTISH',
                'color': 'warning',
                'icon': 'bi-hourglass-split',
                'title': '⏳ Kutish tavsiya etiladi',
                'message': f'Narx 6 oy ichida atigi {change_6m:.1f}% o\'zgarishi kutilmoqda. '
                          f'Yaqin orada narx tushishi mumkin.',
                'details': [
                    'Narx o\'sishi sekinlashgan',
                    'Bozorda taklif ko\'paymoqda',
                    'Yaxshiroq narx kutish mumkin',
                ]
            }
