from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0001_initial'),
    ]

    operations = [
        migrations.RemoveField(model_name='font', name='pack'),
        migrations.DeleteModel(name='Pack'),
        migrations.AddField(
            model_name='font',
            name='price_label',
            field=models.CharField(default='₱99', max_length=40),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='font',
            name='checkout_url',
            field=models.CharField(db_default='', default='', max_length=500),
        ),
        migrations.AddField(
            model_name='font',
            name='zip_file',
            field=models.CharField(default='', max_length=200),
            preserve_default=False,
        ),
    ]
