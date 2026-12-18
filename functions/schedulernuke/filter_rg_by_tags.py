"""Filter Azure resource groups with tags."""

from typing import Iterator

from azure.mgmt.resource import ResourceManagementClient


class FilterResourceGroupsByTags:
    """Filter Azure resource groups by tags."""

    def __init__(self, resource_client: ResourceManagementClient) -> None:
        """Store the Azure resource management client."""
        self.resource_client = resource_client

    def get_rg_name(self, tag_key: str, tag_value: str) -> Iterator[str]:
        """Yield the names of the resource groups that do not carry the tag.

        :param str tag_key:
            The key of the tag that you want to filter by.
        :param str tag_value:
            The value of the tag that you want to filter by.
        :yield Iterator[str]:
            The names of the resource groups without the tag.
        """
        exclude_tag = {tag_key: tag_value}
        for rg in self.resource_client.resource_groups.list():
            if rg.tags is None or not exclude_tag.items() <= rg.tags.items():
                yield rg.name
