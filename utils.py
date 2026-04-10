import json


def pretty_print(data):
    """Pretty print JSON data or other objects."""
    if isinstance(data, str):
        try:
            data = json.loads(data)
        except json.JSONDecodeError:
            print(data)
            return
    print(json.dumps(data, indent=2))
