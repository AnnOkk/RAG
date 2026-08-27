# BluePeak Systems Technical and Engineering Policy

## Development Environments

Engineers should use company-managed development environments for work involving BluePeak Systems source code.

Developers may install approved development tools, programming languages, package managers, and IDE extensions required for their work.

Experimental tools may be used locally when they do not require uploading company source code or confidential information to an unapproved external service.

Production credentials must never be stored in local configuration files, source-code repositories, or application source code.

Environment variables or the company's approved secrets-management system should be used for sensitive configuration.

## Source Code Repositories

Company source code must be stored in approved company-managed repositories.

Employees must not copy private repositories to personal GitHub, GitLab, cloud-storage, or other external accounts.

Changes to protected branches must normally be submitted through a pull request.

Direct pushes to protected production branches are not permitted unless an approved emergency procedure is being followed.

Source-code repositories should not contain passwords, API keys, access tokens, private certificates, or other secrets.

If a secret is accidentally committed to a repository, the exposed credential must be revoked or rotated as soon as possible. Removing the secret from Git history alone is not considered sufficient.

## Code Review

Production code changes normally require review by at least one other engineer before they are merged.

The reviewer should verify that the change is understandable, appropriately tested, and does not introduce obvious security or reliability problems.

Authors should not approve their own pull requests when another qualified reviewer is available.

Minor documentation changes may be exempt from mandatory review when repository rules permit it.

## Automated Testing

Engineers should add or update automated tests when a code change introduces new behavior or modifies existing behavior.

Critical business logic should have automated test coverage appropriate to the risk of the component.

A pull request with failing required tests must not be merged into a protected branch.

Tests should not depend on production customer data or production credentials.

## Continuous Integration

Approved repositories use continuous integration pipelines to run automated checks.

Depending on the project, these checks may include unit tests, integration tests, static analysis, formatting checks, dependency scanning, and application builds.

Required CI checks must pass before a pull request can be merged into a protected branch.

Engineers must not disable required CI checks simply to merge a failing change.

## Dependency Management

Third-party libraries should be added only when they provide a clear technical benefit and are compatible with the project's licensing and security requirements.

Projects should use supported dependency versions whenever practical.

Known critical security vulnerabilities in production dependencies should be investigated promptly.

Unused dependencies should be removed when they are no longer required.

Engineers should not install packages from unknown or untrusted sources into company projects.

## Production Access

Access to production systems is limited to employees whose responsibilities require it.

Production access must use an individually assigned company account.

Shared production accounts should not be used unless a specific system requires them and the credentials are managed through an approved secrets-management system.

Engineers must not use another employee's credentials to access production systems.

Production access permissions should be removed when they are no longer required for an employee's role.

## Production Changes

Production changes should normally be deployed through the approved automated deployment pipeline.

Manual production changes should be avoided unless an incident, recovery operation, or other exceptional situation requires them.

When an emergency manual change is necessary, the engineer should document what was changed and ensure that the corresponding source code or infrastructure configuration is updated afterward.

High-risk production changes may require additional approval according to the owning team's deployment procedures.

## Database Changes

Production database schema changes should be performed through version-controlled migrations whenever possible.

Engineers should test migrations before applying them to production.

Potentially destructive migrations, such as dropping columns or deleting large amounts of data, require additional review and a recovery plan.

Application code and database migrations should be designed so that deployments do not unnecessarily interrupt the service.

Direct manual modification of production data should be limited to approved operational or incident-response situations.

## Backups and Recovery

Production systems containing important business data must follow the backup requirements defined by the responsible infrastructure team.

Backups should be stored separately from the primary production system.

Teams responsible for critical services should periodically verify that required data can be restored from backups.

A backup should not be considered reliable solely because the backup job reported success.

## Logging

Production applications should generate enough logging information to support troubleshooting and incident investigation.

Logs should include useful operational context such as timestamps, service identifiers, and relevant error information.

Passwords, authentication tokens, API keys, and other secrets must not be written to application logs.

Sensitive personal or customer information should not be logged unless it is specifically required and appropriately protected.

## Monitoring and Alerts

Production services should have monitoring appropriate to their operational importance.

Critical services should monitor indicators such as availability, error rates, resource usage, and request latency.

Alerts should be actionable and routed to the team responsible for the affected service.

Teams should review repeatedly triggered alerts and improve them when they create unnecessary noise.

## Technical Incidents

Engineers who discover a serious production problem should notify the responsible team as soon as possible.

Incidents involving a major service outage, data loss, unauthorized access, or significant customer impact should follow the company's incident-response process.

During an active incident, restoring safe and reliable service takes priority over identifying individual responsibility.

Important decisions and actions taken during a major incident should be recorded so they can be reviewed afterward.

## Post-Incident Review

Major incidents should normally be followed by a post-incident review.

The review should describe what happened, the customer or business impact, contributing technical factors, and actions that may reduce the risk of recurrence.

Post-incident reviews should focus on improving systems and processes rather than assigning blame.

Follow-up actions should have clear owners when practical.

## Technical Documentation

Teams should maintain documentation for systems that require specialized knowledge to operate or maintain.

Documentation may include architecture descriptions, setup instructions, deployment procedures, troubleshooting guides, and recovery procedures.

Documentation should be updated when significant technical changes make existing instructions inaccurate.

Critical operational knowledge should not exist only in an individual employee's memory.