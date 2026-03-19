from piaps.main.config.base import config


@config
class APIConfig:
    base_url: str = "https://example.com/"
