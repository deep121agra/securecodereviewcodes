Title: Server-Side Request Forgery (SSRF) in Avatar Import

Location: avatar.py → import_avatar_from_url() → line 7
          requests.get(image_url)

Vulnerability: User-supplied URL directly passed to requests.get()
               without validation. Attacker can supply internal URLs
               like http://169.254.169.254/latest/meta-data/ to access
               AWS metadata server.

Impact: Cloud IAM credentials leak via AWS metadata endpoint.
        Attacker gains full cloud access using stolen credentials.
        CVSS: High (8.1)

Fix: 1. Validate URL scheme — HTTPS only
     2. Block private IP ranges before fetch:
        127.x.x.x, 10.x.x.x, 192.168.x.x, 169.254.x.x
     3. Validate Content-Type after fetch — image/* only