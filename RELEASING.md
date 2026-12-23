# Releasing nornir_napalm

Publishing a GitHub release starts the [release workflow](.github/workflows/release.yaml).
This includes pre-releases. Pushing a tag or saving a draft does not publish to PyPI.

## One-time setup

1. In [GitHub environments](https://github.com/nornir-automation/nornir_napalm/settings/environments),
   select **New environment**, enter `pypi`, and select **Configure environment**.
2. Under **Deployment branches and tags**, choose **Selected branches and tags**.
   Add a **Tag** rule with the pattern `v*`. Leave branch rules empty.
   To require approval before upload, enable **Required reviewers**, select a
   maintainer or team, and save the protection rules.
3. As a PyPI project owner, open [Publishing for nornir-napalm](https://pypi.org/manage/project/nornir-napalm/settings/publishing/).
   Under **Add a new publisher**, select **GitHub** and enter the following values.

   | Field | Value |
   | --- | --- |
   | Owner | `nornir-automation` |
   | Repository name | `nornir_napalm` |
   | Workflow name | `release.yaml` |
   | Environment name | `pypi` |

4. Select **Add** and check that the publisher appears in the list. The publish
   job uses GitHub's OIDC identity. No PyPI API token or environment secret is needed.

## Publish a version

1. Update `version` in `pyproject.toml`, run `uv lock`, and date the release in
   [CHANGELOG.md](CHANGELOG.md). Run `make tests` and `make wheel`.
2. Merge the changes into `main` once CI passes. [Create a GitHub release](https://github.com/nornir-automation/nornir_napalm/releases/new)
   from the tested commit. Use `v` followed by the exact project version, for example
   `v0.7.0`. Copy the changelog entry into the release notes.
3. Publish the release. The build job checks the tag, builds the source distribution
   and wheel, and imports the installed wheel in isolation. Approve the `pypi`
   deployment if required. Only the publish job can request an OIDC token.
4. Verify that [PyPI](https://pypi.org/project/nornir-napalm/#files) lists both files
   for the new version. If a run fails, check PyPI before retrying. Re-run a transient
   failure before upload from GitHub Actions. If you need to replace a published
   distribution, release a new version.
