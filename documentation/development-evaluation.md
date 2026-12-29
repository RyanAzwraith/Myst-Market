# Myst-Market Development Evaluation

This document evaluates the architecture, design decisions, lessons, workflow, and current limitations described by the chronological story in [development-journal.md](development-journal.md). The journal's sections 1–8 explain what happened and when; this companion document reflects on what the project became and what was learned from building it.

## Current state

At the current endpoint, Myst-Market is a feature-based full-stack portfolio application.

### Backend

The FastAPI backend is organized around:

- Application creation, configuration, logging, middleware, dependencies, and exception handling.
- Feature modules for app, auth, user, product, sale, review, item, order, and media behavior.
- Database contracts, SQLite implementations, SQLAlchemy models, queries, migrations, and seed scripts.
- File-based media storage and media synchronization.
- Stripe test-mode payment integration and Resend-based email behavior.
- Unit and integration tests distributed across the feature areas.

### Frontend

The React frontend is organized around:

- An application shell and route composition.
- Feature modules containing schemas, services, components, and explicit public exports.
- Customer pages for catalogue, product and sale details, cart, checkout, account, orders, and reviews.
- Protected administrative pages for dashboards, users, products, sales, orders, and reviews.
- Typed HTTP and mock server implementations behind a shared frontend contract.
- Zustand, TanStack Query, Axios, Framer Motion, Recharts, Stripe React integrations, and shared UI utilities.
- Vitest and Testing Library unit/integration tests plus Playwright end-to-end suites.

### Data and presentation

The application has a meaningful development dataset, seeded relationships, product and sale media, pixel-art assets, test accounts, and enough catalogue variety to exercise filtering, searching, sales, checkout, reviews, and administration. That content work is part of the engineering story because it made the domain behaviors testable and made the portfolio presentation credible.

## 9. Design decisions that shaped the system

Several design decisions became clearer only after the project had enough features to put pressure on the original structure.

### Domain features instead of page features

The project moved from page-shaped areas to domain-shaped features because domain behavior needs to be reused across pages. Product data belongs to the product feature whether it appears in the catalogue, checkout, an admin editor, or an order. Pages now compose those capabilities for a route or workflow. This keeps page components readable and prevents a screen from becoming the owner of unrelated business rules.

### Contracts before concrete implementations

The server interface was chosen as a boundary before all implementations were complete. This made the expected operations visible and gave the HTTP adapter and mock adapter a common target. It also made mismatches useful: a type error could show that an implementation had drifted from the intended contract instead of allowing each caller to invent a slightly different response shape.

### HTTP and mock behavior behind one port

The HTTP implementation owns endpoint paths, request construction, and API translation. The mock implementation owns local JSON and media loading. The application selects an implementation through configuration, which supports a realistic backend-connected experience and a static or development-friendly experience without rewriting every feature. The mock server is not merely test data; it is part of the deployment strategy for a frontend that may be hosted separately from FastAPI.

### Backend interfaces and replaceable infrastructure

The backend follows the same principle for database and media behavior. Application creation wires concrete SQLite and file-storage implementations into the application, while feature code works through narrower contracts. This makes startup, shutdown, testing, and future infrastructure changes easier to reason about. It also prevents route handlers from becoming the place where database sessions, file paths, and external service configuration are all mixed together.

### Explicit exports and dependency direction

Feature barrels were made explicit instead of relying on broad wildcard exports. This gives each feature a deliberate public API and reduces accidental coupling. The refactor also separated type-only imports from runtime imports and removed self-import cycles. These decisions are less visible in the browser than a new page, but they directly affect whether the codebase can grow without turning every change into a global search.

### Seed data and media as engineering infrastructure

Seed data, product images, sale images, and deterministic relationships were treated as part of the application rather than as disposable demo decoration. They make search, filtering, sales, reviews, checkout, analytics, and media components testable. The production seed work also showed that generated content needs schema validation, date conversion, foreign-key ordering, and repeatable loading just like application code.

### Layered validation and pragmatic demo behavior

The project uses editor diagnostics, focused unit tests, backend service tests, frontend typechecks, production builds, and Playwright where the environment permits. It also accepts portfolio-specific compromises: Stripe remains in test mode, and the email flow has a development fallback when Resend is unavailable. These choices preserve a believable workflow while keeping external costs and deployment requirements manageable. They are documented limitations, not claims that the application is ready to process real commerce.

## 10. Lessons learned from the refactor

The longest and most instructive part of the project was restructuring working code. Adding a feature often permits a local solution; refactoring a growing application requires preserving behavior while changing ownership, imports, contracts, data relationships, tests, and documentation at the same time. The August branch captures that cost more accurately than the final small diff: 46 files across two commits, with more than 4,100 additions and more than 400 deletions, followed by months of consolidation.

The first lesson was that architecture is easier to design before feature pressure, but it is also easier to understand once real workflows expose its weaknesses. The initial page-based features were not wasted work. They revealed the actual domain concepts and showed where responsibilities were being duplicated or placed in the wrong layer.

The second lesson was that abstractions need a reason to exist. The server interface became valuable because both HTTP and mock implementations needed to satisfy it. Feature barrels became valuable when they controlled a real public surface. An abstraction that only renamed a file would have added ceremony; an abstraction that isolates endpoint paths, database access, or media storage reduces the amount of the system that must change together.

The third lesson was that passing type checks is not the same as proving runtime correctness. The refactor exposed cycles, stale field names, wrong route mappings, and incomplete mock behavior that required targeted searches and behavior checks. Conversely, some failures came from incorrect test assumptions rather than broken production code. The improved process was to classify the failure first, then change the smallest responsible layer.

The fourth lesson was that documentation is part of the architecture. The project accumulated folder moves, renamed modules, changed seed commands, and a second server implementation. Some documentation drifted because the code was changing faster than the notes. The journal itself is an attempt to repair that gap, but the longer-term improvement is to update setup and architecture documentation at the same time as structural changes.

## 11. Development workflow and learning progression

The archived conversations show a clear change in working style over the project lifetime.

At the beginning, questions focused on vocabulary and framework concepts: whether an exception handler was a route, what different FastAPI handlers did, how a React flex row wraps, and how to size a placeholder image. These questions were not distractions from development. They were how the project's basic mental models were built.

The next stage used examples and existing code as guides. The user repeatedly asked for one feature to follow the shape of another, such as using review services as a model for media services. This produced consistency across feature modules and reduced the need to invent every pattern from scratch.

By the admin and media features, the workflow had become contract-first and test-oriented. API routes were designed against schemas before services were finished. Service implementations were split by domain. Failures were inspected to determine whether the test or implementation was wrong. Frontend tests were divided by purpose: unit tests for focused behavior and end-to-end tests for connected workflows.

The later refactor shows a further shift toward dependency design. The work concentrated on typed interfaces, explicit exports, implementation selection, import cycles, public feature boundaries, and the difference between a type contract and a runtime value. The project was no longer only asking, "Does this page render?" It was asking, "Which layer owns this behavior, and what does the rest of the system need to know about it?"

The project also developed a more deliberate validation habit. The historical records contain editor diagnostics, focused tests, type checks, production builds, formatting checks, and Playwright attempts. At the same time, the records show why validation results need to be described carefully: a command that starts without returning a final result is not the same as a passing test suite, and a stale diagnostic is not necessarily a current source error.

## 12. Current verification and known limitations

The final investigation of the repository established the following current facts:

- The frontend typecheck passes.
- The frontend production build passes.
- Biome checks pass, with jsdom-related notices rather than blocking errors.
- The editor reported no current source errors during the final inspection.
- The backend contains 43 test files.
- The frontend contains 89 unit/integration test files and 9 Playwright suites.
- The full frontend Vitest invocation started but did not return a final result through the available execution environment, so it is not recorded here as passing.
- The documented backend test command currently has an import-path collection problem: `common_test.py` imports `fastapi_server.app...` while the documented command runs from inside `fastapi_server`. The test failure is recorded as an invocation/environment issue, not silently converted into a passing result.
- The Playwright suite was not run in the final verification pass.

The documentation also records remaining product and engineering work:

- Stripe payment idempotency.
- Avoiding recreation of the query client on every render.
- Preventing the cart from becoming stale after item resolution.
- Preserving leading zeros in postcodes.
- Stock updates.
- Better health reporting, loading, error, and form-required states.
- Address autocomplete, shipping fees, taxes, tracking, and review eligibility.
- Bulk deletion and richer date filtering.
- More complete performance periods and data-warehouse work.
- Additional optimization and styling polish.

These items do not erase the completed work. They define the boundary between a strong demonstration application and a production commerce system that would need further reliability, security, operations, and business rules.

## 13. Closing assessment

Myst-Market's development moved through three broad phases.

First came learning and foundation: naming the project, setting up the repository, creating the FastAPI and React applications, introducing configuration, logging, errors, migrations, tests, and seed data.

Second came feature construction: accounts, products, sales, carts, checkout, reviews, catalogue discovery, administration, and media. Each feature increased the number of relationships the system had to maintain, which in turn drove better schemas, services, tests, and reusable frontend components.

Third came consolidation: production data, media assets, deployment preparation, visible demo behavior, explicit interfaces, implementation selection, feature barrels, and dependency cleanup. The final architecture is more intentional than the initial scaffold because it reflects lessons learned while building real workflows rather than only designing them in advance.

The result is not a record of one uninterrupted plan. It is a record of a project learning its own shape. The Git history supplies the hard chronology. The source tree supplies the current truth. The AI conversations supply the questions, explanations, experiments, and debugging decisions that connect those two views. Together they show how Myst-Market grew from a portfolio idea into a substantial full-stack fantasy commerce application.
