## Why

The RC1 communication rehearsal used synthetic responders. A pilot needs a separately packaged service, trusted binding checks and restricted protocol adapters. This change covers implementation and isolated testing only.

## What Changes

- Compose the existing RC1 service in an isolated container with private PostgreSQL and a fail-closed stop switch.
- Check independently supplied identity, enrollment, grant and proof records at each use.
- Connect one dedicated Codex App Server thread or one Claude Code channel through a bounded adapter with independent lease renewal.

## Capabilities

### New Capabilities

- `isolated-pilot-runtime` covers the pilot wrapper, verified participants and native protocol boundaries.

### Modified Capabilities

None. Preserve the preceding changes and the RC1 release.

## Impact

The code leg adds a companion package and synthetic isolation suite. No directory changes, new enrollment, public image, native session activation or live rollout.
