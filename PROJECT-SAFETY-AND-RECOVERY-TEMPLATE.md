# Project Safety And Recovery Adoption Template

Template for [Project Safety And Recovery Standard 1.0.0](PROJECT-SAFETY-AND-RECOVERY.md), issued 2026-12-28. This central copy is intentionally unfilled. Copy it into approved private project storage before adding sensitive operational details. Public project instructions should contain only a safe policy link; no private project registry or evidence is collected here.

## Adoption

| Field | Value |
| --- | --- |
| Project / private record owner | `<project and role>` |
| Review date and scope | `<date; environments/components reviewed>` |
| Reviewed standard | `1.0.0` |
| Exact central commit | `<full Git commit containing the reviewed standard>` |
| Pinned policy URL | `https://github.com/sgwoods/public/blob/<commit>/PROJECT-SAFETY-AND-RECOVERY.md` |
| Latest policy URL | `https://github.com/sgwoods/public/blob/main/PROJECT-SAFETY-AND-RECOVERY.md` |
| Adoption state | `<referenced / implementation in progress / verified for stated scope>` |
| Project/agent entry-point references | `<private or public-safe references as appropriate>` |
| Next review | `<date or trigger; owner>` |

Use **verified**, **open**, **unknown** or **not applicable** per requirement. Verified needs a dated, scoped receipt; not applicable needs a reason. An adopted policy with unresolved requirements is not a completed security or recovery audit.

| ID | Scope and status | Private evidence / date | Owner and next action |
| --- | --- | --- | --- |
| S1 inventory and authority | unknown | `<not yet checked>` | `<owner/action>` |
| S2 persistent restricted credentials | unknown | `<not yet checked>` | `<owner/action>` |
| S3 exposure and scan coverage | unknown | `<not yet checked>` | `<owner/action>` |
| S4 reviewed GitHub persistence | unknown | `<not yet checked>` | `<owner/action>` |
| S5 independent encrypted copies | unknown | `<not yet checked>` | `<owner/action>` |
| S6 independent tested recovery | unknown | `<not yet checked>` | `<owner/action>` |
| S7 stable operation and failure reporting | unknown | `<not yet checked>` | `<owner/action>` |
| S8 adoption and exceptions | unknown | `<not yet checked>` | `<owner/action>` |

## Value-Free Private Inventories

Never include a credential value, recovery identity, raw matched secret, reusable session data or unredacted diagnostic output. Even names/locations and scan scope may be sensitive; keep the filled tables private.

| Credential reference / purpose | Required? / environment / scope | Authoritative secret store / runtime consumer | Renewal, reauthorization and owner | Presence, permission and restart evidence |
| --- | --- | --- | --- | --- |
| `<reference only>` | `<required or optional>` | `<private reference>` | `<procedure reference>` | `<date/receipt or unknown>` |

| Required state | Authority / location | Backup and consistency method | Retention / restore procedure | Verified checkpoint and gaps |
| --- | --- | --- | --- | --- |
| `<code, originals, history, decisions, database, objects, external state>` | `<private reference>` | `<method/manifest>` | `<policy/runbook>` | `<dated evidence or unknown>` |

## Separate Operational Statuses

| Check | Last verified time / exact checkpoint | Evidence and limits |
| --- | --- | --- |
| Durable local save | unknown | `<receipt>` |
| Remote GitHub push and expected visibility | unknown | `<receipt>` |
| Source retrieval | unknown | `<receipt>` |
| Underlying source freshness | unknown | `<source as-of>` |
| Encrypted independent upload | unknown | `<assisted/automatic; destination failure domain>` |
| Actual stored ciphertext readback and hash | unknown | `<receipt>` |
| Isolated restore of required state | unknown | `<hashes/history/database/objects/tests>` |
| Key retrieved independently from vault | unknown | `<provenance and context; no identity value>` |
| Fresh-device/new-login vault access | unknown | `<receipt; separate from existing-session retrieval>` |
| Service restart and credential renewal | unknown | `<actual service and tested conditions>` |
| Scan scope and unavailable protections | unknown | `<tool/version, branches/history/artifacts, exclusions>` |
| Missed-run/off-machine notification | unknown | `<tested route and dependencies>` |

## Recovery And Operating Targets

| Decision | Agreed value / owner / date |
| --- | --- |
| Acceptable data-loss window | `<unset until chosen>` |
| Recovery-time target | `<unset until chosen>` |
| Backup schedule and retention | `<unset until chosen>` |
| Restore-drill and access-review cadence | `<unset until chosen>` |
| Alert route and off-machine coverage | `<unset until chosen>` |
| New-machine reauthorization and account recovery | `<runbook; tested/unknown>` |
| Full-machine and platform/Auth exclusions | `<explicit list>` |

## Open Work And Exceptions

| Stable work ID / requirement | Gap or justified exception | Owner / next action / due or review trigger | Completion evidence required |
| --- | --- | --- | --- |
| `<ID / S1-S8>` | `<redacted private description>` | `<owner/action/trigger>` | `<actual result; no inferred success>` |

Keep prior evidence and good backups until the approved retention policy permits removal. Record whether temporary plaintext restore material was removed under the project's procedure without claiming secure erasure. Finish each review with verified/open/unknown states and the exact owner steps still needed.

## Safe Entry-Point Reference

The following contains no project-specific operational details and may be adapted in a public project's README or AGENTS.md:

```text
Follow the Project Safety And Recovery Standard in sgwoods/public.
Latest: https://github.com/sgwoods/public/blob/main/PROJECT-SAFETY-AND-RECOVERY.md
Reviewed edition: version <version>, commit <full commit>, pinned link <URL>.
Keep the filled adoption record and operational evidence in approved private storage.
Existing project-specific approval and publication boundaries continue to apply.
```

## Reusable Project Prompt

```text
Adopt the Project Safety And Recovery Standard from sgwoods/public:
https://github.com/sgwoods/public/blob/main/PROJECT-SAFETY-AND-RECOVERY.md

Read this project's instructions and the standard. Confirm the reviewed version and exact central commit. Link the project and agent entry points to that edition, and adapt the central adoption template in approved private storage. Preserve unrelated work and use existing secret stores, runbooks and monitoring.

Review S1-S8 with value-free private inventories and dated, scoped evidence. Check restricted persistent credentials, relevant exposure/history/artifact coverage, correct GitHub persistence, independent encrypted backups, actual isolated restore with a separately retrieved vault key, restart/renewal and failure reporting. Keep existing-session vault retrieval separate from fresh-device access. Record missing coverage as unknown and known unfinished work as open.

Publish only generic policy references. Keep credential inventories, vault names, recovery locations, scan findings and receipts private. Do not put secret values in Git, chat, logs or artifacts. Complete safe documentation and checks within existing authorization; do not infer permission to rotate credentials, rewrite history, change sharing, deploy or install new schedulers.

Finish with the reviewed policy version/commit, changed files, validation, scoped adoption status and any remaining owner steps. A policy link alone must not be reported as compliance or proof that no secret has ever leaked.
```
