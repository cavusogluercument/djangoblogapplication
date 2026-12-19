# Modernization roadmap

The existing Django REST API and database migrations are retained. Work is isolated on `modernization-v1` until validation.

## Priorities

- Correct serializer fields and relation validation.
- Prevent anonymous access to drafts and enforce ownership on writes.
- Separate development and production settings; remove unconditional debug toolbar routes.
- Upgrade dependencies and add automated regression tests.
- Add a responsive React/TypeScript frontend with article browsing, search and author workflows.
- Add deployment configuration and verified screenshots.

No production readiness claim is made until tests pass.
