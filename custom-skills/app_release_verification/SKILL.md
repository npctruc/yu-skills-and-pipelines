# App Release Verification

## Test the build yourself before handoff

- Install and run the exact build you will hand over, on an emulator, a test device or a deployed test instance you control. A passing unit test suite is necessary and not sufficient, since backend and lifecycle defects survive green tests.

- Walk the core flows end to end as a first user would, including creating, editing and deleting the main object, granting and denying each permission, and reopening the app after killing it. Fix what you find and rerun the flow before reporting.

- Test a fresh install, an upgrade over the previous version and a reinstall after uninstall. A crash loop on reinstall or lost data on upgrade is a release blocker, not a detail for the user to discover.

- Verify every external integration against the outside system itself. Turn sync on, create data, and confirm it appears on the other side, then change it there and confirm it comes back. A toggle that flips without data moving is a silent failure.

- Read the crash and error logs from your own test run, and keep an in-app or exported log the user can send when something still breaks on their device. Report which flows you ran, on what, and what remains untested.

## Version and package the release

- Bump the version only when the change is real enough to name in the release notes. A version jump for a small fix teaches the user to distrust version numbers.

- Put the full release set in one folder per version, with every platform build, the release notes and checksums together, and tell the user that folder path. Scattered build files cost the user time on every release.

- Respect the build budget the user set, such as saving metered CI credit for the one platform that needs it and building the rest locally. Check the quota before starting a metered build, not after it fails.

- Keep signing identity and bundle identifiers stable across releases unless the user decides otherwise, and warn before any change that would break upgrades or sideload installs.

## Loop until it holds

- When the user sets an autonomous fix loop, repeat test, critique, fix and retest inside it without waiting for approval between rounds, and stop only for money, credentials, identity checks or a decision that is genuinely theirs.

- Bring in a second reviewer or model for critique when the user has set that up, sending text descriptions when images or files cannot be shared, and implement the points you both agree on.

- Report progress with concrete numbers, such as tests passed, flows verified and defects fixed, naming the build and device each number came from.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [GitHub](https://github.com/) for existing app code, test harnesses and release tooling to fork and adapt before building your own. Carry the exact capability you need into the search, and verify the licence and recent activity before adopting it.

## Alternatives for better results

- Add a regression test for every defect the user or your own run found, so the same crash cannot ship twice under a new version number.

- Keep a short manual checklist of the core flows beside the project and rerun it whole on each release, since automated tests rarely cover permissions, reinstall and real sync.
