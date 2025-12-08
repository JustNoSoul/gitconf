from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Общее описание компонентов
class Component(models.Model):
    category_choices = [
        ("processor", "Processor"),
        ("videocard", "Video Card"),
        ("motherboard", "Mother Board"),
        ("powersupply", "Power Supply"),
        ("cpucooler", "Processor Cooler"),
        ("ram", "Random-access memory"),
        ("storage", "Storage"),
        ("casecooler", "Case Cooler")
    ]
    
    
    category = models.CharField(
        max_length=20,
        choices=category_choices,
        verbose_name="Категория"
    )
    
    manufacturer = models.CharField(
        max_length=100,
        verbose_name="Производитель"
    )
    
    name = models.CharField(
        max_length=200,
        verbose_name="Название"
    )
    def __str__(self):
        return f"[#{self.id}] {self.manufacturer} {self.name} ({self.category})"

# Процессор     
class Processor(models.Model):
    component = models.OneToOneField(
        Component,
        on_delete=models.CASCADE,
        related_name='processor_details', 
    )
    
    socket = models.CharField(max_length=50, verbose_name="Сокет")
    
    cores = models.PositiveSmallIntegerField(
        verbose_name="Количество ядер",
        validators=[MinValueValidator(1)]
    )
    
    threads = models.PositiveSmallIntegerField(
        verbose_name="Количество потоков",
        validators=[MinValueValidator(1)]
    )
    
    base_clock = models.FloatField(
        verbose_name="Базовая частота (ГГц)",
        validators=[MinValueValidator(0.1)]
    )
    
    boost_clock = models.FloatField(
        verbose_name="Максимальная частота (ГГц)",
        validators=[MinValueValidator(0.1)]
    )
    
    tdp = models.PositiveSmallIntegerField(
        verbose_name="Тепловыделение TDP/Потребление энергии (Вт)",
        validators=[MinValueValidator(1)]
    )
    
    cache_l2 = models.IntegerField(
        verbose_name="Кэш L2 (МБ)",
        blank=True,
        null=True
    )
    
    cache_l3 = models.IntegerField(
        verbose_name="Кэш L3 (МБ)",
        blank=True,
        null=True
    )
    
# Видеокарта
class VideoCard(models.Model):
    component = models.OneToOneField(
        Component,
        on_delete=models.CASCADE,
        related_name='videocard_details',
    )
    
    memory_size = models.PositiveSmallIntegerField(
        verbose_name="Объем видеопамяти (ГБ)",
        validators=[MinValueValidator(1)]
    )
    
    memory_type = models.CharField(
        max_length=20,
        verbose_name="Тип памяти"
    )
    
    memory_bus = models.PositiveSmallIntegerField(
        verbose_name="Шина памяти (бит)",
        validators=[MinValueValidator(64), MaxValueValidator(512)]
    )
    
    gpu_clock = models.PositiveSmallIntegerField(
        verbose_name="Частота GPU (МГц)"
    )
    
    length = models.PositiveSmallIntegerField(
        verbose_name="Длина (мм)",
        help_text="Длина видеокарты в миллиметрах"
    )
    
    power_connectors = models.CharField(
        max_length=50,
        verbose_name="Разъемы питания",
    )
    
    recommended_wattage = models.PositiveSmallIntegerField(
        verbose_name="Рекомендуемая мощность блока питания (Вт)"
    )
    
    pcie_version = models.PositiveSmallIntegerField(
        verbose_name="Версия PCI Express"
    )
    

# Материнская плата
class MotherBoard(models.Model):
    component = models.OneToOneField(
        Component,
        on_delete=models.CASCADE,
        related_name='motherboard_details',
    )
    
    form_factor_choices = [
        ('ATX', 'ATX'),
        ('Micro-ATX', 'Micro-ATX'),
        ('Mini-ITX', 'Mini-ITX'),
        ('E-ATX', 'E-ATX'),
    ]
    
    chipset = models.CharField(max_length=50, verbose_name="Чипсет")
    socket = models.CharField(max_length=50, verbose_name="Сокет")
    
    form_factor = models.CharField(
        max_length=20,
        choices=form_factor_choices,
        verbose_name="Форм-фактор"
    )
    
    memory_slots = models.PositiveSmallIntegerField(
        verbose_name="Количество слотов оперативной памяти",
        validators=[MinValueValidator(1), MaxValueValidator(8)]
    )
    
    max_memory = models.PositiveSmallIntegerField(
        verbose_name="Максимальная память (ГБ)",
        validators=[MinValueValidator(1)]
    )
    
    max_clock = models.PositiveSmallIntegerField(
        verbose_name="Максимальная частота оперативной памяти"
    )
    
    memory_type = models.CharField(
        max_length=10,
        verbose_name="Тип памяти",
    )
    
    m2_slots = models.PositiveSmallIntegerField(
        verbose_name="Слоты M.2",
        default=1
    )
    
    sata_ports = models.PositiveSmallIntegerField(
        verbose_name="Порты SATA",
        default=1
    )
    
    pcie_version = models.PositiveSmallIntegerField(
        verbose_name="Версия PCI Express"
    )
    
    case_coolers_count = models.PositiveSmallIntegerField(
        verbose_name="Количество разъемов корпусных вентиляторов (4 pin)"
    )
    
    in_slots = models.CharField(
        max_length=20,
        verbose_name = "Разъем питания процессора"
    )
    
# 4. Блок питания (Power Supply)
class PowerSupply(models.Model):
    component = models.OneToOneField(
        Component,
        on_delete=models.CASCADE,
        related_name='powersupply_details',
    )
    
    form_factor_choices = [
        ('ATX', 'ATX'),
        ('SFX', 'SFX'),
        ('SFX-L', 'SFX-L'),
    ]
    
    efficiency_rating_choices = [
        ('80+', '80+'),
        ('80+ Bronze', '80+ Bronze'),
        ('80+ Silver', '80+ Silver'),
        ('80+ Gold', '80+ Gold'),
        ('80+ Platinum', '80+ Platinum'),
        ('80+ Titanium', '80+ Titanium'),
    ]
    
    wattage = models.PositiveSmallIntegerField(
        verbose_name="Мощность (Вт)",
        validators=[MinValueValidator(1)]
    )
    
    form_factor = models.CharField(
        max_length=10,
        choices=form_factor_choices,
        verbose_name="Форм-фактор"
    )
    
    efficiency_rating = models.CharField(
        max_length=20,
        choices=efficiency_rating_choices,
        verbose_name="Сертификат 80+"
    )
    
    modular = models.BooleanField(
        verbose_name="Модульный",
        default=False
    )
    
    pcie_connectors = models.PositiveSmallIntegerField(
        verbose_name="Коннекторы PCIe",
        default=2
    )
    
    class Meta:
        verbose_name = "Блок питания"
        verbose_name_plural = "Блоки питания"

# 5. Кулер для процессора (Processor Cooler)
class CPUCooler(models.Model):
    component = models.OneToOneField(
        Component,
        on_delete=models.CASCADE,
        related_name='cpucooler_details',
    )
    
    cooler_type_choices = [
        ('Air', 'Воздушный'),
        ('Liquid', 'Жидкостный'),
    ]
    
    cooler_type = models.CharField(
        max_length=20,
        choices=cooler_type_choices,
        verbose_name="Тип кулера"
    )
    
    socket_compatibility = models.TextField(
        verbose_name="Совместимые сокеты",
        help_text="Через запятую: LGA1700, AM5, AM4"
    )
    
    tdp = models.PositiveSmallIntegerField(
        verbose_name="Рассеиваемая мощность (Вт)",
        validators=[MinValueValidator(1)]
    )
    
    noise_level = models.FloatField(
        verbose_name="Уровень шума (дБ)",
        blank=True,
        null=True,
        validators=[MinValueValidator(0)]
    )
    
    class Meta:
        verbose_name = "Кулер для процессора"
        verbose_name_plural = "Кулеры для процессора"

# 6. Оперативная память (Random-access memory)
class RAM(models.Model):
    component = models.OneToOneField(
        Component,
        on_delete=models.CASCADE,
        related_name='ram_details',
    )
    
    memory_type_choices = [
        ('DDR4', 'DDR4'),
        ('DDR5', 'DDR5'),
        ('DDR3', 'DDR3'),
    ]
    
    capacity = models.PositiveSmallIntegerField(
        verbose_name="Объем (ГБ)",
        validators=[MinValueValidator(1)]
    )
    
    memory_type = models.CharField(
        max_length=10,
        choices=memory_type_choices,
        verbose_name="Тип памяти"
    )
    
    frequency = models.PositiveSmallIntegerField(
        verbose_name="Частота (МГц)"
    )
    
    timings = models.CharField(
        max_length=20,
        verbose_name="Тайминги",
        help_text="Например: CL16-18-18-36"
    )
    
    modules = models.PositiveSmallIntegerField(
        verbose_name="Количество модулей",
        default=2,
        validators=[MinValueValidator(1)]
    )
    
    class Meta:
        verbose_name = "Оперативная память"
        verbose_name_plural = "Оперативная память"

# 7. Накопитель (Storage)
class Storage(models.Model):
    component = models.OneToOneField(
        Component,
        on_delete=models.CASCADE,
        related_name='storage_details',
    )
    
    storage_type_choices = [
        ('SSD', 'SSD'),
        ('HDD', 'HDD'),
        ('NVMe', 'NVMe SSD'),
    ]
    
    form_factor_choices = [
        ('2.5"', '2.5"'),
        ('3.5"', '3.5"'),
        ('M.2', 'M.2'),
    ]
    
    capacity = models.PositiveSmallIntegerField(
        verbose_name="Объем (ГБ)",
        validators=[MinValueValidator(1)]
    )
    
    storage_type = models.CharField(
        max_length=10,
        choices=storage_type_choices,
        verbose_name="Тип накопителя"
    )
    
    form_factor = models.CharField(
        max_length=10,
        choices=form_factor_choices,
        verbose_name="Форм-фактор"
    )
    
    interface = models.CharField(
        max_length=20,
        verbose_name="Интерфейс",
        help_text="Например: SATA III, PCIe 4.0"
    )
    
    read_speed = models.PositiveSmallIntegerField(
        verbose_name="Скорость чтения (МБ/с)",
        blank=True,
        null=True
    )
    
    write_speed = models.PositiveSmallIntegerField(
        verbose_name="Скорость записи (МБ/с)",
        blank=True,
        null=True
    )
    
    class Meta:
        verbose_name = "Накопитель"
        verbose_name_plural = "Накопители"

# 8. Вентилятор корпуса (Case Cooler)
class CaseCooler(models.Model):
    component = models.OneToOneField(
        Component,
        on_delete=models.CASCADE,
        related_name='casecooler_details',
    )
    
    size = models.PositiveSmallIntegerField(
        verbose_name="Размер (мм)",
        validators=[MinValueValidator(40), MaxValueValidator(200)]
    )
    
    airflow = models.FloatField(
        verbose_name="Воздушный поток (CFM)",
        validators=[MinValueValidator(0.1)]
    )
    
    noise_level = models.FloatField(
        verbose_name="Уровень шума (дБ)",
        validators=[MinValueValidator(0)]
    )
    
    speed = models.PositiveSmallIntegerField(
        verbose_name="Скорость вращения (RPM)",
        validators=[MinValueValidator(100)]
    )
    
    pwm = models.BooleanField(
        verbose_name="PWM регулировка",
        default=True
    )
    
    class Meta:
        verbose_name = "Вентилятор корпуса"
        verbose_name_plural = "Вентиляторы корпуса"