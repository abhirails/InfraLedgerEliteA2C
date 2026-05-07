"""
Robust multi-tenant domain resolution.

Uses tldextract for accurate subdomain extraction regardless
of domain complexity (e.g., api.tenant-a.mc.gov.in).

Falls back to simple splitting if tldextract is not installed,
so the system works in development without the dependency.
"""

import logging

logger = logging.getLogger(__name__)

# Well-known local hostnames that should never be treated as subdomains
_LOCAL_HOSTNAMES = frozenset({
    "localhost", "127.0.0.1", "0.0.0.0", "::1",
    "www", "api", "app", "admin",
})


def extract_tenant_subdomain(host: str) -> str | None:
    """
    Extract the tenant identifier from a host string.

    Examples:
        host="tenant-a.localhost"          → "tenant-a"
        host="tenant-a.localhost:8000"     → "tenant-a"
        host="api.tenant-a.mc.gov.in"      → "tenant-a"
        host="tenant-b.infraredger.com"    → "tenant-b"
        host="localhost"                    → None
        host="www.example.com"             → None
        host="127.0.0.1:8000"              → None

    Returns the tenant subdomain string, or None if no tenant
    subdomain could be identified.
    """
    if not host:
        return None

    # Strip port
    host = host.split(":")[0].strip().lower()

    if not host or host in _LOCAL_HOSTNAMES:
        return None

    # Try tldextract for robust parsing
    try:
        import tldextract
        result = tldextract.extract(host)

        # If no domain registered (e.g., "localhost"), fall back to simple split
        if not result.registered_domain:
            return _simple_extract(host)

        subdomain = result.subdomain
        if not subdomain:
            return None

        # Handle multi-level subdomains: "api.tenant-a.example.com"
        # subdomain = "api.tenant-a" → take the last part
        parts = subdomain.split(".")
        if not parts:
            return None

        # Skip well-known prefixes
        for prefix in ("api", "app", "www", "admin", "staging", "dev"):
            if parts[0] == prefix and len(parts) > 1:
                parts = parts[1:]
                break

        candidate = parts[0]
        if candidate in _LOCAL_HOSTNAMES:
            return None

        return candidate

    except ImportError:
        logger.debug("tldextract not installed, using simple subdomain extraction")
        return _simple_extract(host)


def _simple_extract(host: str) -> str | None:
    """
    Fallback subdomain extraction for development environments.
    Works for patterns like: tenant-a.localhost, tenant-b.localhost:8000
    """
    parts = host.split(".")
    if len(parts) < 2:
        return None

    candidate = parts[0].lower()
    if candidate in _LOCAL_HOSTNAMES:
        return None

    return candidate
