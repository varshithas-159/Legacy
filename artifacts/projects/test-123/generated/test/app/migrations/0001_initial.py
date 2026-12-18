# Generated migration from IR

from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='ModernizedAppRecord',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('code', models.CharField(unique=True, max_length=50)),
                ('name', models.CharField(max_length=150)),
                ('status', models.CharField(null=True, blank=True, max_length=30)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'db_table': 'modernizedapprecord',
                'ordering': ['-created_at'],
            },
        ),
    ]