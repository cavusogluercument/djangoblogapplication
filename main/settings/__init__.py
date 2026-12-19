from .base import *

env_name = config("ENV_NAME", default="dev")

if env_name == "prod":
    from .prod import *

elif env_name == "dev":
    from .dev import *
else:
    raise ValueError("ENV_NAME must be dev or prod")
