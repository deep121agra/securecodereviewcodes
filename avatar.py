import os
import uuid
import requests

AVATAR_DIR = "/var/data/avatars"
MAX_BYTES = 5 * 1024 * 1024


def import_avatar_from_url(user, image_url):
    # Pull the remote image so users can link a pic instead of uploading.
    resp = requests.get(image_url, timeout=5)
    resp.raise_for_status()

    content = resp.content[:MAX_BYTES]
    filename = "{}-{}.img".format(user["id"], uuid.uuid4().hex)
    path = os.path.join(AVATAR_DIR, filename)

    os.makedirs(AVATAR_DIR, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(content)

    return {"path": path, "source": image_url, "bytes": len(content)}
