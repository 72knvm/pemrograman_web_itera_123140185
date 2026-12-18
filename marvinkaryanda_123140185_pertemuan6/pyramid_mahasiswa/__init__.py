"""Application factory untuk REST API Pyramid."""

from pyramid.config import Configurator

from .db import database_url, make_session_factory


def main(global_config, **settings):
    """Konfigurasi akses database, URL Dispatch, dan tampilan JSON."""
    with Configurator(settings=settings) as config:
        config.registry.session_factory = make_session_factory(
            database_url(settings)
        )
        config.include(".routes")
        config.scan(".views")
        return config.make_wsgi_app()
