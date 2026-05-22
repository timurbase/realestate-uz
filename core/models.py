from django.db import models


class Region(models.Model):
    """O'zbekiston viloyatlari"""
    name = models.CharField(max_length=100, verbose_name="Viloyat nomi")
    slug = models.SlugField(max_length=100, unique=True)
    latitude = models.FloatField(default=0, verbose_name="Kenglik")
    longitude = models.FloatField(default=0, verbose_name="Uzunlik")
    avg_price_sqm = models.DecimalField(max_digits=15, decimal_places=2, default=0, verbose_name="O'rtacha 1 m² narxi (so'm)")
    growth_rate = models.FloatField(default=0, verbose_name="Yillik o'sish tezligi (%)")
    demand_index = models.FloatField(default=50, verbose_name="Talab indeksi (0-100)")
    supply_index = models.FloatField(default=50, verbose_name="Taklif indeksi (0-100)")
    description = models.TextField(blank=True, verbose_name="Tavsif")

    class Meta:
        verbose_name = "Viloyat"
        verbose_name_plural = "Viloyatlar"
        ordering = ['name']

    def __str__(self):
        return self.name


class District(models.Model):
    """Tumanlar va shaharlar"""
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='districts', verbose_name="Viloyat")
    name = models.CharField(max_length=100, verbose_name="Tuman/Shahar nomi")
    slug = models.SlugField(max_length=100)
    avg_price_sqm = models.DecimalField(max_digits=15, decimal_places=2, default=0, verbose_name="O'rtacha 1 m² narxi")

    class Meta:
        verbose_name = "Tuman"
        verbose_name_plural = "Tumanlar"
        ordering = ['name']
        unique_together = ['region', 'slug']

    def __str__(self):
        return f"{self.name} ({self.region.name})"


class PropertyType(models.Model):
    """Ko'chmas mulk turlari"""
    name = models.CharField(max_length=50, verbose_name="Mulk turi")
    slug = models.SlugField(max_length=50, unique=True)
    icon = models.CharField(max_length=50, default='bi-house', verbose_name="Bootstrap icon")

    class Meta:
        verbose_name = "Mulk turi"
        verbose_name_plural = "Mulk turlari"

    def __str__(self):
        return self.name


class PriceData(models.Model):
    """Tarixiy narx ma'lumotlari"""
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='price_data')
    district = models.ForeignKey(District, on_delete=models.CASCADE, null=True, blank=True, related_name='price_data')
    property_type = models.ForeignKey(PropertyType, on_delete=models.CASCADE, related_name='price_data')
    price_sqm = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="1 m² narxi")
    date = models.DateField(verbose_name="Sana")
    demand_index = models.FloatField(default=50, verbose_name="Talab (0-100)")
    supply_index = models.FloatField(default=50, verbose_name="Taklif (0-100)")

    class Meta:
        verbose_name = "Narx ma'lumoti"
        verbose_name_plural = "Narx ma'lumotlari"
        ordering = ['-date']

    def __str__(self):
        return f"{self.region.name} - {self.price_sqm} so'm/{self.date}"


class PredictionResult(models.Model):
    """Saqlangan prognoz natijalari"""
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='predictions')
    district = models.ForeignKey(District, on_delete=models.SET_NULL, null=True, blank=True)
    property_type = models.ForeignKey(PropertyType, on_delete=models.CASCADE)
    area = models.FloatField(verbose_name="Maydon (m²)")
    current_price_sqm = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="Joriy 1 m² narxi")
    demand = models.FloatField(verbose_name="Talab indeksi")
    supply = models.FloatField(verbose_name="Taklif indeksi")
    inflation_rate = models.FloatField(verbose_name="Inflyatsiya (%)")
    currency_impact = models.FloatField(verbose_name="Valyuta ta'siri")
    price_3m = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="3 oy prognoz")
    price_6m = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="6 oy prognoz")
    price_12m = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="12 oy prognoz")
    total_current = models.DecimalField(max_digits=18, decimal_places=2, default=0, verbose_name="Joriy umumiy narx")
    total_3m = models.DecimalField(max_digits=18, decimal_places=2, default=0, verbose_name="3 oy umumiy")
    total_6m = models.DecimalField(max_digits=18, decimal_places=2, default=0, verbose_name="6 oy umumiy")
    total_12m = models.DecimalField(max_digits=18, decimal_places=2, default=0, verbose_name="12 oy umumiy")
    recommendation_seller = models.TextField(verbose_name="Sotuvchi uchun tavsiya")
    recommendation_buyer = models.TextField(verbose_name="Xaridor uchun tavsiya")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Prognoz natijasi"
        verbose_name_plural = "Prognoz natijalari"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.region.name} - {self.created_at.strftime('%Y-%m-%d')}"
