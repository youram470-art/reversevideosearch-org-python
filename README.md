# reversevideosearch-org

Python metadata package for [reversevideosearch.org](https://reversevideosearch.org).

`reversevideosearch-org` gives Python scripts a stable metadata reference for
the Reverse Video Search website. It includes the public URL, blog content path,
Next.js app path, and source repository for publishing workflows.

## Installation

```bash
pip install reversevideosearch-org
```

## Usage

```python
from reversevideosearch_org import HOMEPAGE, get_site_info, hello

print(hello())
print(HOMEPAGE)
print(get_site_info())
```

## Site Metadata

- Website: https://reversevideosearch.org
- Local repository: `/Users/mac/Documents/code/reversevideo`
- Content path: `content/blog`
- Next.js app path: `src/app`
- Source: https://github.com/youram470-art/reversevideosearch-org-python

## License

MIT
