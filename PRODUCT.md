# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

The primary audience is newcomers using an AI agent to work with Rapadura.
They need to understand what they can do, connect the agent, give it a clear
task, and recognize when they must act themselves. When audience needs differ,
prioritize these newcomers.

Secondary audiences are members using the terminal directly, agents reading
machine-facing references, and organization staff or organizers using the
separate staff guides. Keep the terminal path available without making CLI
knowledge a prerequisite for understanding the agent path.

## Product Purpose

This product is Rapadura's documentation experience at
`https://agents.rapadura.net/docs/`, maintained in `rtio/rapadura-docs`.
It explains how to use the hosting platform; the platform implementation
lives separately in `rtio/rapadura`.

Help members connect the agent they already use, publish and manage static
hotsites, start from recipes, choose public profile and Explore visibility,
and recover when a task fails or access is refused. Staff guides explain
additional capabilities without presenting them as member entitlements.

Success means a person and their agent can find the relevant procedure,
understand its boundaries, complete the authorized task, and verify the
outcome or identify the human handoff. This is the intended outcome, not a
claim of measured onboarding performance.

## Positioning

These guides connect human instructions and agent-readable references for
Rapadura's community hosting workflows. A member can copy a bounded prompt
into their existing agent, follow the equivalent terminal procedure, or
consult the underlying Markdown and command references. Instructions preserve
Rapadura's actual ownership, grants, approval boundaries, and operation states.

## Operating Context

- Member guides are maintained in English and Brazilian Portuguese under
  `docs/en/` and `docs/pt/`. Shared technical references may be English-only;
  do not imply every page has a translated counterpart.
- People use their existing AI agents through the CLI, local MCP, or hosted
  MCP. GitHub sign-in, access requests, secret entry, and human decisions
  remain explicit handoffs where the procedure requires them.
- The site is Markdown built with MkDocs and a custom theme under `theme/`.
  It also serves raw Markdown, `skill.md`, `llms.txt`, setup instructions,
  API examples, and generated CLI references for agents and technical users.
- Update corresponding language guides alongside service behavior changes.
  Generate CLI references from the relevant service revision; do not invent
  commands from prose or stale examples.
- Repository maintenance and build checks are documented in `README.md`,
  `docs/documentation-maintenance.md`, and `scripts/check.sh`.

## Capabilities and Constraints

- Member documentation covers static hotsites on `rapadura.space`, version
  history and recovery, recipes, public profiles, Explore, custom domains,
  limits, and troubleshooting. A static hotsite does not run server-side code.
- Staff documentation has separate navigation under `docs/staff/`, a staff
  label, and search-engine exclusion. Container apps and community Laravel
  operations require the corresponding staff access and grants.
- Keep human identity, agent identity, site ownership, and delegated grants
  distinct. An agent's grant does not create access its person lacks.
- Copyable agent prompts must name the target, allowed actions and boundaries,
  human handoffs, required confirmations, and completion conditions. Follow
  `docs/documentation-maintenance.md` for the specific confirmation policy.
  Never request or expose secret values in an example.
- Distinguish a proposed, queued, approval-waiting, or held change from a
  verified live result. Report completion from the relevant operation or
  receipt, including its confirmed URL, version, revision, or error.
- Keep private operator runbooks, service contracts, and recipe source in
  their owning repository. Documentation visibility does not grant permission
  to perform an operation.
- Staff guides are publicly readable in the documentation server's source
  configuration. Reading does not grant access to staff operations. Keep
  permissioned API behavior distinct from public documentation delivery.

## Brand Commitments

Preserve the existing names: Rapadura Network, rapadura, and the PHP Com
Rapadura community affiliation. Use established feature names such as Explore,
recipes, and hotsites consistently with the source guides.

## Evidence on Hand

- `docs/index.md`, `docs/en/index.md`, and `docs/pt/index.md`: existing
  introductory content and task entry points.
- `docs/en/getting-started.md`, `docs/pt/comecando.md`, and the agent setup
  guides: onboarding procedures, prompts, commands, and illustrative output.
- `docs/agents.md`, `docs/setup.md`, `docs/skill.md`, `docs/llms.txt`,
  `docs/en/api-examples.md`, and `docs/cli/`: machine-facing references.
- `docs/staff/`: staff guides and generated staff CLI references.
- `docs/media/` and `theme/`: existing branded assets, agent icons, interface
  code, and localized interface labels.
- `scripts/validate.py`, the existing test suites, and
  `docs/documentation-maintenance.md`: validation rules and maintenance policy.

Examples and source code establish what is documented, not demonstrated live
acceptance. This init establishes no verified customer testimonials,
onboarding measurements, or accessibility certification; do not invent them.

## Product Principles

1. Start with the newcomer's task and provide a usable agent instruction.
2. Preserve direct terminal and machine-readable paths to the same workflows.
3. Make ownership, permissions, human decisions, and recovery steps explicit.
4. Keep corresponding language guides aligned with service behavior.
5. Treat verified outcomes as completion and state uncertainty when evidence
   is missing.

## Accessibility & Inclusion

Preserve English and Brazilian Portuguese navigation, clear language labels,
keyboard access, visible focus, the skip link, localized copy feedback, and
reduced-motion behavior already represented in the theme. Keep the reading
and task paths usable at desktop and phone widths.

These are existing implementation and maintenance expectations. A formal
accessibility conformance target has not been established in this init.
