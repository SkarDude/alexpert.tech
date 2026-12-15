# alexpert.tech

Install [Hugo](https://gohugo.io/)

`git clone --recursive git@github.com:SkarDude/alexpert.tech.git`

## Build checks

GitHub Actions builds the Hugo site on pull requests and pushes to `master`.
The workflow pins Hugo 0.172.3, checks the built homepage and local assets, and
uploads the output as the `alexpert-site` artifact. Pull requests only build and do not publish.

For a local check with the same Hugo version:

```sh
hugo --minify --destination /tmp/alexpert-site
python3 scripts/check-site.py /tmp/alexpert-site
```

## Publishing

A successful build of the current `master` publishes to `master` of
`SkarDude/skardude.github.io`. GitHub Pages keeps serving `alexpert.tech` from
the existing publishing repository. The job verifies the source revision at
`https://alexpert.tech/build-sha.txt` after publishing.

One-time setup: add a dedicated write-enabled SSH deploy key to the publishing
repository and save its private half as the Actions secret
`ALEXPERT_PAGES_DEPLOY_KEY` in this source repository. Use a key created just
for this site. Pull request builds don't receive or use the deploy key.

Run the workflow manually from `master` if necessary. Do not use the old
`deploy.sh` script alongside Actions; it can overwrite a newer build.
For rollback, revert the affected change in this source repository to rebuild
and publish the last known-good version. No DNS or Pages settings change is
needed for this workflow.
