"""Module deleting all Azure resource groups."""

from typing import List, Optional

from azure.core.exceptions import AzureError
from azure.mgmt.resource import ResourceManagementClient

from .filter_rg_by_tags import FilterResourceGroupsByTags


class NukeResourceGroup:
    """Abstract resource group nuke in a class."""

    def __init__(self, resource_client: ResourceManagementClient) -> None:
        """Store the Azure resource management client."""
        self.resource_client = resource_client
        self.mgmt = FilterResourceGroupsByTags(resource_client)

    def nuke(
        self, tag_key: Optional[str], tag_value: str, exclude_rg: List[str]
    ) -> None:
        """Destroy target resource groups in the current subscription.

        :param str tag_key:
            The key of the tag that you want to filter by. When empty, only
            the resource groups in exclude_rg are kept.
        :param str tag_value:
            The value of the tag that you want to filter by.
        :param List[str] exclude_rg:
            The list of resource groups to exclude from deletion.
        """
        # Azure resource group names are case-insensitive.
        excluded = {name.casefold() for name in exclude_rg}
        for rg_name in self.mgmt.get_rg_name(tag_key, tag_value):
            print(f"Found resource group: {rg_name}")
            if rg_name.casefold() in excluded:
                print(f"Skipping resource group: {rg_name}")
            else:
                try:
                    self.resource_client.resource_groups.begin_delete(
                        resource_group_name=rg_name
                    )
                    print(f"Deleting resource group: {rg_name}")
                except AzureError as err:
                    print(f"Failed to delete resource group: {rg_name}")
                    print(f"Error: {err}")
