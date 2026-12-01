from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Profile(models.Model):
    naran_kompletu = models.CharField(max_length=150)
    fotografia_perfil = models.ImageField(upload_to='profile/')
    titulu_profisaun = models.CharField(max_length=150)
    introdusaun_badak = models.TextField(max_length=300)
    biografia = models.TextField()
    data_moris = models.DateField(null=True, blank=True)
    fatin_moris = models.CharField(max_length=150)
    email = models.EmailField()
    telefone = models.CharField(max_length=30)
    deskrisaun_an_rasik = models.TextField()

    def __str__(self):
        return self.naran_kompletu

class Education(models.Model):
    naran_instituisaun = models.CharField(max_length=200)
    nivel_edukasaun = models.CharField(max_length=100)
    tinan_hahu = models.IntegerField()
    tinan_remata = models.CharField(max_length=20, help_text="Ezemplu: 2026 ka Presente")

    class Meta:
        ordering = ['-tinan_hahu']

    def __str__(self):
        return f"{self.nivel_edukasaun} - {self.naran_instituisaun}"

class Skill(models.Model):
    naran_skill = models.CharField(max_length=100)
    nivel_porsentu = models.IntegerField(
        default=85,
        validators=[MinValueValidator(1), MaxValueValidator(100)]
    )

    class Meta:
        ordering = ['-nivel_porsentu']

    def __str__(self):
        return f"{self.naran_skill} ({self.nivel_porsentu}%)"

class Project(models.Model):
    naran_projetu = models.CharField(max_length=200)
    deskrisaun_projetu = models.TextField()
    fotografia_projetu = models.ImageField(upload_to='projects/')
    teknolojia_uza = models.CharField(max_length=200, help_text="Ezemplu: Python, Django, MySQL, Bootstrap 5")
    link_projetu = models.URLField(blank=True, null=True)

    def teknolojia_lista(self):
        return [t.strip() for t in self.teknolojia_uza.split(',') if t.strip()]

    def __str__(self):
        return self.naran_projetu

class Experience(models.Model):
    naran_instituisaun = models.CharField(max_length=200)
    kargu_servisu = models.CharField(max_length=150)
    data_hahu = models.DateField()
    data_remata = models.DateField(null=True, blank=True)
    deskrisaun_esperiensia = models.TextField()

    class Meta:
        ordering = ['-data_hahu']

    def __str__(self):
        return f"{self.kargu_servisu} - {self.naran_instituisaun}"

class ContactMessage(models.Model):
    naran_visitante = models.CharField(max_length=150)
    email_visitante = models.EmailField()
    assuntu = models.CharField(max_length=200)
    mensajen = models.TextField()
    data_haruka = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_haruka']

    def __str__(self):
        return f"{self.assuntu} ({self.naran_visitante})"

