from django.contrib import admin
from django.utils.html import format_html
from .models import Profile, Education, Skill, Project, Experience, ContactMessage

admin.site.site_header = "Admin Portfolio - Clarice"
admin.site.site_title = "Portfólio Clarice"
admin.site.index_title = "Bem-vindu ba painel Administrasaun"

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('foto', 'naran_kompletu', 'titulu_profisaun', 'email', 'telefone')

    def foto(self, obj):
        if obj.fotografia_perfil:
            return format_html('<img src="{}" width="45" height="45" style="border-radius:50%; object-fit:cover;"/>', obj.fotografia_perfil.url)
        return "-"

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('naran_instituisaun', 'nivel_edukasaun', 'tinan_hahu', 'tinan_remata')

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('naran_skill', 'nivel_porsentu')
    list_editable = ('nivel_porsentu',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('imajen', 'naran_projetu', 'teknolojia_uza', 'link_projetu')

    def imajen(self, obj):
        if obj.fotografia_projetu:
            return format_html('<img src="{}" width="60" height="40" style="border-radius:6px; object-fit:cover;"/>', obj.fotografia_projetu.url)
        return "-"

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('kargu_servisu', 'naran_instituisaun', 'data_hahu', 'data_remata')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('naran_visitante', 'email_visitante', 'assuntu', 'data_haruka')
    readonly_fields = ('naran_visitante', 'email_visitante', 'assuntu', 'mensajen', 'data_haruka')

