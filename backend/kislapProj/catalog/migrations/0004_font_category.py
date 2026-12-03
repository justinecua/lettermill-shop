from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0003_bundle_instead_of_font_prices'),
    ]

    operations = [
        migrations.AddField(
            model_name='font',
            name='category',
            field=models.CharField(default='sans', max_length=30),
            preserve_default=False,
        ),
    ]
