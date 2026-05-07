# backend/apps/ssr/migrations/0010_ssrnormalizedtablerow_enhanced_precision.py
from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('ssr', '0009_ssrfiledataset_celery_task_id'),
    ]

    operations = [
        migrations.AlterField(
            model_name='ssrnormalizedtablerow',
            name='rate',
            field=models.DecimalField(blank=True, decimal_places=4, max_digits=20, null=True),
        ),
        migrations.AddField(
            model_name='ssrnormalizedtablerow',
            name='quantity',
            field=models.DecimalField(blank=True, decimal_places=4, max_digits=20, null=True),
        ),
        migrations.AddField(
            model_name='ssrnormalizedtablerow',
            name='amount',
            field=models.DecimalField(blank=True, decimal_places=4, max_digits=20, null=True),
        ),
    ]
