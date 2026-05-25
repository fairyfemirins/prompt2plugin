#!/usr/bin/env python3
"""
Prompt2Plugin: Convert natural language prompts into Claude plugin configurations.

Usage:
    echo "Create a plugin to fetch weather data from OpenWeatherMap" | python3 prompt2plugin.py
"""

import sys
import json
import yaml
import re
from typing import Dict, Any


def parse_prompt(prompt: str) -> Dict[str, Any]:
    """Extract plugin metadata from a natural language prompt."""
    # Default structure
    plugin = {
        "name": "unnamed_plugin",
        "description": "",
        "api": {
            "endpoint": "",
            "method": "GET",
            "parameters": {}
        }
    }

    # Extract name (e.g., "weather data" -> "weather_data")
    name_match = re.search(r"plugin to (?:fetch|get|create) ([a-zA-Z\s]+)", prompt, re.IGNORECASE)
    if name_match:
        plugin["name"] = name_match.group(1).strip().lower().replace(" ", "_")

    # Extract description
    plugin["description"] = prompt

    # Extract API endpoint (simplified for demo)
    api_match = re.search(r"from ([a-zA-Z0-9_\.\-]+)", prompt, re.IGNORECASE)
    if api_match:
        plugin["api"]["endpoint"] = f"https://api.{api_match.group(1).strip()}.com/data"

    return plugin


def validate_plugin(plugin: Dict[str, Any]) -> bool:
    """Validate the generated plugin configuration."""
    required_fields = ["name", "description", "api"]
    return all(field in plugin for field in required_fields)


def main():
    """Main entry point."""
    prompt = sys.stdin.read().strip()
    if not prompt:
        print("Error: No input prompt provided.", file=sys.stderr)
        sys.exit(1)

    plugin = parse_prompt(prompt)
    if not validate_plugin(plugin):
        print("Error: Invalid plugin configuration.", file=sys.stderr)
        sys.exit(1)

    # Output as YAML (default) or JSON
    if "--json" in sys.argv:
        print(json.dumps(plugin, indent=2))
    else:
        print(yaml.dump(plugin, sort_keys=False))


if __name__ == "__main__":
    main()