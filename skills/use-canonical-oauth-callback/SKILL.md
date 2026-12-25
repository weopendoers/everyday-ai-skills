---
name: use-canonical-oauth-callback
description: "Set up or review direct OAuth returns to a web app’s production domain, including when a minimum supported PWA version can safely retire a preview callback."
metadata:
  category: Release engineering
---

# Use a canonical OAuth callback

## Inputs

Identify the production origin, entry routes, provider, OAuth client used by the shipped build, callback handler and token exchange. For migrations, identify the legacy URI, installed builds, update controls, rollback options and any data held only on the old origin. Separate requested advice, local implementation and authorized external changes.

## Procedure

1. **Trace the sign-in.** Compare the exact registered redirect URI for that client with the authorization request, the first callback reached and the URI sent at code exchange. Check scheme, host, port, path and trailing slash. An allowed JavaScript origin, a working landing page or an eventual redirect to production cannot establish this match. Keep codes, tokens, state values and secrets out of evidence.
2. **Use the production domain from day one.** For a new web app, choose a fixed HTTPS callback on that domain. Configure the provider and both ends of the flow consistently. A hosting alias needs no OAuth registration solely because it serves the deployment. For a migration, preserve the existing client, scopes and grant handling unless separately changing them. Read back the registration before switching traffic.
3. **Keep the return bounded.** Bind the attempt to the initiating session with expiring, one-use state and PKCE where supported. Restore only approved internal routes. Reject mismatches and handle denial without exchanging a code. Keep callback responses out of caches and referrers, clear credentials from the address bar and exclude the callback from offline navigation fallbacks.
4. **Define the minimum for sign-in.** Identify the first build that completes the direct flow on every supported route. Record its display version and release sequence if available. Distinguish a support policy from an enforced check. Trace which old clients can see an update prompt before leaving for the provider. Old cached code may ignore a new minimum field. Removing a registered URI can fail at the provider before any hosting redirect runs. Existing sessions may renew without testing the callback.
5. **Decide whether the legacy path can retire.** For a single user, verify each device, browser profile and installed copy, including stale tabs and any pending sign-ins. For a wider rollout, use the agreed support policy and verify the upgrade path from retained builds. Check rollback targets. Keep the relay available while supported clients still depend on it, or plan an explicit end of support with a tested way back. Preserve offline work, export and recovery. A storage compatibility bump can prevent upgrades. Redirecting an old host cannot move its local records.
6. **Prove the result within scope.** Test fresh sign-in, cancellation, retry and invalid state on each route. Exercise cached upgrades and rollback where relevant. Check that the actual authorization request skips the preview host and that the exchange succeeds. Separate mock tests, live routing probes and authorized fresh provider sign-in. Update release checks and user disclosures when implementing. Only retire a callback or forward old entry pages within the authorized scope, then recheck the provider configuration and sign-in.

## Verdict

Report direct sign-in per route as verified, failed or unverified, with the environment and decisive evidence. For a migration, give the minimum supported build, what actually enforces it and whether the old callback can retire. Name any remaining dependency and the recovery path. For a new app, skip migration decisions.

## Example

A journal has one owner. Build 42 returns directly to `https://journal.example/oauth-return` from both entry routes. The laptop signs in successfully, but the phone runs build 41 and silently renews a session. Build 42 is the proposed sign-in minimum. Keep the legacy registration until the phone upgrades and completes a fresh sign-in, pending attempts finish and a compatible recovery build is available. Leave offline journal access intact.
