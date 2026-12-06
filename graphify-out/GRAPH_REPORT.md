# Graph Report - tag-links  (2026-12-06)

## Corpus Check
- 256 files · ~64,340 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 12, .example 3)

## Summary
- 2116 nodes · 4398 edges · 186 communities (147 shown, 39 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 352 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5a5189cf`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Tag
- cn
- DangerZone.tsx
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
- GraphView.tsx
- .get
- App.tsx
- compilerOptions
- auth_controller.py
- url.py
- get_driver
- TokenData
- initialize_document_type_tags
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
- APITokensSection.tsx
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
- build
- tailwindcss
- AuthContextType
- TODO.md
- board.yaml
- task_20261206_001_socle-tags-liens-popups-et-recherche-levenshtein.md
- mock-api.ts
- LoginPage.tsx
- ontology.yaml
- test_ontology.py
- classes
- relations
- get
- task_20261206_002_liens-filtres-par-tags-et-recherche.md
- class-variance-authority
- DashboardContent
- Tag
- search_tags
- Ontologie de MyLinks
- TECHNICAL — MyLinks
- Conversation
- APIToken
- task_20261206_004_graphe-tris-fusion-de-tags-et-import-csv.md
- User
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
- task_20261206_005_backlog-historique-du-todo-md.md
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
- Conversation
- 🧪 Tests
- 🚀 Déploiement
- Conversation
- deploy.sh
- Conversation
- d3
- date-fns@^3.6.0
- gaps
- input-otp
- @radix-ui/react-accordion
- @radix-ui/react-alert-dialog
- @radix-ui/react-context-menu
- HAS_TAG
- OWNS
- RELATED_TO
- create_parent_of_relation
- SidebarContext
- @radix-ui/react-toggle
- Agent Kanban — Memory
- react-day-picker
- embla-carousel-react
- @radix-ui/react-avatar
- zod@^3.23.8
- @radix-ui/react-checkbox
- @radix-ui/react-label
- @radix-ui/react-navigation-menu
- @radix-ui/react-popover
- @radix-ui/react-select
- @radix-ui/react-slider
- @radix-ui/react-tabs
- react-colorful
- @types/d3@^7.4.3

## God Nodes (most connected - your core abstractions)
1. `cn()` - 228 edges
2. `react` - 74 edges
3. `TagRepository` - 55 edges
4. `URLRepository` - 48 edges
5. `Button` - 48 edges
6. `UserRepository` - 40 edges
7. `lucide-react` - 38 edges
8. `Tag` - 37 edges
9. `FileRepository` - 32 edges
10. `ProfileInformation()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `user` --references--> `get_current_active_user()`  [INFERRED]
  .agentkanban/tasks/task_20261206_007-7_securiser-routes-sans-auth.md → back/src/auth.py
- `user` --references--> `TagRepository`  [INFERRED]
  .agentkanban/tasks/task_20261206_007-10_tests-repository-a-reecrire.md → back/src/repositories/tag_repository.py
- `user` --references--> `URLRepository`  [INFERRED]
  .agentkanban/tasks/task_20261206_007-10_tests-repository-a-reecrire.md → back/src/repositories/url_repository.py
- `Règles` --references--> `TestKnownGaps`  [INFERRED]
  AGENTS.md → back/tests/e2e/test_user_journey.py
- `user` --references--> `TestKnownGaps`  [INFERRED]
  .agentkanban/tasks/task_20261206_007-7_securiser-routes-sans-auth.md → back/tests/e2e/test_user_journey.py

## Import Cycles
- 2-file cycle: `back/src/models/url.py -> back/src/models/user.py -> back/src/models/url.py`
- 2-file cycle: `back/src/models/file.py -> back/src/models/user.py -> back/src/models/file.py`

## Communities (186 total, 39 thin omitted)

### Community 0 - "Tag"
Cohesion: 0.17
Nodes (18): D3GraphCanvas(), D3GraphCanvasProps, D3Link, D3Node, getNodeColor(), getNodeLabel(), getNodeRadius(), LinkFormProps (+10 more)

### Community 1 - "cn"
Cohesion: 0.08
Nodes (38): AccordionContent, AccordionItem, AccordionTrigger, ContextMenuCheckboxItem, ContextMenuContent, ContextMenuItem, ContextMenuLabel, ContextMenuRadioItem (+30 more)

### Community 2 - "DangerZone.tsx"
Cohesion: 0.20
Nodes (20): DangerZone(), themes, ThemeSettings(), applyTheme(), handleSaveCustomColors(), handleThemeChange(), Card, CardContent (+12 more)

### Community 3 - "with"
Cohesion: 0.05
Nodes (50): defaults, name, runs-on, steps, run, defaults, env, name (+42 more)

### Community 4 - "TagRepository"
Cohesion: 0.16
Nodes (6): initialize_document_type_tags(), migrate_system_tags(), update_tag(), Tag, Config, TagRepository

### Community 5 - "FileRepository"
Cohesion: 0.08
Nodes (21): add_tag_to_file(), create_file(), delete_file(), get_file(), get_file_repository(), get_file_with_tags(), get_files(), get_files_by_tag() (+13 more)

### Community 6 - "api_token_controller.py"
Cohesion: 0.09
Nodes (10): create_api_token(), delete_api_token(), get_token_repository(), list_api_tokens(), APIToken, Config, APITokenBase, APITokenCreate (+2 more)

### Community 7 - "tag_controller.py"
Cohesion: 0.16
Nodes (6): get_tag_repository(), get_tags(), merge_tags(), MergeTagsRequest, NewTagData, PaginatedTagResponse

### Community 8 - "Button"
Cohesion: 0.10
Nodes (25): CSVUpload(), handleUpload(), parseCSV(), CSVUploadProps, UploadResult, DOCUMENT_TYPES, LinkForm(), CustomThemeDialog() (+17 more)

### Community 9 - "LinksList.tsx"
Cohesion: 0.13
Nodes (16): LinksList(), isFavorite(), isShared(), LinksView(), TagBadge(), TagsList(), AlertDialogAction, AlertDialogCancel (+8 more)

### Community 10 - "sidebar.tsx"
Cohesion: 0.07
Nodes (28): Separator, SidebarContent, SidebarFooter, SidebarGroup, SidebarGroupAction, SidebarGroupContent, SidebarGroupLabel, SidebarHeader (+20 more)

### Community 11 - "LinksView.tsx"
Cohesion: 0.14
Nodes (13): CSVLinkData, ImportError, LinksViewProps, Sidebar(), SidebarProps, SelectContent, SelectItem, SelectScrollDownButton (+5 more)

### Community 12 - "AppLayout.tsx"
Cohesion: 0.08
Nodes (16): AppLayout(), AppLayoutProps, ProfileInformation(), handleDrop(), handleFileInputChange(), handleProfilePictureUpload(), Avatar, AvatarFallback (+8 more)

### Community 13 - "kanban_graph.py"
Cohesion: 0.06
Nodes (30): concurrency, cancel-in-progress, group, name, on, pull_request, push, workflow_dispatch (+22 more)

### Community 14 - "TagCreate"
Cohesion: 0.14
Nodes (7): TagBase, TagCreate, TagRelation, TagUpdate, TagWithRelations, Config, TestTagModels

### Community 15 - "tests/conftest.py"
Cohesion: 0.10
Nodes (9): add_custom_color_fields(), get_settings(), Settings, Config, clean_db(), client(), test_db(), test_health_check() (+1 more)

### Community 16 - "dependencies"
Cohesion: 0.06
Nodes (34): dependencies, clsx@^2.1.1, cmdk@^1.0.0, lucide-react@^0.462.0, @radix-ui/react-aspect-ratio@^1.1.0, @radix-ui/react-dialog@^1.1.2, @radix-ui/react-hover-card@^1.1.1, @radix-ui/react-menubar@^1.1.1 (+26 more)

### Community 17 - "URLRepository"
Cohesion: 0.10
Nodes (5): get_link(), get_links_by_tag(), get_url(), update_url(), URLRepository

### Community 18 - "hooks/use-toast.ts"
Cohesion: 0.11
Nodes (26): Toast, ToastAction, ToastActionElement, ToastClose, ToastDescription, ToastProps, ToastTitle, toastVariants (+18 more)

### Community 19 - "test_levenshtein.py"
Cohesion: 0.10
Nodes (12): levenshtein_distance(), levenshtein_similarity(), search_by_similarity(), test_levenshtein_distance_identical(), test_levenshtein_distance_multiple_edits(), test_levenshtein_distance_one_edit(), test_levenshtein_similarity(), test_levenshtein_similarity_longer_query() (+4 more)

### Community 20 - "UserRepository"
Cohesion: 0.08
Nodes (19): get_password_hash(), create_user(), delete_profile_picture(), get_user(), get_user_repository(), get_user_with_content(), get_users(), update_user() (+11 more)

### Community 21 - "devDependencies"
Cohesion: 0.08
Nodes (27): devDependencies, autoprefixer@^10.4.20, eslint@^9.9.0, @eslint/js@^9.9.0, eslint-plugin-react-hooks@^5.1.0-rc.0, eslint-plugin-react-refresh@^0.4.9, globals@^15.9.0, postcss@^8.4.47 (+19 more)

### Community 22 - "with"
Cohesion: 0.08
Nodes (25): concurrency, cancel-in-progress, group, runs-on, steps, env, VITE_API_URL, jobs (+17 more)

### Community 23 - "url_controller.py"
Cohesion: 0.13
Nodes (13): add_tag_to_url(), bulk_delete_urls(), bulk_import_urls(), BulkDeleteRequest, BulkDeleteResponse, BulkImportRequest, BulkImportResponse, CSVLinkImport (+5 more)

### Community 24 - "package.json"
Cohesion: 0.08
Nodes (22): @hookform/resolvers@^3.9.0, @radix-ui/react-collapsible@^1.1.0, @radix-ui/react-dropdown-menu@^2.1.1, @radix-ui/react-progress@^1.1.0, @radix-ui/react-switch@^1.1.0, @radix-ui/react-toast@^1.2.1, @radix-ui/react-tooltip@^1.1.4, tailwind-merge@^2.5.2 (+14 more)

### Community 25 - "react"
Cohesion: 0.12
Nodes (14): SearchBar(), SearchBarProps, DEFAULT_COLORS, TagCreateForm(), TagCreateFormProps, TagMergeDialog(), TagMergeDialogProps, TagSelector() (+6 more)

### Community 26 - "utils.ts"
Cohesion: 0.09
Nodes (14): Calendar(), CalendarProps, Checkbox, HoverCardContent, InputOTP, InputOTPGroup, InputOTPSeparator, InputOTPSlot (+6 more)

### Community 28 - "GraphView.tsx"
Cohesion: 0.21
Nodes (13): GraphOverview(), GraphOverviewProps, StatItem(), StatItemProps, GraphView(), LinkDetails(), NodeDetails(), NodeDetailsProps (+5 more)

### Community 29 - ".get"
Cohesion: 0.06
Nodes (23): agent, Conversation, user, Agent Kanban, Commandes, MyLinks (tag-links) — guide pour les agents, Règles, alice() (+15 more)

### Community 30 - "App.tsx"
Cohesion: 0.11
Nodes (16): App(), queryClient, ProtectedRoute(), ProtectedRouteProps, API_ENDPOINTS, API_URL, APP_NAME, APP_VERSION (+8 more)

### Community 31 - "compilerOptions"
Cohesion: 0.10
Nodes (20): compilerOptions, allowImportingTsExtensions, baseUrl, isolatedModules, jsx, lib, module, moduleDetection (+12 more)

### Community 32 - "auth_controller.py"
Cohesion: 0.10
Nodes (8): create_access_token(), get_current_active_user(), Token, verify_password(), get_user_repository(), login(), read_users_me(), register()

### Community 33 - "url.py"
Cohesion: 0.22
Nodes (10): create_url(), URL, Config, URLBase, URLCreate, URLUpdate, URLWithTags, Config (+2 more)

### Community 34 - "get_driver"
Cohesion: 0.10
Nodes (11): initialize_all_users_document_tags(), add_unique_constraint(), remove_duplicate_tags(), mark_system_tags(), remove_duplicate_tags(), get_user_from_api_token(), get_tag_repository(), get_tag_repository() (+3 more)

### Community 35 - "TokenData"
Cohesion: 0.19
Nodes (5): decode_access_token(), get_current_user(), TokenData, get_url_ids(), get_urls()

### Community 36 - "initialize_document_type_tags"
Cohesion: 0.13
Nodes (5): create_composed_of_relation(), create_related_to_relation(), create_tag(), initialize_document_type_tags(), initialize_system_tags()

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

### Community 49 - "APITokensSection.tsx"
Cohesion: 0.27
Nodes (11): APIToken, APITokensSection(), fetchTokens(), handleCreateToken(), handleDeleteToken(), Table, TableBody, TableCell (+3 more)

### Community 50 - "chart.tsx"
Cohesion: 0.27
Nodes (10): ChartConfig, ChartContainer, ChartContext, ChartContextProps, ChartLegendContent, ChartStyle(), ChartTooltipContent, getPayloadConfigFromPayload() (+2 more)

### Community 51 - "command.tsx"
Cohesion: 0.20
Nodes (10): Command, CommandDialog(), CommandDialogProps, CommandEmpty, CommandGroup, CommandInput, CommandItem, CommandList (+2 more)

### Community 52 - "sheet.tsx"
Cohesion: 0.24
Nodes (9): SheetContent, SheetContentProps, SheetDescription, SheetFooter(), SheetHeader(), SheetOverlay, SheetTitle, sheetVariants (+1 more)

### Community 53 - "Welcome to your Lovable project"
Cohesion: 0.22
Nodes (6): Can I connect a custom domain to my Lovable project?, How can I deploy this project?, How can I edit this code?, Project info, Welcome to your Lovable project, What technologies are used for this project?

### Community 54 - "main.py"
Cohesion: 0.18
Nodes (4): health_check(), lifespan(), read_root(), init_constraints()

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
Cohesion: 0.29
Nodes (7): container_name, depends_on, environment, networks, ports, restart, frontend

### Community 68 - "sonner.tsx"
Cohesion: 0.29
Nodes (6): next-themes@^0.3.0, sonner@^1.5.0, Toaster(), ToasterProps, next-themes, sonner

### Community 69 - "Endpoints API"
Cohesion: 0.33
Nodes (6): Endpoints API, Relations entre Tags, Santé, Tags, Tags et URLs, URLs

### Community 70 - "docker-compose.yml"
Cohesion: 0.33
Nodes (5): networks, tag-link-network, services, driver, version

### Community 71 - "scripts"
Cohesion: 0.25
Nodes (8): scripts, build, build:dev, dev, lint, preview, test:e2e, typecheck

### Community 72 - "📊 Modèle de Données"
Cohesion: 0.40
Nodes (5): 📄 File (Fichier), 📊 Modèle de Données, 📌 Tag, 🔗 URL, 👤 User (Utilisateur)

### Community 73 - "build"
Cohesion: 0.50
Nodes (5): build, args, context, dockerfile, build

### Community 74 - "tailwindcss"
Cohesion: 0.40
Nodes (4): tailwindcss-animate@^1.0.7, tailwindcss@^3.4.11, tailwindcss, tailwindcss-animate

### Community 76 - "TODO.md"
Cohesion: 0.13
Nodes (13): agent, Conversation, user, agent, Conversation, user, agent, Conversation (+5 more)

### Community 77 - "board.yaml"
Cohesion: 0.50
Nodes (3): labels, lanes, users

### Community 78 - "task_20261206_001_socle-tags-liens-popups-et-recherche-levenshtein.md"
Cohesion: 0.06
Nodes (24): agent, Conversation, user, agent, Conversation, user, agent, Conversation (+16 more)

### Community 79 - "mock-api.ts"
Cohesion: 0.22
Nodes (10): json(), LINKS, mockApi(), Options, page_of(), signIn(), TAGS, USER (+2 more)

### Community 80 - "LoginPage.tsx"
Cohesion: 0.29
Nodes (8): Alert, AlertDescription, AlertTitle, alertVariants, TabsContent, TabsList, TabsTrigger, LoginPage()

### Community 81 - "ontology.yaml"
Cohesion: 0.17
Nodes (10): constraints, enforced_by, id, statement, store, version, vocabularies, document_types (+2 more)

### Community 83 - "classes"
Cohesion: 0.22
Nodes (9): classes, File, URL, description, model, properties, description, model (+1 more)

### Community 84 - "relations"
Cohesion: 0.22
Nodes (9): description, from, to, description, from, to, relations, COMPOSED_OF (+1 more)

### Community 85 - "get"
Cohesion: 0.22
Nodes (4): get_url_with_tags(), get_urls_by_tag(), get_urls_by_user(), search_urls()

### Community 86 - "task_20261206_002_liens-filtres-par-tags-et-recherche.md"
Cohesion: 0.08
Nodes (18): agent, Conversation, user, agent, Conversation, user, agent, Conversation (+10 more)

### Community 87 - "class-variance-authority"
Cohesion: 0.33
Nodes (7): class-variance-authority@^0.7.1, ToggleGroup, ToggleGroupContext, ToggleGroupItem, Toggle, toggleVariants, class-variance-authority

### Community 88 - "DashboardContent"
Cohesion: 0.25
Nodes (4): DashboardContent(), toggleFavorite(), toggleShare(), toggleSpecialTag()

### Community 89 - "Tag"
Cohesion: 0.25
Nodes (8): Tag, document_type, regular, system, description, kinds, model, properties

### Community 90 - "search_tags"
Cohesion: 0.25
Nodes (3): get_tag(), get_tag_with_relations(), search_tags()

### Community 91 - "Ontologie de MyLinks"
Cohesion: 0.33
Nodes (6): Classes, Graphe, Interroger le graphe du code, Ontologie de MyLinks, Règles, Écarts connus

### Community 92 - "TECHNICAL — MyLinks"
Cohesion: 0.33
Nodes (5): Backend, Qualité, Suivi, TECHNICAL — MyLinks, Vue d'ensemble

### Community 93 - "Conversation"
Cohesion: 0.40
Nodes (4): agent, Conversation, user, resetPassword()

### Community 94 - "APIToken"
Cohesion: 0.40
Nodes (5): description, model, private_properties, properties, APIToken

### Community 95 - "task_20261206_004_graphe-tris-fusion-de-tags-et-import-csv.md"
Cohesion: 0.06
Nodes (24): agent, Conversation, user, agent, Conversation, user, agent, Conversation (+16 more)

### Community 96 - "User"
Cohesion: 0.40
Nodes (5): User, description, model, private_properties, properties

### Community 97 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 98 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 99 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 100 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 101 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 102 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 103 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 104 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 105 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 106 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 107 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 108 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 109 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 110 - "task_20261206_005_backlog-historique-du-todo-md.md"
Cohesion: 0.07
Nodes (21): agent, Conversation, user, agent, Conversation, user, agent, Conversation (+13 more)

### Community 111 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 112 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 113 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 114 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 115 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 116 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 117 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 118 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 119 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 120 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 121 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 122 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 123 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 124 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 125 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 126 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 127 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 128 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 129 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 130 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 131 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 132 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 133 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 134 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 135 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 136 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 137 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 138 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 139 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 140 - "Conversation"
Cohesion: 0.50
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

### Community 145 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 146 - "🧪 Tests"
Cohesion: 0.67
Nodes (3): Backend, Frontend, 🧪 Tests

### Community 147 - "🚀 Déploiement"
Cohesion: 0.67
Nodes (3): Configuration rapide, 🚀 Déploiement, Déploiement automatique avec GitHub Actions

### Community 148 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 150 - "Conversation"
Cohesion: 0.50
Nodes (3): agent, Conversation, user

### Community 153 - "gaps"
Cohesion: 0.50
Nodes (4): gaps, id, statement, status

### Community 158 - "HAS_TAG"
Cohesion: 0.50
Nodes (4): description, from, to, HAS_TAG

### Community 159 - "OWNS"
Cohesion: 0.50
Nodes (4): description, from, to, OWNS

### Community 160 - "RELATED_TO"
Cohesion: 0.50
Nodes (4): description, from, to, RELATED_TO

## Knowledge Gaps
- **39 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `cn()` connect `cn` to `Tag`, `DangerZone.tsx`, `Button`, `LinksList.tsx`, `sidebar.tsx`, `LinksView.tsx`, `AppLayout.tsx`, `hooks/use-toast.ts`, `react`, `utils.ts`, `carousel.tsx`, `pagination.tsx`, `form.tsx`, `APITokensSection.tsx`, `chart.tsx`, `command.tsx`, `sheet.tsx`, `breadcrumb.tsx`, `drawer.tsx`, `navigation-menu.tsx`, `LoginPage.tsx`, `class-variance-authority`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `TagRepository` (e.g. with `user` and `initialize_document_type_tags()`) actually correct?**
  _`TagRepository` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `cn` be split into smaller, more focused modules?**
  _Cohesion score 0.080338266384778 - nodes in this community are weakly interconnected._
- **Why does `react` connect `react` to `Tag`, `cn`, `DangerZone.tsx`, `Button`, `LinksList.tsx`, `sidebar.tsx`, `LinksView.tsx`, `AppLayout.tsx`, `dependencies`, `hooks/use-toast.ts`, `package.json`, `utils.ts`, `GraphView.tsx`, `App.tsx`, `carousel.tsx`, `pagination.tsx`, `form.tsx`, `APITokensSection.tsx`, `chart.tsx`, `command.tsx`, `sheet.tsx`, `breadcrumb.tsx`, `drawer.tsx`, `navigation-menu.tsx`, `LoginPage.tsx`, `class-variance-authority`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `URLRepository` (e.g. with `user` and `get_link()`) actually correct?**
  _`URLRepository` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `with` be split into smaller, more focused modules?**
  _Cohesion score 0.052244897959183675 - nodes in this community are weakly interconnected._
- **Why does `dependencies` connect `dependencies` to `d3`, `package.json`, `date-fns@^3.6.0`, `input-otp`, `@radix-ui/react-accordion`, `@radix-ui/react-alert-dialog`, `@radix-ui/react-context-menu`, `@radix-ui/react-toggle`, `react-day-picker`, `embla-carousel-react`, `@radix-ui/react-avatar`, `zod@^3.23.8`, `@radix-ui/react-checkbox`, `@radix-ui/react-label`, `@radix-ui/react-navigation-menu`, `@radix-ui/react-popover`, `@radix-ui/react-select`, `@radix-ui/react-slider`, `@radix-ui/react-tabs`, `react-colorful`, `@types/d3@^7.4.3`, `breadcrumb.tsx`, `sonner.tsx`, `tailwindcss`, `class-variance-authority`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._