from django.contrib import admin

# Register your models here.
# admin.py
from .models import Book, UserInfo

class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date')  # 在列表页显示的字段
    search_fields = ('title', 'author')                    # 支持搜索的字段
    list_filter = ('published_date',)                      # 过滤器
    ordering = ('published_date',)                          # 默认排序

# 注册模型和 ModelAdmin
admin.site.register(UserInfo, admin.ModelAdmin)