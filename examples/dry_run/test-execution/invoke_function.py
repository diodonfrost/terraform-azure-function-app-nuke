"""Run a timer-triggered Azure Function now and wait for it to finish.

Usage: FUNCTION_MASTER_KEY=<key> python3 invoke_function.py <hostname> <function>
"""

import os
import sys
import time
import urllib.error
import urllib.request

START_TIMEOUT = 600  # seconds to wait for the function host to accept the call
RUN_WAIT = 120  # seconds to let the function run once the call is accepted


def invoke(hostname: str, function: str, key: str) -> None:
    """Call the admin API until the host accepts the invocation."""
    request = urllib.request.Request(
        f"https://{hostname}/admin/functions/{function}",
        data=b'{"input": ""}',
        headers={"x-functions-key": key, "Content-Type": "application/json"},
        method="POST",
    )
    deadline = time.monotonic() + START_TIMEOUT
    while True:
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                print(f"Invocation accepted: HTTP {response.status}")
                return
        except urllib.error.HTTPError as err:
            if err.code in (401, 403):
                sys.exit(f"The function host refused the key: {err}")
            if time.monotonic() > deadline:
                sys.exit(f"The function host did not accept the call: {err}")
            print(f"Function host not ready yet ({err}), retrying")
            time.sleep(15)
        except (urllib.error.URLError, TimeoutError) as err:
            if time.monotonic() > deadline:
                sys.exit(f"The function host did not accept the call: {err}")
            print(f"Function host not ready yet ({err}), retrying")
            time.sleep(15)


if __name__ == "__main__":
    invoke(sys.argv[1], sys.argv[2], os.environ["FUNCTION_MASTER_KEY"])
    time.sleep(RUN_WAIT)
