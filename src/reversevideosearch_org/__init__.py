HOMEPAGE = "https://reversevideosearch.org"
DOCUMENTATION = "https://reversevideosearch.org/docs"
PACKAGE = "reversevideosearch-org"
REPOSITORY = "https://github.com/youram470-art/reversevideosearch-org-python"
LOCAL_REPOSITORY = "/Users/mac/Documents/code/reversevideo"
CONTENT_PATH = "content/blog"
APP_PATH = "src/app"


def hello() -> str:
    return "hello from reversevideosearch.org"


def get_site_info() -> dict:
    return {
        "name": "reversevideosearch.org",
        "homepage": HOMEPAGE,
        "documentation": DOCUMENTATION,
        "package": PACKAGE,
        "repository": REPOSITORY,
        "local_repository": LOCAL_REPOSITORY,
        "content_path": CONTENT_PATH,
        "app_path": APP_PATH,
    }
