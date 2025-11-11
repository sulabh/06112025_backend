from django.contrib import admin
from .models import Blog, Quiz, Parameter, Option, OptionParameterValue, Condition, SubCondition

def duplicate_selected(modeladmin, request, queryset):
    for obj in queryset:
        obj.pk = None
        obj.save()

duplicate_selected.short_description = "Duplicate selected items"

class OptionParameterValueInline(admin.TabularInline):
    model = OptionParameterValue
    extra = 0
    fields = ['parameter', 'value']

class SubConditionInline(admin.TabularInline):
    model = SubCondition
    extra = 1
    fields = ['parameter', 'operator', 'value']

class OptionAdmin(admin.ModelAdmin):
    actions = [duplicate_selected]
    list_display = ['quiz_serial_number', 'order', 'text']
    fields = ['quiz_serial_number', 'order', 'text']
    inlines = [OptionParameterValueInline]

class BlogAdmin(admin.ModelAdmin):
    actions = [duplicate_selected]
    list_display = ['title', 'short_description', 'post_color', 'thumbnail_url', 'result_img1', 'result_img2', 'result_img3', 'referrer_url', 'script_tag', 'created_at']
    fields = ['title', 'short_description', 'post_color', 'thumbnail_url', 'result_img1', 'result_img2', 'result_img3', 'referrer_url', 'script_tag']

class QuizAdmin(admin.ModelAdmin):
    actions = [duplicate_selected]
    list_display = ['serial_number', 'question', 'created_at']
    fields = ['serial_number', 'question']

class ParameterAdmin(admin.ModelAdmin):
    actions = [duplicate_selected]
    list_display = ['serial_number', 'parameter_code', 'parameter_label', 'created_at']
    fields = ['serial_number', 'parameter_code', 'parameter_label']

class ConditionAdmin(admin.ModelAdmin):
    actions = [duplicate_selected]
    list_display = ['get_conditions', 'redirect', 'created_at']
    fields = ['redirect']
    inlines = [SubConditionInline]

    def get_conditions(self, obj):
        return " and ".join(str(sub) for sub in obj.sub_conditions.all())
    get_conditions.short_description = 'Conditions'

admin.site.register(Blog, BlogAdmin)
admin.site.register(Quiz, QuizAdmin)
admin.site.register(Parameter, ParameterAdmin)
admin.site.register(Option, OptionAdmin)
admin.site.register(OptionParameterValue)
admin.site.register(Condition, ConditionAdmin)
admin.site.register(SubCondition)
