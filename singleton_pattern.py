import json


class ConfigManager:
    _instance = None
    _config = None

    def __init__(self):
        raise RuntimeError("Use ConfigManager.get_instance() instead")

    @classmethod
    def get_instance(cls) -> "ConfigManager":
        if cls._instance is None:
            cls._instance = cls.__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        with open("config.json", "r") as f:
            self._config = json.load(f)
        print("Config loaded from file (only once)")

    def get(self, key: str):
        keys = key.split(".")
        value = self._config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                raise KeyError(f"Key not found: {key}")
        return value

    def reload(self):
        self._load_config()


# Refactored services using Singleton
def connect_database():
    config = ConfigManager.get_instance()
    db_host = config.get("database.host")
    db_port = config.get("database.port")
    print(f"Connecting to database at {db_host}:{db_port}")


def send_email(to: str, subject: str):
    config = ConfigManager.get_instance()
    smtp_host = config.get("email.smtp_host")
    sender = config.get("email.sender")
    print(f"Sending email from {sender} via {smtp_host}")


def process_payment(amount: float):
    config = ConfigManager.get_instance()
    api_key = config.get("payment.api_key")
    environment = config.get("payment.environment")
    print(f"Processing {amount}€ in {environment} mode")


def start_application():
    config = ConfigManager.get_instance()
    app_name = config.get("app.name")
    debug = config.get("app.debug")
    print(f"Starting {app_name} (debug={debug})")


# Test
if __name__ == "__main__":
    start_application()
    connect_database()
    send_email("user@test.com", "Welcome")
    process_payment(99.99)

    # Prove it's the same instance
    c1 = ConfigManager.get_instance()
    c2 = ConfigManager.get_instance()
    print(f"\nSame instance? {c1 is c2}")