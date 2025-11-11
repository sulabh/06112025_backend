# Generated manually for adding result_img fields

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0013_auto_20251109_1854'),
    ]

    operations = [
        migrations.AddField(
            model_name='blog',
            name='result_img1',
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name='blog',
            name='result_img2',
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name='blog',
            name='result_img3',
            field=models.URLField(blank=True),
        ),
    ]