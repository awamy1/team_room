from django.contrib import admin

from room.models import Room

from django.contrib.auth.models import User

from chat.models import Message

from todo.models import Todo


admin.site.register(User)

admin.site.register(Message)

class TodoInline(admin.TabularInline):
    model = Todo
    exclude = []

class RoomAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_complete', 'admin', 'room_id', 'description')
    list_editable = ('is_complete', 'admin', 'description')
    list_filter = ('is_complete', 'admin')
    search_fields = ('admin__username', 'admin__name', 'title', 'room_id')
    readonly_fields = ('room_id',)
    autocomplete_fields = ('admin', 'members')

    inlines = [TodoInline]

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        obj = form.instance
        if not obj.admin and obj.members.exists():
            obj.admin = obj.members.first()
            obj.save()

    def __str__(self):
        return self.title
admin.site.register(Room, RoomAdmin)







