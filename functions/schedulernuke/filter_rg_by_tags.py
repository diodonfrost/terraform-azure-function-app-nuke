"""Filter Azure resource groups with tags."""

from typing import Dict, Iterator, Optional

from azure.mgmt.resource import ResourceManagementClient


def has_tag(
    tags: Optional[Dict[str, str]], tag_key: Optional[str], tag_value: str
) -> bool:
    """Check whether the tags contain the given key/value pair.

    Azure treats tag names as case-insensitive and tag values as
    case-sensitive, so the key is compared without case and the value as is.
    """
    if not tags or not tag_key:
        return False
    tag_key = tag_key.casefold()
    return any(k.casefold() == tag_key and v == tag_value for k, v in tags.items())


class FilterResourceGroupsByTags:
    """Filter Azure resource groups by tags."""

    def __init__(self, resource_client: ResourceManagementClient) -> None:
        """Store the Azure resource management client."""
        self.resource_client = resource_client

    def get_rg_name(self, tag_key: Optional[str], tag_value: str) -> Iterator[str]:
        """Yield the names of the resource groups that do not carry the tag.

        :param str tag_key:
            The key of the tag that you want to filter by. When empty,
            no resource group is filtered out.
        :param str tag_value:
            The value of the tag that you want to filter by.
        :yield Iterator[str]:
            The names of the resource groups without the tag.
        """
        for rg in self.resource_client.resource_groups.list():
            if not has_tag(rg.tags, tag_key, tag_value):
                yield rg.name
