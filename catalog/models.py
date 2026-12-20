from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


# ==========================================
# 1. КАТЕГОРИИ ТОВАРОВ
# ==========================================

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


# ==========================================
# 2. ОСНОВНАЯ МОДЕЛЬ ТОВАРА
# ==========================================

class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products'
    )

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    stock = models.PositiveIntegerField(default=0)

    image = models.ImageField(
        upload_to='products/',
     blank=True,
     null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['name']


# ==========================================
# 3. ХАРАКТЕРИСТИКИ ВИНИЛОВЫХ ПЛАСТИНОК
# ==========================================

class RecordDetails(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='record_details'
    )

    artist = models.CharField(max_length=150)
    album_title = models.CharField(max_length=200)
    genre = models.CharField(max_length=100, blank=True)
    release_year = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(1900),
            MaxValueValidator(2100)
        ]
    )

    label = models.CharField(max_length=150, blank=True)

    FORMAT_CHOICES = [
        ('LP', 'LP'),
        ('EP', 'EP'),
        ('SINGLE', 'Single'),
    ]

    format = models.CharField(
        max_length=10,
        choices=FORMAT_CHOICES,
        default='LP'
    )

    SPEED_CHOICES = [
        ('33', '33⅓ RPM'),
        ('45', '45 RPM'),
        ('78', '78 RPM'),
    ]

    speed = models.CharField(
        max_length=2,
        choices=SPEED_CHOICES,
        default='33'
    )

    CONDITION_CHOICES = [
        ('NEW', 'Новое'),
        ('MINT', 'Mint'),
        ('VG', 'Very Good'),
        ('GOOD', 'Good'),
    ]

    condition = models.CharField(
        max_length=10,
        choices=CONDITION_CHOICES,
        default='NEW'
    )

    def __str__(self):
        return f'{self.artist} - {self.album_title}'

    class Meta:
        verbose_name = 'Характеристика пластинки'
        verbose_name_plural = 'Характеристики пластинок'


# ==========================================
# 4. ХАРАКТЕРИСТИКИ ПРОИГРЫВАТЕЛЕЙ
# ==========================================

class TurntableDetails(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='turntable_details'
    )

    brand = models.CharField(max_length=100)

    DRIVE_CHOICES = [
        ('BELT', 'Ременной'),
        ('DIRECT', 'Прямой'),
        ('IDLER', 'Роликовый'),
    ]

    drive_type = models.CharField(
        max_length=10,
        choices=DRIVE_CHOICES
    )

    speeds = models.CharField(
        max_length=100,
        help_text='Например: 33⅓, 45 RPM'
    )

    cartridge = models.CharField(max_length=150, blank=True)

    automatic = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.brand} - {self.product.name}'

    class Meta:
        verbose_name = 'Характеристика проигрывателя'
        verbose_name_plural = 'Характеристики проигрывателей'


# ==========================================
# 5. ХАРАКТЕРИСТИКИ АКСЕССУАРОВ
# ==========================================

class AccessoryDetails(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='accessory_details'
    )

    accessory_type = models.CharField(max_length=100)
    compatibility = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f'{self.accessory_type} - {self.product.name}'

    class Meta:
        verbose_name = 'Характеристика аксессуара'
        verbose_name_plural = 'Характеристики аксессуаров'


# ==========================================
# 6. ХАРАКТЕРИСТИКИ АУДИОТЕХНИКИ
# ==========================================

class AudioEquipmentDetails(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='audio_details'
    )

    brand = models.CharField(max_length=100)
    equipment_type = models.CharField(max_length=100)
    specifications = models.TextField(blank=True)

    def __str__(self):
        return f'{self.brand} - {self.product.name}'

    class Meta:
        verbose_name = 'Характеристика аудиотехники'
        verbose_name_plural = 'Характеристики аудиотехники'


# ==========================================
# 7. ОТЗЫВЫ ПОКУПАТЕЛЕЙ
# ==========================================

class Review(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='product_reviews'
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

    text = models.TextField(max_length=2000)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_published = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.user} — {self.product.name}: {self.rating}/5'

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(
                fields=['product', 'user'],
                name='unique_user_product_review'
            )
        ]
