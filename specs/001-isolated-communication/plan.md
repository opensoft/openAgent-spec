# Feature 001 plan

1. Freeze the [interface matrix](interfaces.md). Reuse the AgentTower local client and server with a temporary registry. Only an explicit adapter path may resolve candidates.
2. Implement distinct Tower and Rooms database roles and versioned APIs. Commit the message and its delivery request together. Lock membership and current session generation through the reply commit.
3. Exercise an independent client and a real browser with synthetic identities in an isolated network. Include restart, takeover, lost-response, offline expiry and revocation cases.
4. Compare observed behavior against each [scenario](../../openspec/changes/establish-openagent-architecture/specs/collaboration-service/spec.md). Report remaining evidence gaps before considering a pilot.

Keep fixture identities and clocks outside the API. Do not merge, enable production access or archive on a structural test result.
