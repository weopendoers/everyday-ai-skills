---
name: use-canonical-oauth-callback
description: "Set up or review direct OAuth returns to a web app’s production domain, including when a minimum supported PWA version can safely retire a preview callback."
metadata:
  category: Release engineering
---

# Use a canonical OAuth callback

## Inputs

Identify the production origin, entry routes, provider, shipped build’s OAuth client, callback handler and token exchange. For migrations, include the legacy URI, installed builds, update controls, rollback options and data stored only on the old origin. Separate requested advice, local implementation and authorized external changes.

## Procedure

1. **Trace the sign-in.** Match the client’s registered redirect URI exactly across the authorization request, first callback and code exchange. Check scheme, host, port, path and trailing slash. An allowed JavaScript origin, working landing page or eventual production redirect alone cannot establish a match. Exclude codes, tokens, state values and secrets from evidence.
2. **Use the production domain from day one.** For new web apps, choose a fixed HTTPS callback there. Match the provider and both ends of the flow. A hosting alias needs no OAuth registration just for serving the deployment. During migration preserve the client, scopes and grant handling unless changing them separately. Read back registration before switching traffic.
3. **Keep the return bounded.** Bind the attempt to the initiating session with expiring, one-use state and PKCE where supported. Restore only approved internal routes. Reject mismatches and handle denial without exchanging a code. Exclude callback responses from caches and referrers, clear address-bar credentials and keep the callback out of offline navigation fallbacks.
4. **Define the minimum for sign-in.** Find the first build completing direct sign-in on every supported route. Record its display version and release sequence if available. Separate policy from enforcement. Trace which old clients can see an update prompt before leaving for the provider. Cached code may ignore a new minimum field. Providers may reject a removed URI before hosting redirects. Session renewal can bypass the callback.
5. **Decide whether the legacy path can retire.** For one user, check each device, browser profile and installed copy, including stale tabs and pending sign-ins. For wider rollouts, apply the agreed support policy and verify upgrades from retained builds. Check rollback targets. Keep the relay while supported clients depend on it, or plan explicit end of support with tested recovery. Preserve offline work, export and recovery. A storage compatibility bump can block upgrades. Redirecting the old host cannot move its local records.
6. **Prove the result within scope.** Test fresh sign-in, cancellation, retry and invalid state per route. Exercise relevant cached upgrades and rollback. Confirm the actual authorization request skips the preview host and exchange succeeds. Distinguish mocks, live routing probes and authorized fresh provider sign-in. When implementing, update release checks and user disclosures. Retire callbacks or forward old entry pages only as authorized, then recheck provider configuration and sign-in.

## Verdict

Report direct sign-in per route as verified, failed or unverified, with environment and decisive evidence. For migrations only, give the minimum supported build, actual enforcement and whether the old callback can retire. Name any remaining dependency and the recovery path.

## Example

A journal has one owner. Build 42 returns directly to `https://journal.example/oauth-return` from both entry routes. The laptop signs in successfully, but the phone runs build 41 and silently renews a session. Build 42 is the proposed sign-in minimum. Keep the legacy registration until the phone upgrades and completes a fresh sign-in, pending attempts finish and a compatible recovery build is available. Leave offline journal access intact.
