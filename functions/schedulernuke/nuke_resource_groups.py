"""Module deleting all Azure resource groups."""

import logging
import time
from typing import Dict, List, Optional

from azure.core.polling import LROPoller
from azure.mgmt.resource import ResourceManagementClient

from .filter_rg_by_tags import FilterResourceGroupsByTags

logger = logging.getLogger(__name__)

# Maximum time, in seconds and counted from the start of the run, to wait for
# the deletions to finish. It must stay well below functionTimeout in
# host.json (10 minutes). Deletions still running afterwards go on in Azure.
DEFAULT_WAIT_TIMEOUT = 240


class ResourceGroupDeletionError(Exception):
    """Raised when one or more resource groups could not be deleted."""

    def __init__(self, failures: Dict[str, Exception]) -> None:
        """Store the failures, keyed by resource group name."""
        self.failures = failures
        names = ", ".join(sorted(failures))
        super().__init__(f"Failed to delete {len(failures)} resource group(s): {names}")


class NukeResourceGroup:
    """Abstract resource group nuke in a class."""

    def __init__(self, resource_client: ResourceManagementClient) -> None:
        """Store the Azure resource management client."""
        self.resource_client = resource_client
        self.mgmt = FilterResourceGroupsByTags(resource_client)

    def nuke(
        self,
        tag_key: Optional[str],
        tag_value: str,
        exclude_rg: List[str],
        wait_timeout: float = DEFAULT_WAIT_TIMEOUT,
    ) -> None:
        """Destroy target resource groups in the current subscription.

        Every deletion is requested even if some of them fail. The deletions
        are then awaited until wait_timeout seconds after the start of the
        run, so that errors raised asynchronously by Azure are reported too.

        :param str tag_key:
            The key of the tag that you want to filter by. When empty, only
            the resource groups in exclude_rg are kept.
        :param str tag_value:
            The value of the tag that you want to filter by.
        :param List[str] exclude_rg:
            The list of resource groups to exclude from deletion.
        :param float wait_timeout:
            How long the run may wait for the deletions to finish, in seconds,
            counted from the start of the run.
        :raises ResourceGroupDeletionError:
            If at least one resource group could not be deleted.
        """
        deadline = time.monotonic() + wait_timeout
        # Azure resource group names are case-insensitive.
        excluded = {name.casefold() for name in exclude_rg}
        pollers: Dict[str, LROPoller] = {}
        failures: Dict[str, Exception] = {}

        for rg_name in self.mgmt.get_rg_name(tag_key, tag_value):
            logger.info("Found resource group: %s", rg_name)
            if rg_name.casefold() in excluded:
                logger.info("Skipping resource group: %s", rg_name)
                continue
            try:
                pollers[rg_name] = self.resource_client.resource_groups.begin_delete(
                    resource_group_name=rg_name
                )
                logger.info("Deleting resource group: %s", rg_name)
            # One failure must not stop the deletion of the other groups.
            except Exception as err:  # noqa: BLE001
                logger.error("Failed to delete resource group %s: %s", rg_name, err)
                failures[rg_name] = err

        self._wait_for_deletions(pollers, failures, deadline)

        if failures:
            raise ResourceGroupDeletionError(failures)

    @staticmethod
    def _wait_for_deletions(
        pollers: Dict[str, LROPoller],
        failures: Dict[str, Exception],
        deadline: float,
    ) -> None:
        """Wait for the deletions until the deadline and record failures."""
        for rg_name, poller in pollers.items():
            try:
                poller.wait(timeout=max(0.0, deadline - time.monotonic()))
                if not poller.done():
                    logger.info(
                        "Deletion of resource group %s is still in progress", rg_name
                    )
                    continue
                poller.result()
                logger.info("Deleted resource group: %s", rg_name)
            except Exception as err:  # noqa: BLE001
                logger.error("Failed to delete resource group %s: %s", rg_name, err)
                failures[rg_name] = err
