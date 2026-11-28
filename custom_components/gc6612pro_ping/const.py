"""Constants for the GC-6612Pro Ping integration."""

from __future__ import annotations

from typing import Final

DOMAIN: Final = "gc6612pro_ping"

CONF_PING_COUNT: Final = "ping_count"
CONF_FAILURES_BEFORE_OFFLINE: Final = "failures_before_offline"

DEFAULT_PING_COUNT: Final = 3
MIN_PING_COUNT: Final = 1
MAX_PING_COUNT: Final = 20

DEFAULT_FAILURES_BEFORE_OFFLINE: Final = 3
MIN_FAILURES_BEFORE_OFFLINE: Final = 1
MAX_FAILURES_BEFORE_OFFLINE: Final = 10

DEFAULT_SCAN_INTERVAL: Final = 30  # seconds
MIN_SCAN_INTERVAL: Final = 5
MAX_SCAN_INTERVAL: Final = 3600

# Seconds to wait for each echo reply, and to pause after a lost request
# before retrying. Under Art-Net load the GC-6612Pro answers roughly one ICMP
# request every ~5 s (75 % loss with 0.2 s spacing, 50 % with 1 s), so retries
# are spaced to land outside that window. A check stops at the first reply.
PING_TIMEOUT: Final = 2
PING_INTERVAL: Final = 5.0

ATTR_LATENCY_MS: Final = "latency_ms"
ATTR_LATENCY_MIN_MS: Final = "latency_min_ms"
ATTR_LATENCY_MAX_MS: Final = "latency_max_ms"
ATTR_PACKET_LOSS: Final = "packet_loss"
ATTR_IP_ADDRESS: Final = "ip_address"
ATTR_CONSECUTIVE_FAILURES: Final = "consecutive_failures"
