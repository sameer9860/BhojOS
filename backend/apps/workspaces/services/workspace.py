from django.core.exceptions import ValidationError
from django.db import transaction

from apps.workspaces.models import Membership, Workspace


@transaction.atomic
def create_workspace(*, name: str, owner):
    """
    Create a workspace and assign its creator as the initial Owner.

    Both operations succeed or fail together.
    """

    name = name.strip()

    if not name:
        raise ValidationError("Workspace name cannot be empty.")

    if not owner.is_active:
        raise ValidationError("An inactive user cannot create a workspace.")

    workspace = Workspace.objects.create(
        name=name,
        status=Workspace.Status.ACTIVE,
    )

    Membership.objects.create(
        workspace=workspace,
        user=owner,
        role=Membership.Role.OWNER,
        status=Membership.Status.ACTIVE,
    )

    return workspace