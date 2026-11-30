# Validation and package provenance

## Verified through GitHub during handoff preparation

- Resolved main to dcdc813c7ee2b5d6a5f9fa51599ab64d069aee37, source tree bc98ca31ddae39990b6adb7e5d95f554dd0530a2.
- The recursive source tree is complete (not truncated): 127 tracked files,
  1,576,211 bytes before handoff notes or ZIP compression.
- Fetched the code/data/configuration and source-health reports at that exact
  revision, not at a moving branch name.
- Latest production run 46527197021 completed successfully on 30 November 2026.
  Its job 142231243425 logs record 143 Python tests passing, 11 JavaScript tests
  passing, a successful production build and successful Pages publication.
- This scheduled workflow started from f6e53b0728e7b6fd8420be2ec6852e21579a0792.
  Collection committed the new data as dcdc813c7ee2b5d6a5f9fa51599ab64d069aee37; the workflow fetches current main
  before building. The generated data commit is not a new application feature.
- Latest full PR browser regression validation was #32's successful run
  45027013980 on 22 November. No later application-code change was found in the
  retrieved recent main history; later commits are generated data updates.
- No open PRs were returned.
- No .env file, installed dependencies, virtual environment, credential file or
  private runtime/browser state is part of the tracked source snapshot.
  .env.example is included as the repository's configuration template.

Evidence:
https://github.com/silviafernandes/pequenos-fins-de-semana/actions/runs/46527197021
https://github.com/silviafernandes/pequenos-fins-de-semana/actions/runs/45027013980
https://github.com/silviafernandes/pequenos-fins-de-semana/commit/dcdc813c7ee2b5d6a5f9fa51599ab64d069aee37

## Packaging limitations

The selected Cloud computer failed during startup with container_service_failed,
gateway_unavailable (HTTP 503). Therefore no new local build, test execution or
ZIP extraction was performed in this handoff task. The validation above is
verified recorded CI evidence, not a claim that tests were rerun locally.

The package is GitHub's automatic source archive for a separate, pinned handoff
commit. New handoff files are added on that branch; the 127 pre-existing source
files must retain their original blob identities. MANIFEST.json lists those
identities and verify_snapshot.py lets the recipient check them without a Git
checkout or third-party Python packages.

The ZIP does not carry the full .git database, uncommitted old-workspace edits,
original uploaded screenshots or the entire chat. It does contain the complete
committed source, assets, fixtures and data, plus a curated decision/history
summary. Clone the public repository for Git history and current work.

Event counts and source availability are time-sensitive. Most normal evidence
expires after 48 hours; PlayLab has its specifically bounded exception. The
handoff does not assert that every listed source is fully extracted, every
pending record is a future event, or any organiser still has vacancies.
