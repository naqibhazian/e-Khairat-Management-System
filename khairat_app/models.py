from django.db import models

# Create your models here.

class Chairman(models.Model):
    ChairmanID = models.CharField(max_length=10, primary_key=True)
    ChairmanName = models.TextField()
    ChairmanPassword = models.CharField(max_length=20)
    ChairmanEmail = models.CharField(max_length=50)

class AJK(models.Model):
    AjkID = models.CharField(max_length=10, primary_key=True)
    AjkName = models.TextField()
    AjkEmail = models.CharField(max_length=50)
    AjkPassword = models.CharField(max_length=20)

class Ahli(models.Model):
    nokp_ahli = models.CharField(primary_key=True, max_length=12)
    nama_penuh_ahli = models.CharField(max_length=100)
    jantina_ahli = models.CharField(max_length=10)
    tarikh_lahir_ahli = models.DateField()
    no_telefon_ahli = models.CharField(max_length=15)
    umur_ahli = models.IntegerField()
    alamat_ahli = models.TextField()
    status_ahli = models.CharField(max_length=20)
    password = models.CharField(max_length=50)  
    approval_status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')],
        default='pending'
    )
    is_deceased = models.BooleanField(default=False)

class Tanggungan(models.Model):
    ahli = models.ForeignKey(Ahli, on_delete=models.CASCADE, related_name='tanggungan')
    nokp = models.CharField(primary_key=True, max_length=12)
    nama_penuh = models.CharField(max_length=100)
    jantina = models.CharField(max_length=10)
    tarikh_lahir = models.DateField()
    umur = models.IntegerField()
    hubungan = models.CharField(max_length=50)
    is_deceased_tng = models.BooleanField(default=False)  

class Payment(models.Model):
    ahli = models.ForeignKey(Ahli, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_date = models.DateField(auto_now_add=True)
    payment_method = models.CharField(max_length=30)  
    receipt_number = models.CharField(max_length=100, blank=True, null=True)
    year = models.IntegerField()
    payment_type = models.CharField(max_length=20, choices=[('pendaftaran', 'Pendaftaran'), ('tahunan', 'Tahunan')],default='pendaftaran') 

class Kematian(models.Model):
    ahli_ref = models.ForeignKey(Ahli, on_delete=models.SET_NULL, null=True, blank=True)
    no_kp = models.CharField(max_length=20)
    nama_penuh = models.CharField(max_length=100)
    tarikh_kematian = models.DateField()
    ahli = models.BooleanField()  # True=Ahli, False=Bukan Ahli
    jumlah_bayaran = models.DecimalField(max_digits=10, decimal_places=2)
    nota = models.TextField(blank=True)
    status_kematian = models.CharField(
        max_length=20,
        choices=[('Selesai', 'Selesai')], default='Masih Dalam Proses')