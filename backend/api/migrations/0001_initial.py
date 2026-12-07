import uuid

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Franchise',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('title', models.CharField(max_length=100)),
                ('description', models.CharField(max_length=500)),
                ('image', models.CharField(max_length=200)),
                ('is_followed', models.BooleanField(default=False)),
            ],
        ),
        migrations.CreateModel(
            name='Publisher',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=100)),
                ('website', models.CharField(max_length=200)),
                ('image', models.CharField(max_length=200)),
            ],
        ),
        migrations.CreateModel(
            name='Product',
            fields=[
                ('type', models.CharField(choices=[('MANGA', 'MANGA'), ('LIGHT_NOVEL', 'LIGHT_NOVEL'), ('WEBTOON', 'WEBTOON'), ('OTHER', 'OTHER')], default='MANGA', max_length=100)),
                ('isbn', models.CharField(editable=False, max_length=50, primary_key=True, serialize=False)),
                ('title', models.CharField(max_length=100)),
                ('description', models.CharField(max_length=500)),
                ('image', models.CharField(max_length=200)),
                ('link_to_provider', models.CharField(max_length=200)),
                ('release_date', models.DateField()),
                ('is_owned', models.BooleanField(default=False)),
                ('franchise', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='products', to='api.franchise')),
                ('publisher', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='products', to='api.publisher')),
            ],
        ),
    ]
