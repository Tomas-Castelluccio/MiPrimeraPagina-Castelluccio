from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Auto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('marca', models.CharField(max_length=20)),
                ('modelo', models.CharField(max_length=30)),
                ('fecha_fabricacion', models.DateField()),
                ('potencia', models.IntegerField(default=0)),
                ('cilindrada', models.IntegerField(default=0)),
                ('tren_traccion', models.CharField(max_length=20, default='')),
                ('imagen', models.ImageField(upload_to='imagenes/', null=True, blank=True)),
            ],
        ),
    ]
