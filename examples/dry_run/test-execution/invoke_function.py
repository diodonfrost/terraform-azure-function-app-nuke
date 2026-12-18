"""Run a timer-triggered Azure Function now and wait for it to finish.

Usage: FUNCTION_MASTER_KEY=<key> python3 invoke_function.py <hostname> <function>

Terraform hides the output of a provisioner that uses a sensitive value, so
the messages are also written to invoke_function.log next to this script.
"""

import http.client
import os
import sys
import time
import urllib.error
import urllib.request

START_TIMEOUT = 600  # seconds to wait for the function host to accept the call
RUN_WAIT = 120  # seconds to let the function run once the call is accepted
LOG_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "invoke_function.log"
)


def log(message: str) -> None:
    """Print a message and append it to the log file."""
    print(message)
    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        log_file.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')} {message}\n")


def fail(message: str) -> None:
    """Log an error and exit with a non-zero status."""
    log(message)
    sys.exit(1)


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
                log(f"Invocation accepted: HTTP {response.status}")
                return
        except urllib.error.HTTPError as err:
            if err.code in (401, 403):
                fail(f"The function host refused the key: {err}")
            error = err
        # Connection resets and dropped connections happen while the host starts.
        except (OSError, http.client.HTTPException) as err:
            error = err
        if time.monotonic() > deadline:
            fail(f"The function host did not accept the call: {error}")
        log(f"Function host not ready yet ({error}), retrying")
        time.sleep(15)


if __name__ == "__main__":
    invoke(sys.argv[1], sys.argv[2], os.environ["FUNCTION_MASTER_KEY"])
    time.sleep(RUN_WAIT)
    log("Done waiting for the function run")
