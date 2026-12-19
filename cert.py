"""Zertifikat abrufen (blockierend, im Executor aufrufen)."""
from __future__ import annotations

import socket
import ssl
from datetime import datetime, timezone

from cryptography import x509

from .const import TIMEOUT


def fetch_expiry(host: str, port: int) -> datetime:
    """Ablaufdatum (UTC) des vom Server präsentierten Zertifikats holen.

    Es wird bewusst nicht validiert (Chain, Hostname, Ablauf), damit auch
    abgelaufene oder selbstsignierte Zertifikate gelesen werden können.
    """
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    with socket.create_connection((host, port), timeout=TIMEOUT) as sock:
        with context.wrap_socket(sock, server_hostname=host) as tls:
            der = tls.getpeercert(binary_form=True)

    if not der:
        raise ssl.SSLError("Server hat kein Zertifikat geliefert")

    cert = x509.load_der_x509_certificate(der)
    not_after = getattr(cert, "not_valid_after_utc", None)
    if not_after is None:  # ältere cryptography-Versionen
        not_after = cert.not_valid_after.replace(tzinfo=timezone.utc)
    return not_after
