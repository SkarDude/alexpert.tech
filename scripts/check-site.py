"""Smoke-test the static output without submitting the live contact form."""
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit


class Homepage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.assets = set()
        self.post_targets = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        ref = attrs.get({"img": "src", "script": "src", "link": "href"}.get(tag))
        if ref:
            url = urlsplit(urljoin("https://alexpert.tech/", ref))
            if url.netloc == "alexpert.tech" and url.path != "/":
                self.assets.add(unquote(url.path.lstrip("/")))
        if tag == "form" and attrs.get("method", "").lower() == "post":
            self.post_targets.add(attrs.get("action"))


def main():
    root = Path(sys.argv[1])
    page = Homepage()
    page.feed((root / "index.html").read_text(encoding="utf-8"))
    assert (root / "CNAME").read_text().strip() == "alexpert.tech"
    assert (root / "404.html").is_file()
    assert {"sidebar", "skills", "experience", "contact"} <= page.ids
    assert {"css/styles.css", "images/ALEXpert.png", "js/main.js", "index.xml"} <= page.assets
    missing = sorted(asset for asset in page.assets if not (root / asset).is_file())
    assert not missing, f"Missing homepage assets: {missing}"
    assert "https://formspree.io/f/xqknnkqe" in page.post_targets, "Contact form destination changed"
    print("Verified domain, 404 page, homepage sections, contact form destination, and local assets.")


if __name__ == "__main__":
    main()
