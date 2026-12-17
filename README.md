# CI/CD release practice

This tiny Python project lets you practice editing, testing, versioning, tagging, and publishing a GitHub release.

Run locally: `python -m unittest discover -v`

For the next release, change `app.py` and its test, update `__version__` and `CHANGELOG.md`, commit, then run:

```sh
git tag v0.2.0
git push origin main
git push origin v0.2.0
```

The tag runs tests, creates a ZIP artifact, and publishes a GitHub release. The tag's version must match `app.py`.
