import ipaddress
from typing import Dict, Any, List, Union

class NodeValidationError(ValueError):
    """Custom exception for Clash node validation errors."""
    pass

# Common Clash node types supported by Clash Core and Meta Core.
# This list can be extended based on specific needs of the project and supported protocols.
ALLOWED_NODE_TYPES: List[str] = [
    "ss", "ssr", "vmess", "trojan", "http", "socks5", "snell", "tuic", "hysteria2", "vless"
]

# Regex for basic hostname validation (not fully comprehensive but covers most cases).
# It allows for standard domain names and IPv