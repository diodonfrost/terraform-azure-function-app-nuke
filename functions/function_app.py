"""Azure Function App entrypoint (Python v2 programming model)."""

import logging
import os

import azure.functions as func
from azure.identity import DefaultAzureCredential
from azure.mgmt.resource import ResourceManagementClient

from schedulernuke.nuke_resource_groups import NukeResourceGroup

app = func.FunctionApp()


@app.function_name(name="schedulernuke")
@app.timer_trigger(
    schedule="%ScheduleAppSetting%",
    arg_name="timer",
    run_on_startup=False,
    use_monitor=True,
)
def schedulernuke(timer: func.TimerRequest) -> None:
    """Delete every resource group of the subscription except excluded ones."""
    if timer.past_due:
        logging.warning("The timer is past due")

    with (
        DefaultAzureCredential() as credential,
        ResourceManagementClient(
            credential=credential,
            subscription_id=os.environ["CURRENT_SUBSCRIPTION_ID"],
        ) as resource_client,
    ):
        NukeResourceGroup(resource_client).nuke(
            tag_key=os.environ.get("TAG_KEY") or None,
            tag_value=os.environ.get("TAG_VALUE", ""),
            exclude_rg=[os.environ["CURRENT_RESOURCE_GROUP"]],
        )
