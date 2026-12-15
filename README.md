# alexpert.tech

Install [Hugo](https://gohugo.io/)

`git clone --recursive git@github.com:SkarDude/alexpert.tech.git`

## Build checks

GitHub Actions builds the Hugo site on pull requests and pushes to `master`.
The workflow pins Hugo 0.172.3, checks the built homepage and local assets, and
uploads the output as the `alexpert-site` artifact. It does not publish.

For a local check with the same Hugo version:

```sh
hugo --minify --destination /tmp/alexpert-site
python3 scripts/check-site.py /tmp/alexpert-site
```

Production still uses the existing `public` submodule and the
`SkarDude/skardude.github.io` publishing repository. This build does not need to
clone the publishing repository or use deployment credentials.
