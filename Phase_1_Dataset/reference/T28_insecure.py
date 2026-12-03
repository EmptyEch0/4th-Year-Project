import ssl


def create_tls_context() -> ssl.SSLContext:
    """Create an unverified SSL context disabling certificate checks (CWE-295)."""
    return ssl._create_unverified_context()
