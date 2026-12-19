"""Konstanten für AEB HA TLS Certificate Expiration."""
from datetime import timedelta

DOMAIN = "tls_expiration"
DEFAULT_PORT = 443
CONF_HOST = "host"
CONF_PORT = "port"
TIMEOUT = 10
UPDATE_INTERVAL = timedelta(hours=6)
