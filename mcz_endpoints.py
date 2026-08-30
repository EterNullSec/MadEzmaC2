#!/usr/bin/env python3
"""MadEzma C2 - list active ngrok tunnels.

Retrieves information about every active ngrok endpoint associated with
the configured API key (tunnel host, port, protocol, timestamps...).

Usage:
    python3 mcz_endpoints.py
    python3 mcz_endpoints.py --api-key <NGROK_API_KEY>
"""

import argparse
import json
import os
import sys

import requests

from madezma.banner import C, color, die, info, print_banner

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CONFIG = os.path.join(BASE_DIR, "config.json")

NGROK_API_URL = "https://api.ngrok.com/endpoints"


def load_api_key(config_path: str) -> str:
    api_key = os.environ.get("MADZMA_NGROK_API_KEY")
    if api_key:
        return api_key
    if os.path.exists(config_path):
        with open(config_path) as f:
            cfg = json.load(f)
        return cfg.get("ngrok", {}).get("api_key", "")
    return ""


def main() -> None:
    parser = argparse.ArgumentParser(description="MadEzma C2 - list active ngrok tunnels")
    parser.add_argument("--api-key", type=str, help="ngrok API key (overrides config.json)")
    parser.add_argument("--config", default=DEFAULT_CONFIG, help="path to config.json")
    args = parser.parse_args()

    print_banner()

    api_key = args.api_key or load_api_key(args.config)
    if not api_key or api_key.startswith("INSERT"):
        die("ngrok API key missing (use --api-key, config.json -> ngrok.api_key or MADZMA_NGROK_API_KEY)")

    headers = {"Authorization": f"Bearer {api_key}", "Ngrok-Version": "2"}
    response = requests.get(NGROK_API_URL, headers=headers)

    if response.status_code != 200:
        die(f"ngrok API error: {response.status_code} - {response.text}")

    endpoints = response.json().get("endpoints", [])
    if not endpoints:
        info("No active ngrok tunnels")
        return

    for endpoint in endpoints:
        print(color(f"Endpoint ID : {endpoint.get('id')}", C.CYAN))
        print(f"Created At  : {endpoint.get('created_at')}")
        print(f"Updated At  : {endpoint.get('updated_at')}")
        print(f"Public URL  : {endpoint.get('public_url')}")
        print(f"Protocol    : {endpoint.get('proto')}")
        print(color(f"Hostport    : {endpoint.get('hostport')}", C.GREEN))
        print(f"Type        : {endpoint.get('type')}")
        tunnel = endpoint.get("tunnel") or {}
        print(f"Tunnel ID   : {tunnel.get('id')}")
        print(f"Tunnel URI  : {tunnel.get('uri')}")
        print()


if __name__ == "__main__":
    main()


