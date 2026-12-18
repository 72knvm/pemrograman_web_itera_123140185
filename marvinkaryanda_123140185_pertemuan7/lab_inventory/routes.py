"""URL Dispatch untuk kategori dan alat."""

def includeme(config):
    """Daftarkan lima operasi untuk setiap jenis data."""
    config.add_route("home", "/", request_method="GET")
    for resource in ("categories", "equipment"):
        collection = "/api/" + resource
        instance = collection + "/{id}"
        config.add_route(resource + "_list", collection, request_method="GET")
        config.add_route(resource + "_detail", instance, request_method="GET")
        config.add_route(resource + "_create", collection, request_method="POST")
        config.add_route(resource + "_update", instance, request_method="PUT")
        config.add_route(resource + "_delete", instance, request_method="DELETE")
