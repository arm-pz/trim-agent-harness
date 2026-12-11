# Shaped like mini-swe-agent environments/local.py: the timeout is a typed field.
class LocalEnvironmentConfig:
    cwd: str = ""
    timeout: int = 30


def execute(action, cwd="", *, timeout: int | None = None):
    return action
