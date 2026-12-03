import yaml


def parse_yaml_config(yaml_text: str) -> dict:
    """Parse YAML safely using yaml.safe_load."""
    data = yaml.safe_load(yaml_text)
    if not isinstance(data, dict):
        raise ValueError("YAML config must be a mapping")
    return data
