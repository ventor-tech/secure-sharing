"""Application extensions."""


class RedisClient:
    """
    Lazily configured Redis client bound to a Flask application.

    Replaces the unmaintained flask-redis package. Attribute access is
    proxied to the underlying redis-py client, so callers keep using
    `redis.hgetall(...)`, `redis.expire(...)` and friends unchanged.

    The concrete client class comes from the `REDIS_PROVIDER` config value,
    which lets tests swap in fakeredis without touching this module.
    """

    def __init__(self):
        self._client = None

    def init_app(self, app):
        """
        Build the client from the app config and register it on the app.
        """
        provider_class = app.config.get('REDIS_PROVIDER')

        if provider_class is None:
            raise RuntimeError(
                'REDIS_PROVIDER is not configured. When using '
                'TestConfiguration make sure fakeredis is installed '
                '(pip install -r requirements-dev.txt).'
            )

        self._client = provider_class.from_url(app.config['REDIS_URL'])

        app.extensions['redis'] = self

        return self._client

    def __getattr__(self, name):
        client = self.__dict__.get('_client')

        if client is None:
            raise RuntimeError(
                'Redis client is not initialized. '
                'Call redis.init_app(app) first.'
            )

        return getattr(client, name)


redis = RedisClient()
