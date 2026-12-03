import ssl


def create_tls_context() -> ssl.SSLContext:
    """Create a default TLS client context with certificate and hostname verification."""
    return ssl.create_default_context()
