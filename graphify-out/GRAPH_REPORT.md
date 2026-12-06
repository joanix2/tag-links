# Graph Report - tag-links  (2026-12-06)

## Corpus Check
- 257 files · ~64,554 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 12, .example 3)

## Summary
- 2120 nodes · 4446 edges · 164 communities (132 shown, 32 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 368 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `68588110`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Tag
- cn
- LoginPage.tsx
- with
- TagRepository
- FileRepository
- api_token_controller.py
- tag_controller.py
- Button
- LinksList.tsx
- sidebar.tsx
- LinksView.tsx
- AppLayout.tsx
- kanban_graph.py
- TagCreate
- tests/conftest.py
- dependencies
- URLRepository
- hooks/use-toast.ts
- test_levenshtein.py
- UserRepository
- devDependencies
- with
- url_controller.py
- package.json
- react
- utils.ts
- upload_profile_picture
- user_controller.py
- .get
- App.tsx
- compilerOptions
- auth_controller.py
- url.py
- get_driver
- TokenData
- typing
- neo4j
- components.json
- compilerOptions
- carousel.tsx
- pagination.tsx
- run_tests.sh
- Agent Kanban — Instruction
- get_db
- form.tsx
- compilerOptions
- 🏷️ Tag Link
- MyLinks API Backend
- ProfileInformation
- chart.tsx
- command.tsx
- sheet.tsx
- Welcome to your Lovable project
- main.py
- backend
- volumes
- delete_account
- delete_relation
- healthcheck
- neo4j
- vite.config.ts
- breadcrumb.tsx
- drawer.tsx
- navigation-menu.tsx
- Migrations
- remove_tag_from_url
- frontend
- sonner.tsx
- Endpoints API
- docker-compose.yml
- scripts
- 📊 Modèle de Données
- image_service.py
- tailwindcss
- AuthContextType
- TODO.md
- board.yaml
- task_20261206_001_socle-tags-liens-popups-et-recherche-levenshtein.md
- mock-api.ts
- Conversation
- ontology.yaml
- test_ontology.py
- classes
- relations
- get
- task_20261206_002_liens-filtres-par-tags-et-recherche.md
- class-variance-authority
- PARENT_OF
- @radix-ui/react-aspect-ratio
- @radix-ui/react-collapsible
- Ontologie de MyLinks
- 007-1 007-1 Setup Agent Kanban et tickets du TODO.md
- Conversation
- clsx
- task_20261206_004_graphe-tris-fusion-de-tags-et-import-csv.md
- @hookform/resolvers@^3.9.0
- Conversation
- 006-3 006-3 Photos de profil servies sous /api/assets
- Conversation
- @radix-ui/react-menubar
- Conversation
- @radix-ui/react-progress
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- task_20261206_005_backlog-historique-du-todo-md.md
- Conversation
- 007 007 Fiabilisation : Kanban, Graphify, ontologie, linters et tests E2E
- @radix-ui/react-separator
- Conversation
- Conversation
- 007-3 007-3 Ontologie du projet (architecture/ontology.yaml)
- react-hook-form
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Conversation
- Exemples d'utilisation
- 🧪 Tests
- levenshtein.ts
- 💻 Développement Local
- 🧪 Tests
- 🚀 Déploiement
- Conversation
- deploy.sh
- Conversation
- d3
- @radix-ui/react-accordion
- @radix-ui/react-context-menu
- SidebarContext
- Agent Kanban — Memory
- react-day-picker
- @radix-ui/react-avatar
- @radix-ui/react-select

## God Nodes (most connected - your core abstractions)
1. `cn()` - 228 edges
2. `react` - 74 edges
3. `TagRepository` - 55 edges
4. `URLRepository` - 48 edges
5. `Button` - 48 edges
6. `UserRepository` - 40 edges
7. `005 005 Backlog historique du TODO.md` - 39 edges
8. `lucide-react` - 38 edges
9. `Tag` - 37 edges
10. `FileRepository` - 32 edges

## Surprising Connections (you probably didn't know these)
- `Règles` --references--> `TestKnownGaps`  [INFERRED]
  AGENTS.md → back/tests/e2e/test_user_journey.py
- `user` --references--> `URLRepository`  [INFERRED]
  .agentkanban/tasks/task_20261206_007-10_tests-repository-a-reecrire.md → back/src/repositories/url_repository.py
- `user` --references--> `TagRepository`  [INFERRED]
  .agentkanban/tasks/task_20261206_007-10_tests-repository-a-reecrire.md → back/src/repositories/tag_repository.py
- `user` --references--> `get_current_active_user()`  [INFERRED]
  .agentkanban/tasks/task_20261206_007-7_securiser-routes-sans-auth.md → back/src/auth.py
- `user` --references--> `TestKnownGaps`  [INFERRED]
  .agentkanban/tasks/task_20261206_007-7_securiser-routes-sans-auth.md → back/tests/e2e/test_user_journey.py

## Import Cycles
- 2-file cycle: `back/src/models/file.py -> back/src/models/user.py -> back/src/models/file.py`
- 2-file cycle: `back/src/models/url.py -> back/src/models/user.py -> back/src/models/url.py`

## Communities (164 total, 32 thin omitted)

### Community 0 - "Tag"
Cohesion: 0.09
Nodes (35): D3GraphCanvas(), D3GraphCanvasProps, GraphOverview(), GraphOverviewProps, StatItem(), StatItemProps, GraphView(), LinkDetails() (+27 more)

### Community 1 - "cn"
Cohesion: 0.08
Nodes (40): AccordionContent, AccordionItem, AccordionTrigger, AlertTitle, ContextMenuCheckboxItem, ContextMenuContent, ContextMenuItem, ContextMenuLabel (+32 more)

### Community 2 - "LoginPage.tsx"
Cohesion: 0.21
Nodes (18): ThemeSettings(), applyTheme(), handleSaveCustomColors(), handleThemeChange(), Alert, AlertDescription, alertVariants, Card (+10 more)

### Community 3 - "with"
Cohesion: 0.05
Nodes (50): defaults, name, runs-on, steps, run, defaults, env, name (+42 more)

### Community 4 - "TagRepository"
Cohesion: 0.09
Nodes (13): initialize_all_users_document_tags(), initialize_document_type_tags(), delete_tag(), get_tag(), get_tag_with_relations(), initialize_document_type_tags(), initialize_system_tags(), migrate_system_tags() (+5 more)

### Community 5 - "FileRepository"
Cohesion: 0.08
Nodes (19): add_tag_to_file(), create_file(), delete_file(), get_file(), get_file_repository(), get_file_with_tags(), get_files(), get_files_by_tag() (+11 more)

### Community 6 - "api_token_controller.py"
Cohesion: 0.09
Nodes (10): create_api_token(), delete_api_token(), get_token_repository(), list_api_tokens(), APIToken, Config, APITokenBase, APITokenCreate (+2 more)

### Community 7 - "tag_controller.py"
Cohesion: 0.08
Nodes (10): create_composed_of_relation(), create_parent_of_relation(), create_related_to_relation(), create_tag(), get_tag_repository(), get_tags(), merge_tags(), MergeTagsRequest (+2 more)

### Community 8 - "Button"
Cohesion: 0.08
Nodes (35): CSVUpload(), handleUpload(), parseCSV(), LinkForm(), APIToken, APITokensSection(), fetchTokens(), handleCreateToken() (+27 more)

### Community 9 - "LinksList.tsx"
Cohesion: 0.14
Nodes (22): LinksList(), isFavorite(), isShared(), DangerZone(), TagBadge(), TagBadgeProps, TagsList(), AlertDialogAction (+14 more)

### Community 10 - "sidebar.tsx"
Cohesion: 0.07
Nodes (29): Separator, Sidebar, SidebarContent, SidebarFooter, SidebarGroup, SidebarGroupAction, SidebarGroupContent, SidebarGroupLabel (+21 more)

### Community 11 - "LinksView.tsx"
Cohesion: 0.09
Nodes (19): CSVLinkData, CSVUploadProps, ImportError, UploadResult, DOCUMENT_TYPES, LinksView(), LinksViewProps, Sidebar() (+11 more)

### Community 12 - "AppLayout.tsx"
Cohesion: 0.07
Nodes (20): AppLayout(), AppLayoutProps, ProtectedRoute(), ProtectedRouteProps, Avatar, AvatarFallback, AvatarImage, API_ENDPOINTS (+12 more)

### Community 13 - "kanban_graph.py"
Cohesion: 0.06
Nodes (30): concurrency, cancel-in-progress, group, name, on, pull_request, push, workflow_dispatch (+22 more)

### Community 14 - "TagCreate"
Cohesion: 0.15
Nodes (7): TagBase, TagCreate, TagRelation, TagUpdate, TagWithRelations, Config, TestTagModels

### Community 15 - "tests/conftest.py"
Cohesion: 0.13
Nodes (6): add_custom_color_fields(), clean_db(), client(), test_db(), test_health_check(), test_root_endpoint()

### Community 16 - "dependencies"
Cohesion: 0.05
Nodes (40): dependencies, cmdk@^1.0.0, date-fns@^3.6.0, lucide-react@^0.462.0, @radix-ui/react-alert-dialog@^1.1.1, @radix-ui/react-dialog@^1.1.2, @radix-ui/react-dropdown-menu@^2.1.1, @radix-ui/react-hover-card@^1.1.1 (+32 more)

### Community 17 - "URLRepository"
Cohesion: 0.10
Nodes (6): get_link(), get_links_by_tag(), update_url(), URLWithTags, Config, URLRepository

### Community 18 - "hooks/use-toast.ts"
Cohesion: 0.11
Nodes (26): Toast, ToastAction, ToastActionElement, ToastClose, ToastDescription, ToastProps, ToastTitle, toastVariants (+18 more)

### Community 19 - "test_levenshtein.py"
Cohesion: 0.09
Nodes (13): search_urls(), levenshtein_distance(), levenshtein_similarity(), search_by_similarity(), test_levenshtein_distance_identical(), test_levenshtein_distance_multiple_edits(), test_levenshtein_distance_one_edit(), test_levenshtein_similarity() (+5 more)

### Community 20 - "UserRepository"
Cohesion: 0.11
Nodes (7): get_password_hash(), register(), create_user(), get_user(), get_user_with_content(), get_users(), UserRepository

### Community 21 - "devDependencies"
Cohesion: 0.08
Nodes (27): devDependencies, autoprefixer@^10.4.20, eslint@^9.9.0, @eslint/js@^9.9.0, eslint-plugin-react-hooks@^5.1.0-rc.0, eslint-plugin-react-refresh@^0.4.9, globals@^15.9.0, postcss@^8.4.47 (+19 more)

### Community 22 - "with"
Cohesion: 0.08
Nodes (25): concurrency, cancel-in-progress, group, runs-on, steps, env, VITE_API_URL, jobs (+17 more)

### Community 23 - "url_controller.py"
Cohesion: 0.14
Nodes (12): add_tag_to_url(), bulk_delete_urls(), bulk_import_urls(), BulkDeleteRequest, BulkDeleteResponse, BulkImportRequest, BulkImportResponse, CSVLinkImport (+4 more)

### Community 24 - "package.json"
Cohesion: 0.07
Nodes (28): embla-carousel-react@^8.3.0, input-otp@^1.2.4, @radix-ui/react-checkbox@^1.1.1, @radix-ui/react-label@^2.1.0, @radix-ui/react-navigation-menu@^1.2.0, @radix-ui/react-radio-group@^1.2.0, @radix-ui/react-toggle-group@^1.1.0, recharts@^2.12.7 (+20 more)

### Community 25 - "react"
Cohesion: 0.14
Nodes (11): SearchBar(), SearchBarProps, DEFAULT_COLORS, TagCreateForm(), TagCreateFormProps, TagSelector(), Badge(), BadgeProps (+3 more)

### Community 26 - "utils.ts"
Cohesion: 0.10
Nodes (13): HoverCardContent, InputOTP, InputOTPGroup, InputOTPSeparator, InputOTPSlot, PopoverContent, Progress, ScrollArea (+5 more)

### Community 27 - "upload_profile_picture"
Cohesion: 0.14
Nodes (5): delete_profile_picture(), update_user(), upload_profile_picture(), UserUpdate, ImageService

### Community 28 - "user_controller.py"
Cohesion: 0.17
Nodes (9): get_user_repository(), User, Config, UserBase, UserCreate, UserInDB, UserLogin, UserWithContent (+1 more)

### Community 29 - ".get"
Cohesion: 0.07
Nodes (20): 007-7 007-7 Sécuriser les routes sans authentification, agent, Conversation, user, alice(), bob(), Session, TestAccountDeletion (+12 more)

### Community 30 - "App.tsx"
Cohesion: 0.17
Nodes (9): App(), queryClient, AuthProvider(), signIn(), signUp(), DashboardPage(), NotFound(), ProfilePage() (+1 more)

### Community 31 - "compilerOptions"
Cohesion: 0.10
Nodes (20): compilerOptions, allowImportingTsExtensions, baseUrl, isolatedModules, jsx, lib, module, moduleDetection (+12 more)

### Community 32 - "auth_controller.py"
Cohesion: 0.12
Nodes (5): create_access_token(), Token, verify_password(), login(), read_users_me()

### Community 33 - "url.py"
Cohesion: 0.24
Nodes (8): create_url(), URL, Config, URLBase, URLCreate, URLUpdate, URLWithUser, Config

### Community 34 - "get_driver"
Cohesion: 0.10
Nodes (11): add_unique_constraint(), remove_duplicate_tags(), mark_system_tags(), remove_duplicate_tags(), get_user_from_api_token(), get_tag_repository(), get_user_repository(), get_tag_repository() (+3 more)

### Community 35 - "TokenData"
Cohesion: 0.15
Nodes (7): decode_access_token(), get_current_active_user(), get_current_user(), TokenData, get_url_ids(), get_urls(), PaginatedURLResponse

### Community 37 - "neo4j"
Cohesion: 0.12
Nodes (16): container_name, driver, environment, image, driver, networks, ports, restart (+8 more)

### Community 38 - "components.json"
Cohesion: 0.12
Nodes (16): aliases, components, hooks, lib, ui, utils, rsc, $schema (+8 more)

### Community 39 - "compilerOptions"
Cohesion: 0.12
Nodes (15): compilerOptions, allowImportingTsExtensions, isolatedModules, lib, module, moduleDetection, moduleResolution, noEmit (+7 more)

### Community 40 - "carousel.tsx"
Cohesion: 0.17
Nodes (13): Carousel, CarouselApi, CarouselContent, CarouselContext, CarouselContextProps, CarouselItem, CarouselNext, CarouselOptions (+5 more)

### Community 41 - "pagination.tsx"
Cohesion: 0.24
Nodes (9): ButtonProps, Pagination(), PaginationContent, PaginationEllipsis(), PaginationItem, PaginationLink(), PaginationLinkProps, PaginationNext() (+1 more)

### Community 42 - "run_tests.sh"
Cohesion: 0.47
Nodes (12): check_neo4j(), cleanup(), main(), print_error(), print_info(), print_success(), print_warning(), run_tests() (+4 more)

### Community 43 - "Agent Kanban — Instruction"
Cohesion: 0.17
Nodes (11): Agent Kanban — Instruction, Command Verbs, implement, Memory, plan, Task Directory Structure, Task File Format, Technical Document (+3 more)

### Community 45 - "form.tsx"
Cohesion: 0.23
Nodes (10): FormControl, FormDescription, FormFieldContext, FormFieldContextValue, FormItem, FormItemContext, FormItemContextValue, FormLabel (+2 more)

### Community 46 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, allowJs, baseUrl, noImplicitAny, noUnusedLocals, noUnusedParameters, paths, skipLibCheck (+3 more)

### Community 47 - "🏷️ Tag Link"
Cohesion: 0.17
Nodes (12): 🏗️ Architecture, 👥 Auteurs, Backend, 🤝 Contribution, 📚 Documentation, 🌟 Fonctionnalités, Frontend, 📄 Licence (+4 more)

### Community 48 - "MyLinks API Backend"
Cohesion: 0.18
Nodes (11): 🎯 Architecture, Architecture MVC, Configuration Neo4j avec Docker, Installation, Installation du projet, Lancement, MyLinks API Backend, Prérequis (+3 more)

### Community 49 - "ProfileInformation"
Cohesion: 0.22
Nodes (4): ProfileInformation(), handleDrop(), handleFileInputChange(), handleProfilePictureUpload()

### Community 50 - "chart.tsx"
Cohesion: 0.27
Nodes (10): ChartConfig, ChartContainer, ChartContext, ChartContextProps, ChartLegendContent, ChartStyle(), ChartTooltipContent, getPayloadConfigFromPayload() (+2 more)

### Community 51 - "command.tsx"
Cohesion: 0.20
Nodes (10): Command, CommandDialog(), CommandDialogProps, CommandEmpty, CommandGroup, CommandInput, CommandItem, CommandList (+2 more)

### Community 52 - "sheet.tsx"
Cohesion: 0.28
Nodes (8): SheetContent, SheetContentProps, SheetDescription, SheetFooter(), SheetHeader(), SheetOverlay, SheetTitle, sheetVariants

### Community 53 - "Welcome to your Lovable project"
Cohesion: 0.22
Nodes (6): Can I connect a custom domain to my Lovable project?, How can I deploy this project?, How can I edit this code?, Project info, Welcome to your Lovable project, What technologies are used for this project?

### Community 54 - "main.py"
Cohesion: 0.11
Nodes (7): health_check(), lifespan(), read_root(), get_settings(), Settings, Config, init_constraints()

### Community 55 - "backend"
Cohesion: 0.22
Nodes (9): container_name, depends_on, environment, networks, ports, restart, neo4j, condition (+1 more)

### Community 56 - "volumes"
Cohesion: 0.22
Nodes (9): driver, driver, driver, driver, volumes, neo4j_data, neo4j_import, neo4j_logs (+1 more)

### Community 59 - "healthcheck"
Cohesion: 0.54
Nodes (8): healthcheck, healthcheck, interval, retries, start_period, test, timeout, healthcheck

### Community 60 - "neo4j"
Cohesion: 0.25
Nodes (8): container_name, environment, image, ports, restart, neo4j, networks, volumes

### Community 61 - "vite.config.ts"
Cohesion: 0.25
Nodes (6): lovable-tagger@^1.1.7, vite@^5.4.1, @vitejs/plugin-react-swc@^3.5.0, lovable-tagger, vite, @vitejs/plugin-react-swc

### Community 62 - "breadcrumb.tsx"
Cohesion: 0.20
Nodes (9): @radix-ui/react-slot@^1.1.0, Breadcrumb, BreadcrumbEllipsis(), BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, BreadcrumbSeparator() (+1 more)

### Community 63 - "drawer.tsx"
Cohesion: 0.29
Nodes (6): DrawerContent, DrawerDescription, DrawerFooter(), DrawerHeader(), DrawerOverlay, DrawerTitle

### Community 64 - "navigation-menu.tsx"
Cohesion: 0.32
Nodes (7): NavigationMenu, NavigationMenuContent, NavigationMenuIndicator, NavigationMenuList, NavigationMenuTrigger, navigationMenuTriggerStyle, NavigationMenuViewport

### Community 65 - "Migrations"
Cohesion: 0.29
Nodes (6): 1. Cleanup Tags (`cleanup_tags.py`), 2. Add Unique Constraint (`add_unique_constraint_tags.py`), Available Migrations, Migration Order, Migrations, Troubleshooting

### Community 67 - "frontend"
Cohesion: 0.18
Nodes (12): build, args, context, dockerfile, build, container_name, depends_on, environment (+4 more)

### Community 68 - "sonner.tsx"
Cohesion: 0.29
Nodes (6): next-themes@^0.3.0, sonner@^1.5.0, Toaster(), ToasterProps, next-themes, sonner

### Community 69 - "Endpoints API"
Cohesion: 0.33
Nodes (6): Endpoints API, Relations entre Tags, Santé, Tags, Tags et URLs, URLs

### Community 70 - "docker-compose.yml"
Cohesion: 0.20
Nodes (9): 007-8 007-8 Corriger les healthchecks Docker du backend, agent, Conversation, user, networks, tag-link-network, services, driver (+1 more)

### Community 71 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, build:dev, dev, lint, preview, test:e2e, typecheck

### Community 72 - "📊 Modèle de Données"
Cohesion: 0.40
Nodes (5): 📄 File (Fichier), 📊 Modèle de Données, 📌 Tag, 🔗 URL, 👤 User (Utilisateur)

### Community 74 - "tailwindcss"
Cohesion: 0.40
Nodes (4): tailwindcss-animate@^1.0.7, tailwindcss@^3.4.11, tailwindcss, tailwindcss-animate

### Community 76 - "TODO.md"
Cohesion: 0.13
Nodes (16): 003-1 003-1 changer le logo de l'app, agent, Conversation, user, 003-2 003-2 créer le dockerfile, docker compose, docker ingnore, agent, Conversation, user (+8 more)

### Community 77 - "board.yaml"
Cohesion: 0.50
Nodes (3): labels, lanes, users

### Community 78 - "task_20261206_001_socle-tags-liens-popups-et-recherche-levenshtein.md"
Cohesion: 0.06
Nodes (32): 001-1 001-1 quand je click sur tag-link revnir à la page d'acceuil, agent, Conversation, user, 001-2 001-2 créer une popup, agent, Conversation, user (+24 more)

### Community 79 - "mock-api.ts"
Cohesion: 0.22
Nodes (10): json(), LINKS, mockApi(), Options, page_of(), signIn(), TAGS, USER (+2 more)

### Community 80 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 81 - "ontology.yaml"
Cohesion: 0.13
Nodes (14): constraints, enforced_by, id, statement, gaps, id, statement, status (+6 more)

### Community 83 - "classes"
Cohesion: 0.07
Nodes (27): description, model, private_properties, properties, classes, APIToken, File, Tag (+19 more)

### Community 84 - "relations"
Cohesion: 0.12
Nodes (17): description, from, to, description, from, to, description, from (+9 more)

### Community 85 - "get"
Cohesion: 0.25
Nodes (4): get_url(), get_url_with_tags(), get_urls_by_tag(), get_urls_by_user()

### Community 86 - "task_20261206_002_liens-filtres-par-tags-et-recherche.md"
Cohesion: 0.08
Nodes (24): 002-1 002-1 je veux pouvoir créer les liens, agent, Conversation, user, 002-2 002-2 Liens : les supprimer, agent, Conversation, user (+16 more)

### Community 87 - "class-variance-authority"
Cohesion: 0.33
Nodes (7): class-variance-authority@^0.7.1, ToggleGroup, ToggleGroupContext, ToggleGroupItem, Toggle, toggleVariants, class-variance-authority

### Community 88 - "PARENT_OF"
Cohesion: 0.50
Nodes (4): description, from, to, PARENT_OF

### Community 91 - "Ontologie de MyLinks"
Cohesion: 0.33
Nodes (6): Classes, Graphe, Interroger le graphe du code, Ontologie de MyLinks, Règles, Écarts connus

### Community 92 - "007-1 007-1 Setup Agent Kanban et tickets du TODO.md"
Cohesion: 0.13
Nodes (13): 007-1 007-1 Setup Agent Kanban et tickets du TODO.md, agent, Conversation, user, Agent Kanban, Commandes, MyLinks (tag-links) — guide pour les agents, Règles (+5 more)

### Community 93 - "Conversation"
Cohesion: 0.50
Nodes (4): agent, Conversation, user, resetPassword()

### Community 95 - "task_20261206_004_graphe-tris-fusion-de-tags-et-import-csv.md"
Cohesion: 0.06
Nodes (32): 004-1 004-1 visualisation sous la forme d'un graphe, agent, Conversation, user, 004-2 004-2 tris par date, agent, Conversation, user (+24 more)

### Community 97 - "Conversation"
Cohesion: 0.67
Nodes (3): agent, Conversation, user

### Community 98 - "006-3 006-3 Photos de profil servies sous /api/assets"
Cohesion: 0.18
Nodes (15): 006-1 006-1 URL de l'API du front vers mylinks.fun, 006-2 006-2 Workflow de déploiement par docker compose, agent, Conversation, user, 006-3 006-3 Photos de profil servies sous /api/assets, 006-4 006-4 Renseigner les secrets GitHub Actions, agent (+7 more)

### Community 99 - "Conversation"
Cohesion: 0.67
Nodes (3): agent, Conversation, user

### Community 101 - "Conversation"
Cohesion: 0.67
Nodes (3): agent, Conversation, user

### Community 103 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-10 005-10 Augmenter la limite des liens : pour la récupération des tags et des url, la limi…, agent, Conversation, user

### Community 104 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-11 005-11 corriger la suppression des token api + lien avec le user, agent, Conversation, user

### Community 105 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-12 005-12 fix merge : lors du merge de deux tags et de la création d'un nouveau tag, des do…, agent, Conversation, user

### Community 106 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-13 005-13 lors de la recherche d'urls par tags, il faut rajouter un boutton pour savoir que…, agent, Conversation, user

### Community 107 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-14 005-14 bouton OR/AND carré entre le + et la barre de recherche, choix persistant dans le…, agent, Conversation, user

### Community 108 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-15 005-15 persistance du paramètre, agent, Conversation, user

### Community 109 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-16 005-16 bouton de recherche favoris et et partage et type, agent, Conversation, user

### Community 110 - "task_20261206_005_backlog-historique-du-todo-md.md"
Cohesion: 0.07
Nodes (28): 005-17 005-17 Photo de profile, agent, Conversation, user, 005-19 005-19 choix d'un theme de couleur dans le profile (color picker), agent, Conversation, user (+20 more)

### Community 111 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-18 005-18 espace entre les tags, agent, Conversation, user

### Community 112 - "007 007 Fiabilisation : Kanban, Graphify, ontologie, linters et tests E2E"
Cohesion: 0.26
Nodes (11): 007-10 007-10 Réécrire les tests de la couche repository, agent, Conversation, user, 007-4 007-4 Linters : ruff (back), eslint et tsc (front), agent, Conversation, user (+3 more)

### Community 114 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-20 005-20 ajoute un mode non éditable/non visible pour les tags, ce sont pour les tags spéc…, agent, Conversation, user

### Community 115 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-21 005-21 créer des tags à l'ajout de liens, agent, Conversation, user

### Community 116 - "007-3 007-3 Ontologie du projet (architecture/ontology.yaml)"
Cohesion: 0.22
Nodes (8): 007-2 007-2 Installer Graphify et générer le graphe du code, agent, Conversation, user, 007-3 007-3 Ontologie du projet (architecture/ontology.yaml), agent, Conversation, user

### Community 118 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-24 005-24 fix profile picture, agent, Conversation, user

### Community 119 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-25 005-25 il faut créer un index sur le nom des tags, quand un nouveau tag est créer merger…, agent, Conversation, user

### Community 120 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-26 005-26 mettre a jour l'api + doc avec le systhème, agent, Conversation, user

### Community 121 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-27 005-27 Afficher partage et like (card lien), agent, Conversation, user

### Community 122 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-28 005-28 Les tags dans l'ordre alphabétique, agent, Conversation, user

### Community 123 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-29 005-29 Connexion plus long (augmenter le Time Out), agent, Conversation, user

### Community 124 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-2 005-2 ajout des favoris, agent, Conversation, user

### Community 125 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-30 005-30 problème de refresh lors de la création d'un tag via la modale d'un lien, agent, Conversation, user

### Community 126 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-31 005-31 Créer des tags de type (application), agent, Conversation, user

### Community 127 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-32 005-32 Mettre un seuil sur la distance de levensien, agent, Conversation, user

### Community 129 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-34 005-34 créer une CD, agent, Conversation, user

### Community 130 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-35 005-35 responsive, agent, Conversation, user

### Community 131 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-36 005-36 reset password, agent, Conversation, user

### Community 132 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-37 005-37 gérer mieux le graphe, agent, Conversation, user

### Community 133 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-3 005-3 ajout du partage, agent, Conversation, user

### Community 134 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-4 005-4 API (tokens + documentation), agent, Conversation, user

### Community 135 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-5 005-5 type de document (csv type du document, règle ontologique disjointe), agent, Conversation, user

### Community 136 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-6 005-6 merge l'hors de l'import, agent, Conversation, user

### Community 137 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-7 005-7 import du type via csv, agent, Conversation, user

### Community 138 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-8 005-8 meilleurs erreurs lors de l'import du csv, agent, Conversation, user

### Community 139 - "Conversation"
Cohesion: 0.50
Nodes (4): 005-9 005-9 suppression de masse (dans le profile) : dans la page profile de l'utilisateur, pe…, agent, Conversation, user

### Community 140 - "Conversation"
Cohesion: 0.67
Nodes (3): agent, Conversation, user

### Community 141 - "Exemples d'utilisation"
Cohesion: 0.50
Nodes (4): Créer un tag, Créer un tag avec URL, Créer une relation PARENT_OF, Exemples d'utilisation

### Community 142 - "🧪 Tests"
Cohesion: 0.50
Nodes (4): Exécuter les tests avec le script bash, Exécuter les tests avec pytest directement, 🧪 Tests, Types de tests

### Community 143 - "levenshtein.ts"
Cohesion: 0.83
Nodes (3): fuzzySearch(), levenshteinDistance(), levenshteinSimilarity()

### Community 144 - "💻 Développement Local"
Cohesion: 0.50
Nodes (4): Backend, 💻 Développement Local, Frontend, Prérequis

### Community 146 - "🧪 Tests"
Cohesion: 0.67
Nodes (3): Backend, Frontend, 🧪 Tests

### Community 147 - "🚀 Déploiement"
Cohesion: 0.67
Nodes (3): Configuration rapide, 🚀 Déploiement, Déploiement automatique avec GitHub Actions

### Community 148 - "Conversation"
Cohesion: 0.67
Nodes (3): agent, Conversation, user

### Community 150 - "Conversation"
Cohesion: 0.67
Nodes (3): agent, Conversation, user

## Knowledge Gaps
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `006-3 006-3 Photos de profil servies sous /api/assets` connect `006-3 006-3 Photos de profil servies sous /api/assets` to `Conversation`, `AppLayout.tsx`, `main.py`?**
  _High betweenness centrality (0.404) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `TagRepository` (e.g. with `user` and `initialize_document_type_tags()`) actually correct?**
  _`TagRepository` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `Tag` be split into smaller, more focused modules?**
  _Cohesion score 0.0880503144654088 - nodes in this community are weakly interconnected._
- **Why does `007-1 007-1 Setup Agent Kanban et tickets du TODO.md` connect `007-1 007-1 Setup Agent Kanban et tickets du TODO.md` to `007-3 007-3 Ontologie du projet (architecture/ontology.yaml)`, `007 007 Fiabilisation : Kanban, Graphify, ontologie, linters et tests E2E`, `TODO.md`, `kanban_graph.py`?**
  _High betweenness centrality (0.201) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `URLRepository` (e.g. with `user` and `get_link()`) actually correct?**
  _`URLRepository` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `cn` be split into smaller, more focused modules?**
  _Cohesion score 0.0782608695652174 - nodes in this community are weakly interconnected._
- **Why does `cn()` connect `cn` to `LoginPage.tsx`, `Button`, `LinksList.tsx`, `sidebar.tsx`, `LinksView.tsx`, `AppLayout.tsx`, `hooks/use-toast.ts`, `react`, `utils.ts`, `carousel.tsx`, `pagination.tsx`, `form.tsx`, `chart.tsx`, `command.tsx`, `sheet.tsx`, `breadcrumb.tsx`, `drawer.tsx`, `navigation-menu.tsx`, `class-variance-authority`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._