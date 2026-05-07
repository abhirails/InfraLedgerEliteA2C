# Generated manually on 2026-05-06

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_auditlog'),
        ('ssr', '0012_ssrtablefingerprint'),
    ]

    operations = [
        # Add celery_task_id to SSRFileDataset for async build tracking
        migrations.AddField(
            model_name='ssrfiledataset',
            name='celery_task_id',
            field=models.CharField(
                blank=True,
                max_length=255,
                null=True,
                help_text='Celery task ID for the active build, used for cancellation',
            ),
        ),

        # Add promotion tracking model
        migrations.CreateModel(
            name='SSRPromotionBatch',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('batch_id', models.CharField(db_index=True, max_length=100, unique=True)),
                ('status', models.CharField(
                    choices=[
                        ('pending', 'Pending'),
                        ('processing', 'Processing'),
                        ('completed', 'Completed'),
                        ('failed', 'Failed'),
                        ('partial', 'Partial'),
                    ],
                    default='pending',
                    max_length=20,
                )),
                ('total_items', models.IntegerField(default=0)),
                ('promoted_count', models.IntegerField(default=0)),
                ('skipped_count', models.IntegerField(default=0)),
                ('error_count', models.IntegerField(default=0)),
                ('result_summary', models.JSONField(blank=True, default=dict)),
                ('started_at', models.DateTimeField(blank=True, null=True)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('source_file', models.ForeignKey(
                    blank=True,
                    null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    to='ssr.ssrsourcefile',
                )),
                ('target_version', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='promotion_batches',
                    to='ssr.ssrversion',
                )),
                ('tenant', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.client')),
                ('triggered_by', models.ForeignKey(
                    blank=True,
                    null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    to='user.User',
                )),
            ],
            options={
                'db_table': 'ssr_promotion_batch',
                'indexes': [
                    models.Index(fields=['tenant', 'status'], name='ssr_promo_tenant_status_idx'),
                    models.Index(fields=['tenant', 'target_version'], name='ssr_promo_tenant_version_idx'),
                ],
            },
        ),

        # Add batch reference to SSRItemStaging
        migrations.AddField(
            model_name='ssritemstaging',
            name='promotion_batch',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='staging_items',
                to='ssr.ssrpromotionbatch',
            ),
        ),
    ]
