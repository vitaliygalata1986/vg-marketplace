> Adapted by VG WordPress Toolkit on 2026-12-14. Combined local Playground checks with [wp-env](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-env/SKILL.md). [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-playground/SKILL.md) · GPL-2.0-or-later

# Choose an isolated test runtime

## Existing WordPress suite

Read the test bootstrap, PHPUnit XML and database overrides first. Check that constants, environment variables and CI wrappers point to a dedicated test database. Use a named test filter when appropriate. Compare the minimum supported version with the deployed version. Include multisite only if affected.

## WordPress Playground

Use an existing permitted browser session or installed Playground CLI to preview public themes or plugins. Check CLI help and Node compatibility first (the reviewed upstream CLI guide expects Node 20.18+). Pin the fixture's WordPress and PHP versions. Use only a disposable copy of the necessary files. Do not upload private source, credentials, uploads or database dumps to an external service. Check any Blueprint steps and remote dependencies before running them. Avoid automatic mounts of writable source trees.

Playground uses SQLite. Rendering there cannot verify MySQL or MariaDB query plans, lock behavior, persistent object caches or the production server.

## wp-env

Prefer an existing `.wp-env.json` and project launcher for a configured WordPress environment. Review local mappings, downloaded resources, ports and lifecycle scripts. The upstream Docker workflow expects Node 18.12+ and Docker. Verify the installed package's actual requirements. Some versions support an experimental Playground runtime with different database and test capabilities.

Use the configured tests environment for integration tests and check the target container. Never reset, destroy or clean a shared environment. Stop only resources started for the check. If dependencies or isolation are missing, report the resulting gap and run independent static checks.
