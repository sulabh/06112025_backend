from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=200)
    short_description = models.TextField(blank=True)
    post_color = models.CharField(max_length=7, default='#000000')
    thumbnail_url = models.URLField(blank=True)
    result_img1 = models.URLField(blank=True)
    result_img2 = models.URLField(blank=True)
    result_img3 = models.URLField(blank=True)
    referrer_url = models.URLField(blank=True)
    script_tag = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Quiz(models.Model):
    serial_number = models.IntegerField(default=0)
    question = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.question

    @property
    def options(self):
        return [option.text for option in Option.objects.filter(quiz_serial_number=self.serial_number).order_by('order')]

class Option(models.Model):
    quiz_serial_number = models.IntegerField(default=0)
    text = models.CharField(max_length=200)
    order = models.IntegerField()

    class Meta:
        unique_together = ('quiz_serial_number', 'order')
        ordering = ['order']

    def __str__(self):
        return f"Quiz {self.quiz_serial_number} - Option {self.order}"

class Parameter(models.Model):
    serial_number = models.IntegerField(default=0)
    parameter_code = models.CharField(max_length=100, unique=True)
    parameter_label = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.parameter_code

class OptionParameterValue(models.Model):
    option = models.ForeignKey(Option, on_delete=models.CASCADE, related_name='parameter_values')
    parameter = models.ForeignKey(Parameter, on_delete=models.CASCADE)
    value = models.IntegerField(default=0)

    class Meta:
        unique_together = ('option', 'parameter')

    def __str__(self):
        return f"{self.option} - {self.parameter.parameter_code}: {self.value}"

class Condition(models.Model):
    redirect = models.ForeignKey(Blog, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        conds = [str(sub) for sub in self.sub_conditions.all()]
        return " and ".join(conds)

class SubCondition(models.Model):
    condition = models.ForeignKey(Condition, on_delete=models.CASCADE, related_name='sub_conditions')
    parameter = models.ForeignKey(Parameter, on_delete=models.CASCADE)
    operator = models.CharField(max_length=2, choices=[('>', '>'), ('<', '<')])
    value = models.IntegerField()

    def __str__(self):
        return f"{self.parameter.parameter_code} {self.operator} {self.value}"
