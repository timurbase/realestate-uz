from django.test import TestCase
from .prediction import PricePredictionEngine


class PredictionEngineTest(TestCase):
    def setUp(self):
        self.engine = PricePredictionEngine(
            current_price_sqm=5000000,
            area=65,
            demand=70,
            supply=40,
            inflation_rate=12,
            currency_impact=2,
        )

    def test_prediction_increases_with_high_demand(self):
        """Talab yuqori bo'lganda narx o'sishi kerak"""
        price_6m = self.engine.predict_price_sqm(6)
        self.assertGreater(price_6m, 5000000)

    def test_prediction_decreases_with_high_supply(self):
        """Taklif yuqori bo'lganda narx tushishi kerak"""
        engine = PricePredictionEngine(
            current_price_sqm=5000000,
            area=65,
            demand=30,
            supply=80,
            inflation_rate=0,
            currency_impact=0,
        )
        price_6m = engine.predict_price_sqm(6)
        self.assertLess(price_6m, 5000000)

    def test_monthly_predictions_length(self):
        """12 oylik ma'lumot to'g'ri uzunlikda bo'lishi kerak"""
        data = self.engine.get_monthly_predictions(12)
        self.assertEqual(len(data), 13)  # 0 dan 12 gacha

    def test_full_prediction_keys(self):
        """To'liq prognozda barcha kalitlar bo'lishi kerak"""
        result = self.engine.get_full_prediction()
        required_keys = ['price_3m', 'price_6m', 'price_12m',
                        'total_3m', 'total_6m', 'total_12m',
                        'seller_recommendation', 'buyer_recommendation',
                        'monthly_data']
        for key in required_keys:
            self.assertIn(key, result)

    def test_seller_recommendation_type(self):
        """Sotuvchi tavsiyasi dict bo'lishi kerak"""
        rec = self.engine.get_seller_recommendation()
        self.assertIn('action', rec)
        self.assertIn('message', rec)

    def test_buyer_recommendation_type(self):
        """Xaridor tavsiyasi dict bo'lishi kerak"""
        rec = self.engine.get_buyer_recommendation()
        self.assertIn('action', rec)
        self.assertIn('message', rec)
