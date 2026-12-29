# Myst-Market Development Journal

## Purpose and scope

Myst-Market is a portfolio e-commerce application for magical, dangerous, and mildly questionable fantasy goods. The project combines a React and TypeScript client with a FastAPI backend, a SQLite database, Stripe test payments, Resend email integration, file-based product media, and a development dataset large enough to make the application feel like a real shop rather than a collection of isolated screens.

This journal reconstructs the project from May 27 through December 15, 2026. The main chronological source is the reachable history of the lowercase `dev` branch. The Git history contains 24 commits, beginning on May 31 and ending with the interface and implementation refactor on December 15. The ChatGPT and Copilot archives provide the surrounding context: early design discussions, questions about unfamiliar technologies, implementation decisions, debugging sessions, and changes in development workflow.

The sources do not all have the same evidentiary value. A committed change and the current source tree are evidence that something was implemented. A conversation is evidence of intent, exploration, or a proposed solution. Where those differ, this journal treats the source code and commit history as authoritative and describes the conversation as part of the reasoning process rather than as proof of a finished feature.

## 1. The idea: a memorable fantasy shop

The project began as a fake online shop for a portfolio. The first preserved design conversation, dated May 27, explored names for a store selling enchanted weapons, potions, relics, and other fantasy goods. The naming discussion moved through options such as Embervault, ManaMart, and MythMarket before settling on Myst-Market as the repository and product identity.

That initial choice shaped the rest of the project. A fantasy shop offered a practical way to demonstrate normal commerce workflows while giving the interface a distinctive subject matter. It could support product categories, rarity, sales, inventory, user accounts, reviews, carts, checkout, order history, administration, and media without requiring a real business domain. The fictional setting also made seeded data and product descriptions useful rather than merely decorative.

The project therefore started with a deliberately broad portfolio target: not only a catalogue, but a complete store-shaped system with a public customer experience and an administrative surface.

## 2. Repository and foundation: May 31 to June 9

### Initial repository and application structure

The first commit, `5b993fc4` on May 31, was the repository's initial commit. The next commit, `11377a52`, established the substantial initial structure: client, server, environment configuration, database directories, and 39 files with more than 4,300 inserted lines. `d98c10b0`, also on May 31, finished the first initialization pass.

The resulting architecture established the two halves of the application:

- `fastapi_server` for API routes, services, database access, migrations, authentication, payments, email, and tests.
- `react_client` for routes, pages, feature behavior, state, UI components, styling, unit tests, and end-to-end tests.

The early work also introduced the idea that the portfolio application should be developed like a real service. Configuration was moved into environment files, the application received a factory and startup lifecycle, and the codebase began separating application wiring from feature behavior.

### Logging, formatting, linting, and exception handling

The June 2 commit, `98e15211`, added logging, a linter, a formatter, and exception handling. This work is reflected in the project's early ChatGPT discussion about FastAPI exception handlers. The important conceptual step was learning that an exception handler is not another URL route: it is application-level behavior that catches and formats failures consistently.

The implementation evolved toward layered error handling. Expected application errors could be translated into controlled HTTP responses, while unexpected failures could be logged with traceback information and returned as a safe generic response. This became part of the backend's `app/api` and `app/core` responsibilities rather than being scattered through individual routes.

The June 6 commit, `eaed10bb`, continued the backend foundation with context-related work and a significant reshaping of existing files. This period was less about customer-visible features and more about understanding application boundaries: where configuration lives, how a request reaches a service, how a database session is made available, and how a failure can be observed without exposing implementation details to a user.

### Testing, themes, Stripe, migrations, and documentation

The June 7 commit, `17c88cc8`, added testing and themes. It was a large early investment in project discipline, introducing more than 1,600 lines while also removing and reshaping earlier code. The client began to acquire a coherent visual direction, while backend and frontend checks became part of the normal development loop.

The June 8 commit, `ff37b075`, brought in Stripe test-mode work, database migrations, and project documentation. The same day, merge commit `ca772a1c` recorded the first pull request merge. Alembic became the mechanism for evolving the schema, while Stripe was deliberately kept in test mode so checkout could be demonstrated without processing real payments.

The documentation that exists today preserves this operational intent. `documentation/README.md` describes virtual-environment setup, environment files, database migration, development seeding, backend tests, frontend checks, and Playwright. `documentation/packages.md` records the primary backend and frontend dependencies. These documents also show an early and continuing characteristic of the project: the code grew quickly, while documentation was updated in batches and sometimes lagged behind later refactors.

### Database models, migrations, and development data

The June 8 commit `e23256da` introduced the database models and migration work in earnest: 31 files and more than 1,200 inserted lines. The project moved from an application skeleton toward a relational domain model containing users, products, sales, items, orders, reviews, stock, addresses, payments, and related entities.

The June 9 commit `6dc97fb1` added development seeding. Seed data made it possible to test workflows with realistic relationships instead of hand-creating records for every run. This was particularly important for a shop application: products need categories and rarity, orders need users and addresses, reviews need products and users, and administration needs enough records to make search, pagination, and analytics meaningful.

The second June 9 commit, `bd4e110b`, established the first frontend modeling and component layer. Merge commit `33438b80` then recorded the completion of the design and scaffold branch. At the end of this foundation period, the project had a working architectural direction, a schema, development data, a frontend scaffold, test infrastructure, and the external-service boundaries needed for a larger feature build.

## 3. Customer features: July 7 to August 6

After the June foundation, development shifted from infrastructure to user workflows. The gap between the June 9 scaffold commit and the July 7 user-feature commit suggests a period of active implementation outside the small initial history, later captured in the feature commits and Copilot archives.

### Accounts and user workflows

`fe01b343`, committed July 7 as `User feature (#3)`, added the user feature in a very large change: 111 files, approximately 4,300 insertions, and 535 deletions. The application gained registration and login flows, account pages, profile updates, password-related flows, authentication state, and user-facing account behavior.

The user flow was not treated as a single form. It connected frontend routes and form state to backend authentication and user services, token handling, profile data, and order/review relationships. The later design document describes the intended account path: register or log in, set or reset a password through email, update profile information, view orders, and manage reviews.

During later development, the registration flow also acquired a pragmatic portfolio safeguard. The archived Copilot work records a registration bypass for development situations where Resend email delivery is unavailable. The backend still attempts the set-password email flow, but a configured email failure can return a usable development path. This was a useful example of adapting a production-shaped workflow to the constraints of a local demo without pretending that arbitrary email delivery is reliable.

### Products and sales

The July 13 commit, `f1e21951`, added the product feature: 86 files, nearly 3,000 insertions, and a substantial cleanup of earlier code. Product pages, product schemas, product queries, product media hooks, and the core shop display began to form a reusable feature boundary.

`72173aa5`, on July 14, fixed sales. Sales became first-class catalogue objects rather than only a display concern. Their date windows, discount percentages, product relationships, and detail views had to agree across the database, API, client schemas, and pricing behavior. This later mattered again in the admin analytics work, where sale metrics needed to count orders within the sale's active period rather than simply counting all related orders.

### Cart and checkout

`915b7d11`, on July 15, added the cart feature. Cart state was modeled separately from catalogue data and exposed through a client-side store. Products could be added, quantities adjusted, and cart contents carried into checkout.

`fb597f91`, on July 23, added checkout in a 42-file change with more than 1,400 insertions. Checkout joined several concerns that had previously been independent: cart item resolution, customer information, shipping address data, order creation, payment initiation, and success or failure navigation. The archived checkout discussions show the learning that accompanied this work. There were conversations about converting cart items into smaller summary payloads, about choosing plain transformation functions instead of over-engineered class methods, and about keeping the checkout state readable across multiple forms.

The final checkout shape supports both authenticated and guest-oriented paths, and the project uses Stripe test mode for payment. The current documentation tells users to use the standard Stripe test card number `4242 4242 4242 4242`. The checkout implementation is substantial, but the project still records payment idempotency as an unresolved bug, so the feature should be understood as a portfolio-ready test flow rather than a production payment system.

### Reviews and catalogue discovery

`17b8f52f`, on July 28, added reviews in 46 files and more than 1,500 insertions. Reviews were connected to product detail pages, user review management, schemas, services, and test coverage. The design target included viewing product reviews and managing personal reviews from the account flow.

`07e70521`, on August 6, added the catalogue feature. Catalogue discovery became more deliberate: search, sorting, filtering, featured products, popular products, newest products, most-sold products, product detail, and sale navigation all became part of the public shop experience.

The catalogue work also drove a reusable URL search-parameter system. The Copilot archive records an iterative design process around generic filters, accessor objects, serializers, URL synchronization, enum discriminators, and lookup maps for rendering filter controls. The final direction favored a shared hook and small field components, with the URL acting as the source of truth for catalogue state. That was a meaningful step from making one page work toward building reusable frontend infrastructure.

## 4. Administration: August 19

The August 19 commit, `5942df45`, is the largest conventional feature commit in the project: 89 files, more than 9,100 insertions, and 603 deletions. It added the admin feature and turned Myst-Market from a customer storefront into a two-sided application.

The administrative surface includes:

- A protected admin route area and admin app bar.
- Dashboard, order, product, sale, review, and user screens.
- Search and pagination for administrative collections.
- Product, sale, user, and order analytics.
- Product and sale editing and creation workflows.
- Order status changes and bulk operations.
- Performance and dashboard metrics.
- A generic search-parameter model reused across admin screens.

The Copilot record shows how this feature was built in layers. The API contracts and schemas were defined first, including response models such as product summaries, sale summaries, user analytics, order summaries, and performance analytics. The API routes were then written against a service boundary before all service modules existed. This let the route contract be reviewed independently from the database query implementation.

The service layer was subsequently split by domain. Shared concerns such as pagination, mutation application, and not-found behavior were extracted or standardized. The work also exposed real query problems: sale duration sorting was declared but initially missing, sale analytics needed to include sales with zero orders, and order counts and revenue had to be restricted to the sale's time window. These were corrected through focused service changes and tests.

The testing approach became more explicit here. Backend tests were written in the existing class-per-function style and failures were used to distinguish incorrect tests from actual service defects. For example, one test incorrectly expected a database `id` on the public `SaleSummary` schema, while another exposed a real bulk product patch bug. The frontend received intentionally minimal integration and end-to-end coverage: the stated priority was proving that the frontend and backend were connected and that the visible administrative state updated, while edge cases remained the responsibility of lower-level tests.

## 5. Media and generated catalogue assets: August 19 to November

The same August 19 feature wave added the media feature in commit `ac5942da`, dated August 20. It changed 52 files, adding nearly 3,000 lines. Media was not treated as an afterthought because the catalogue needed real product and sale imagery to look like a finished portfolio application.

### Media architecture

The media work introduced a backend media schema, service, API routes, storage behavior, cleanup, and bulk CSV operations. The intended storage layout was a root media directory with product and sale subdirectories. Uploaded filenames use generated names to avoid collisions. The backend supports direct file serving, associated media lookup, primary-media selection, deletion and cleanup, and product or sale media synchronization.

The feature went through several contract corrections. Incorrect product and sale upload routes were removed, batch retrieval contracts were renamed, and the selection logic was optimized to retrieve the chosen media row rather than repeatedly loading every related row. The bulk CSV implementation was first placed with admin code, then moved back into the media feature when ownership became clearer. That change is a small but instructive example of architectural refinement: the route was administrative, but the operation was fundamentally media synchronization.

The frontend received a media service, schemas, reusable media components, product and sale integration, carousel behavior, and tests. A `fileName` field was renamed to `mediaUrl`, resolver props were removed when the URL was already part of the contract, and media components were simplified. The archive records tests for media schemas, services, components, CSV import responses, carousel navigation, and product-card media loading.

### Product imagery and production seed data

The project later needed enough content to make the deployed portfolio experience convincing. The archived ChatGPT discussions compared PixelLab, ChatGPT image generation, and other options for producing a large set of consistent pixel-art fantasy inventory icons. The final direction was to use a consistent 128 by 128 pixel-art style, transparent backgrounds, common lighting, outlines, and padding. PixelLab's MCP workflow was discussed as a way to generate images in batches without writing a separate generation script.

This was not just an aesthetic decision. The project needed a repeatable relationship between product slugs, image filenames, media rows, and seeded products. The media feature and the seed data therefore became connected parts of the portfolio presentation.

The later production seeding work created JSON data for a substantial catalogue and related tables. The Copilot archive records production seed files for products, users, stock, orders, payments, reviews, and related data. A seed failure exposed a date conversion omission for `Stock.updated_at`; the loader was corrected to convert the string into a Python `date` before inserting into SQLite. This is a good example of why generated data still needs the same validation as hand-written application code.

## 6. Production preparation and the November pass

Commit `83ce1dcc`, on November 10, is a squashed change containing 635 files, more than 44,000 insertions, and more than 22,000 deletions. Its size indicates a major consolidation and production-preparation phase rather than one isolated feature. It brought together the accumulated frontend, backend, tests, assets, generated data, and structural changes.

Commit `2f655439`, on November 26, was titled `Production Ready` and changed 407 files with nearly 12,500 insertions. The phrase should be understood in portfolio terms: the project was being made demonstrable, buildable, seedable, and deployable, not certified as a hardened commercial store.

The November work included several practical improvements:

- A visible notice distinguishing the mock-data or demo experience from a live store.
- Development form autofill for login, registration, password, address, and checkout flows, with test and end-to-end environments kept separate.
- A visible Stripe test-card hint because Stripe-hosted card fields cannot be prefilled by React.
- More production seed data and media relationships.
- Additional test fixes and integration work.
- Preparation for frontend deployment to GitHub Pages, including Vite base-path reasoning and production build verification.

The archived deployment discussion clarified a major architectural constraint: GitHub Pages can host the Vite frontend but cannot run the FastAPI backend. That led to the distinction between static frontend deployment, the mock server implementation, and a future hosted API. This distinction is important to the current project state. A successful frontend build does not mean that the backend has been deployed.

## 7. The major refactor phase: the separate `Refactor` branch

The most consequential architectural work was not the final December commit in the lowercase `dev` history. It began on a separate branch named `Refactor` in late August, after the first complete set of customer and administrative features had exposed weaknesses in the original structure. The branch records the point where the project was deliberately reorganized around domain ownership rather than around the pages of the website.

The original frontend features were shaped around screens such as `admin`, `cart`, `catalogue`, `checkout`, `media`, `review`, `shop`, and `user`. That was understandable while building visible workflows, but it made the boundaries misleading. A page is a composition of several kinds of behavior. Checkout, for example, needs product or item data, order creation, authentication, address information, and payment behavior. Treating checkout as the domain boundary makes those responsibilities difficult to reuse elsewhere.

The refactor changed the intended domain features to `app`, `auth`, `item`, `media`, `order`, `product`, `review`, `sale`, and `user`. Pages were moved toward being route-specific compositions, while domain features were expected to own schemas, services, hooks, and reusable components. The archived August 27 conversation describes the reasoning directly: the user recognized that the first feature split had followed the main pages instead of the underlying business concepts and wanted to correct that before the application grew further.

### August 27: frontend structure and server boundary

Commit `97052a17`, dated August 27 and titled `refactor`, changed 30 files, adding 2,788 lines and removing 6. It was a substantial construction phase rather than a rename. The new structure introduced or expanded:

- Domain feature folders for app, auth, media, order, product, review, sale, and user behavior.
- A typed server contract under `react_client/src/interfaces/server.tsx`.
- An HTTP implementation and route table under `react_client/src/implementations/server/http`.
- Page compositions for the admin dashboard, orders, products, sales, and users.
- Shared UI areas for bars, cards, displays, formatting, menus, and modals.

The important decision was to put endpoint knowledge in the HTTP implementation instead of allowing every feature or page to know how requests were made. The interface became the stable port: features could request a product, create a review, retrieve orders, or update a user without depending directly on Axios or URL strings. This created room for another implementation, especially a mock server for a static portfolio deployment or isolated frontend development.

The migration was deliberately incremental and therefore difficult. The old `old_features` tree was kept as a behavioral reference while new features and pages were built. Existing behavior had to be copied or adapted without importing the old page-shaped modules into the new architecture. Contract changes then exposed stale signatures, missing exports, incorrect route names, review mutations missing their product identifier, and runtime-only import cycles that TypeScript did not always reveal. The archive shows repeated focused diagnostics and small repairs rather than one safe mechanical rename.

### August 31: database and seed restructuring

Commit `dd1d0705`, dated August 31 and titled `Refactor: db, seed`, changed 16 files, adding 1,336 lines and removing 422. It continued the same architectural correction on the backend and data layer:

- Order, product, media, review, sale, stock, and user models were updated.
- The separate `order_product.py` relationship was renamed to `item.py`.
- Category, rarity, and status model files were removed in favor of simpler static domain values where appropriate.
- The old `base_seed.py` was removed.
- `dev_seed.py` was substantially revised and `production_seed.py` was added.

This work mattered because the frontend refactor was not independent of the backend model. A new `item` domain, for example, needed to agree with the database relationship that represents products inside orders. Likewise, seed data had to reflect the new schema and remain useful for the catalogue, checkout, reviews, and admin screens. The refactor therefore included data ownership and repeatable environments, not just folders and imports.

The inspected Git refs contain the branch `Refactor`, but no branch named `Refactor 2.0` or a case variant. In other words, no `Refactor 2.0` branch was found in the inspected refs. The later history does contain another major round of structural work, so the user's memory of a second refactor phase corresponds well to the development story even though that exact branch name is not present in the inspected local and remote refs. The `Refactor` branch is separate from `origin/dev`: neither branch contains the other.

## 8. The interface and implementation refactor: November to December

The final commit in the recorded history is `da89b3b7`, dated December 15 and titled `Refactor: interfaces and implmentations`. It changed 216 files, removing 445 lines while adding only 103. This was not a new customer feature. It was a structural refactor intended to make the existing system easier to reason about and replace.

The current source reflects that final direction. The frontend contract is represented by `react_client/src/server/interface.ts`, which defines the typed `Server` surface and its domain contracts for the app, authentication, users, products, sales, reviews, items, orders, and related actions. `react_client/src/server/http/implementation.ts` is the concrete HTTP implementation that calls FastAPI. A mock implementation remains available in `react_client/src/server/mock/implementation.ts`, where local JSON and media assets are loaded and derived catalogue, review, order, analytics, and item-resolution data is assembled.

On the backend, the implementation boundary is expressed through application configuration and the database and media abstractions. The application factory in `fastapi_server/app/create_app.py` initializes configuration, logging, media, and database state, opens and closes a session during startup, registers middleware and exception handlers, configures Stripe and Resend, includes the API router, and disposes the database engine during shutdown.

The refactor also introduced or strengthened feature barrels and explicit exports on the frontend. The Copilot archive shows repeated work removing broad wildcard exports, eliminating self-import cycles, separating types from runtime values, and correcting imports so features depend on their public contracts without unnecessarily importing their own barrel. This is a sign of the project's maturation: the development problem shifted from adding screens to controlling dependency direction and public API shape.

The refactor was not entirely mechanical. It exposed stale assumptions and incomplete branches. For example, an unsupported mock implementation path was made explicit instead of leaving an undefined branch, and item/product import cycles were removed without changing the public behavior. The result is a clearer contract-driven architecture, although some documentation still describes older folder names and paths.

For the architectural evaluation, design decisions, lessons learned, workflow progression, verification, and current limitations, see [development-evaluation.md](development-evaluation.md).

## Appendix A: complete `dev` branch timeline

| Date | Commit | Subject | Change size |
| --- | --- | --- | --- |
| 2026-05-31 | `5b993fc4` | Initial commit | 2 files, 4 insertions |
| 2026-05-31 | `11377a52` | feat (myst-market): created structure, env, client, server, database | 39 files, 4,343 insertions |
| 2026-05-31 | `d98c10b0` | feat (myst-market): finished initialization | 11 files, 53 insertions, 30 deletions |
| 2026-06-02 | `98e15211` | feat (myst-market): logging, linter, formatter, exceptions | 15 files, 328 insertions, 26 deletions |
| 2026-06-06 | `eaed10bb` | feat (fastapi_server): context.py | 17 files, 235 insertions, 116 deletions |
| 2026-06-07 | `17c88cc8` | feat (myst-market): testing, themes | 32 files, 1,662 insertions, 388 deletions |
| 2026-06-08 | `ff37b075` | feat (myst-market): Stripe, Migrations, Docs | 15 files, 441 insertions, 56 deletions |
| 2026-06-08 | `ca772a1c` | Merge pull request #1 from RyanAzwraith/initilization | Merge commit |
| 2026-06-08 | `e23256da` | feat (fastapi_server/app/db): models, migration | 31 files, 1,276 insertions, 14 deletions |
| 2026-06-09 | `6dc97fb1` | feat (seeds): dev seeding | 12 files, 639 insertions, 495 deletions |
| 2026-06-09 | `bd4e110b` | feat (react_client): core modeling and components | 31 files, 605 insertions, 43 deletions |
| 2026-06-09 | `33438b80` | Merge pull request #2 from RyanAzwraith/Desgin-and-Scaffold | Merge commit |
| 2026-07-07 | `fe01b343` | User feature (#3) | 111 files, 4,304 insertions, 535 deletions |
| 2026-07-13 | `f1e21951` | Product feature | 86 files, 2,981 insertions, 939 deletions |
| 2026-07-14 | `72173aa5` | Fixed sales | 14 files, 115 insertions, 105 deletions |
| 2026-07-15 | `915b7d11` | Cart feature (#8) | 25 files, 629 insertions, 109 deletions |
| 2026-07-23 | `fb597f91` | Checkout Feature | 42 files, 1,452 insertions, 115 deletions |
| 2026-07-28 | `17b8f52f` | Reviews feature (#10) | 46 files, 1,545 insertions, 74 deletions |
| 2026-08-06 | `07e70521` | Catalogue Feature (#11) | 37 files, 1,604 insertions, 133 deletions |
| 2026-08-19 | `5942df45` | Admin feature (#13) | 89 files, 9,158 insertions, 603 deletions |
| 2026-08-20 | `ac5942da` | Media Feature (#14) | 52 files, 2,964 insertions, 294 deletions |
| 2026-11-10 | `83ce1dcc` | Squashed commit of the following | 635 files, 44,182 insertions, 22,003 deletions |
| 2026-11-26 | `2f655439` | Production Ready | 407 files, 12,478 insertions, 1,047 deletions |
| 2026-12-15 | `da89b3b7` | Refactor: interfaces and implmentations | 216 files, 103 insertions, 445 deletions |

## Appendix B: primary evidence sources

- Git history of the `dev` branch.
- `documentation/README.md` for setup, migration, seeding, tests, and deployment-related instructions.
- `documentation/design.md` for intended customer flows and interface/implementation architecture.
- `documentation/packages.md` for the dependency inventory.
- `documentation/ToDo.md` for completed phases, loose ends, and known bugs.
- `fastapi_server/app/create_app.py` and the current backend feature tree for application wiring and backend ownership.
- `react_client/src/server/interface.ts`, `react_client/src/server/http/implementation.ts`, and `react_client/src/server/mock/implementation.ts` for the final frontend server boundary.
- The archived ChatGPT sessions for the project concept, framework learning, deployment planning, and media-generation discussions.
- The archived Copilot sessions for implementation details, refactors, tests, diagnostics, seed data, media behavior, admin workflows, and production preparation.
