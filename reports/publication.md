# Private host publication

The target is TechSolvd/surveyos-reference. The shell could not connect to api.github.com and the connector returned 404. That response does not distinguish a missing private repository from missing permission. The signing environment also lacks the configured 1Password agent. No remote state is asserted here.

The accepted local history ends at 35a67b14c4fa775e36922362e0049894eed59aff. Preserve the original bundle separately. Its SHA-256 is 3493c196cfa69e0bf2349f49272a5b4bdd387747add979a3338e33761456aac1. The original SQLite SHA-256 is 25e7bd525aba7b12af90a925e42947d6510692f9f11f2412d9240d0ca61837ea. The baseline can be recovered directly with the following command inside the original clone.

```sh
git show 35a67b14c4fa775e36922362e0049894eed59aff:catalog/reference-catalog.sqlite3 > /tmp/reference-initial.sqlite3
```

## Authorized host procedure

Use the staged branch in this workspace. For a separate host, transfer the unchanged bundle and the binary patch together, then restore into a new directory.

```sh
git clone --branch research/federal-south-carolina surveyos-reference-research.bundle surveyos-host
cd surveyos-host
git apply --index ../surveyos-reference-verification.patch
```

Use the maintainer's normal Git identity and trusted SSH signing configuration with 1Password unlocked and the SSH public signing key registered with GitHub. Check the authenticated GitHub account has permission to create a private repository in TechSolvd and that the target is absent. From the staged root run

```sh
gh auth status
python3 scripts/publish.py --publish --create
```

If an authorized host has already provisioned an empty private target, omit --create. Running without either flag prepares signed local refs only. No signing identity is synthesized. The helper checks the initial branch and staging state, runs offline tests, signs three trees on a new root and verifies them against the configured public key. Only the newly signed bootstrap and feature histories are pushed. The archived research signatures are outside their ancestry. The repository must be private and empty for the initial push. The helper plans ten milestone issues and one consolidated PR closing the five first-round issues. It does not merge the PR or start later states. If publication fails after a partial remote change, inspect the remote before continuing. Never force-push or push the original branch or all refs.
