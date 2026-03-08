"""
Utility for loading configuration files and environment variables.
"""

import os
import yaml
from dotenv import load_dotenv


class ConfigLoader:

    def __init__(self, config_path="config/config.yaml"):

        # Load environment variables
        load_dotenv()

        self.config_path = config_path
        self.config = self._load_config()

    def _load_config(self):
        """
        Load YAML configuration file.
        """

        if not os.path.exists(self.config_path):
            raise FileNotFoundError(
                f"Config file not found: {self.config_path}"
            )

        with open(self.config_path, "r") as file:
            config = yaml.safe_load(file)

        return config

    def get(self, key, default=None):
        """
        Get config value.
        """

        return self.config.get(key, default)

    def get_api_key(self, key_name):
        """
        Retrieve API key from environment variables.
        """

        api_key = os.getenv(key_name)

        if not api_key:
            raise ValueError(f"{key_name} not found in environment variables")

        return api_key

    def get_config(self):
        """
        Return full config dictionary.
        """

        return self.config