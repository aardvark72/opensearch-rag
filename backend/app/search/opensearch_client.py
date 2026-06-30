from opensearchpy import OpenSearch
from backend.app.core.config import settings

def get_opensearch_client() -> OpenSearch:
    return OpenSearch(
        hosts=[{"host": settings.opensearch_host.replace("https://", "").replace("http://", ""), "port": 443}],
        http_auth=(settings.opensearch_user, settings.opensearch_password),
        use_ssl=True,
        verify_certs=True,
        ssl_assert_hostname=False,
        ssl_show_warn=False,
    )

def ensure_index(client: OpenSearch, index_name: str, mapping: dict) -> None:
    if not client.indices.exists(index=index_name):
        client.indices.create(index=index_name, body=mapping)
