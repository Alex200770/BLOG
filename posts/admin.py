from django.contrib import admin

from .models import Post

class PostAdmin(admin.ModelAdmin):
    readonly_fields = ('publish_date',)
    # list_display = ('title', 'author', 'publish_date') #решил без content для красоты
    fieldsets = (
        ('Информация о пользователе', {'fields': ('author', 'title')}),
        ('Публикация', {'fields': ('content', 'publish_date')}),
    )

    list_display = ('title', 'author')
    list_filter = ('author', 'publish_date')
    search_fields = ('author', 'title')
    list_editable = ('author', )
    list_per_page = 10
    ordering = ('author',)

admin.site.register(Post, PostAdmin)