from django.core.management.base import BaseCommand
from apps.accounts.models import UserRole


class Command(BaseCommand):
    help = 'Initialize user roles in the database'

    def handle(self, *args, **options):
        roles_data = [
            ('system_admin', 'System Admin - Full system access'),
            ('billing_manager', 'Billing Manager - Oversees all billing operations'),
            ('billing_analyst', 'Billing Analyst - Generate and review billing files'),
            ('rate_card_manager', 'Rate Card Manager - Maintain rate cards'),
            ('po_team', 'PO Team - Manage purchase orders'),
            ('approver', 'Approver - Approve billing files'),
            ('read_only_auditor', 'Read-Only Auditor - View-only access for audits'),
        ]
        
        created_count = 0
        updated_count = 0
        
        for role_name, description in roles_data:
            role, created = UserRole.objects.get_or_create(
                name=role_name,
                defaults={'description': description}
            )
            
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created role: {role.get_name_display()}')
                )
            else:
                # Update description if it changed
                if role.description != description:
                    role.description = description
                    role.save()
                    updated_count += 1
                    self.stdout.write(
                        self.style.WARNING(f'Updated role: {role.get_name_display()}')
                    )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'\nSummary: {created_count} roles created, {updated_count} roles updated'
            )
        )