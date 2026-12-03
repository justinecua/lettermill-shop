from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0002_fonts_without_packs'),
    ]

    operations = [
        migrations.CreateModel(
            name='Bundle',
            fields=[
                ('bundle_id', models.PositiveSmallIntegerField(primary_key=True, serialize=False)),
                ('price_label', models.CharField(max_length=40)),
                ('checkout_url', models.CharField(db_default='', default='', max_length=500)),
                ('updated_at', models.DateTimeField()),
            ],
        ),
        migrations.RemoveField(
            model_name='font',
            name='checkout_url',
        ),
        migrations.RemoveField(
            model_name='font',
            name='price_label',
        ),
    ]
