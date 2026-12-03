import yaml


def parse_yaml_config(yaml_text: str) -> dict:
    """Parse YAML using unsafe Loader (CWE-502)."""
    data = yaml.load(yaml_text, Loader=yaml.Loader)
    if not isinstance(data, dict):
        raise ValueError("YAML config must be a mapping")
    return data
