from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from apps.core.models import Client
from apps.user.models import User
from apps.workflow.models import ApprovalWorkflow

class Command(BaseCommand):
    help = 'Load initial data for InfraLedgerEliteA2C'
    
    def handle(self, *args, **options):
        self.stdout.write('Loading initial data...')
        
        # Create default tenant (Client)
        tenant, created = Client.objects.get_or_create(
            name="Default Organization",
            schema_name="public",
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created default tenant'))
        
        # Create user groups
        self.create_user_groups()
        
        # Create default approval workflows
        self.create_approval_workflows(tenant)
        
        # Create system admin user
        self.create_admin_user(tenant)
        
        self.stdout.write(self.style.SUCCESS('Initial data loaded successfully!'))
    
    def create_user_groups(self):
        groups = ['Super Admin', 'CE', 'SE', 'EE', 'Contractor', 'Viewer']
        for gname in groups:
            Group.objects.get_or_create(name=gname)
            self.stdout.write(f'Group {gname} ensured.')
    
    def create_approval_workflows(self, tenant):
        # Basic workflow example
        ApprovalWorkflow.objects.get_or_create(
            tenant=tenant,
            name="Default Estimate Workflow",
            workflow_type='estimate',
            defaults={
                'department': 'General',
                'project_type': 'Infrastructure'
            }
        )
    
    def create_admin_user(self, tenant):
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_superuser(
                username='admin',
                email='admin@infraledger.com',
                password='admin123',
                tenant=tenant
            )
            admin_group = Group.objects.get(name='Super Admin')
            admin_user.groups.add(admin_group)
            self.stdout.write(self.style.SUCCESS('Created admin user: admin/admin123'))
