from django.contrib import admin

from .models import Genre, Record

admin.site.register(Genre)


@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_deleted', 'deleted_at')
    readonly_fields = ('is_deleted', 'deleted_at')
    actions = ('restore_records',)

    def get_queryset(self, request):
        return Record.all_objects.all()

    def delete_queryset(self, request, queryset):
        Record.objects.filter(pk__in=queryset).delete()

    @admin.action(description='Restore selected records')
    def restore_records(self, request, queryset):
        for record in queryset.filter(is_deleted=True):
            record.restore()
