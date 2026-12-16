## 0.17.0 (2026-09-30)

* Merge branch 'main' into feat/dev-inspector ([301be71](https://github.com/foro-sh/foro/commit/301be71))
* Merge pull request #117 from foro-sh/feat/dev-inspector ([2d29121](https://github.com/foro-sh/foro/commit/2d29121)), closes [#117](https://github.com/foro-sh/foro/issues/117)
* Merge pull request #118 from foro-sh/fix/init-missing-pyproject ([8345e0a](https://github.com/foro-sh/foro/commit/8345e0a)), closes [#118](https://github.com/foro-sh/foro/issues/118)
* fix(cli): fail fast in foro init when pyproject.toml is missing ([25ef699](https://github.com/foro-sh/foro/commit/25ef699))
* docs(python): document foro dev inspector ([ec9784e](https://github.com/foro-sh/foro/commit/ec9784e))
* feat(python): launch MCP Inspector from foro dev ([01653b9](https://github.com/foro-sh/foro/commit/01653b9))

## [0.21.0](https://github.com/foro-sh/foro/compare/v0.20.0...v0.21.0) (2026-12-16)


### Features

* **python:** add foro projects delete and foro domain ([7b77b80](https://github.com/foro-sh/foro/commit/7b77b808245378a42b17360c72b8a6542b5ef04b))
* **python:** add foro projects delete and foro domain ([1a53e80](https://github.com/foro-sh/foro/commit/1a53e80ee125d8be9c8fae4bebec2b0ca21cef8e))


### Bug Fixes

* merge [#170](https://github.com/foro-sh/foro/issues/170) name the dashboard's Environment tab ([232f877](https://github.com/foro-sh/foro/commit/232f87742f8b1f98916c74d8f4f054c8f6cb3c82))
* name the dashboard's Environment tab, not Secrets tab ([8e1a9fd](https://github.com/foro-sh/foro/commit/8e1a9fd69fdad58b5ff909b546296b4aca6915a7))
* **python:** show DNS records for a verified domain that isn't serving ([292108f](https://github.com/foro-sh/foro/commit/292108f8f0e97109ac3388e6f444d2abb76bef75))
* **skills:** describe per-command workspace resolution in deploy-to-foro ([be7a055](https://github.com/foro-sh/foro/commit/be7a0550baef312925566ce74256b9b142ecb60c))
* **skills:** merge [#169](https://github.com/foro-sh/foro/issues/169) describe per-command workspace resolution ([feee29b](https://github.com/foro-sh/foro/commit/feee29b050bc5833d38ef279284d307f64369fcd))

## [0.20.0](https://github.com/foro-sh/foro/compare/v0.19.0...v0.20.0) (2026-12-11)


### Features

* **python:** add foro projects access ([22a1632](https://github.com/foro-sh/foro/commit/22a163295d551953b2ef9a2ae4a725e1e53d3ebd))
* **python:** add foro projects access ([be32b6c](https://github.com/foro-sh/foro/commit/be32b6c719648f20d46c2e740fa12b34984ab7cc))


### Bug Fixes

* **python:** split space-separated scopes and accept any mode case ([15dfd79](https://github.com/foro-sh/foro/commit/15dfd79a1beaf7476567e3dcd3fb021f886d02df))

## [0.19.0](https://github.com/foro-sh/foro/compare/v0.18.0...v0.19.0) (2026-10-28)


### Features

* **python:** accept an mcp-use start script as the node entry ([82399a7](https://github.com/foro-sh/foro/commit/82399a7e5f9a526b7d104fb22350c6373595c006))


### Bug Fixes

* **python:** catch flags after a line break in an mcp-use start script ([3d84e26](https://github.com/foro-sh/foro/commit/3d84e26c86ee4e946c680b9793c7b3edf9bde7c9))
* **python:** spell out whitespace in the mcp-use start match ([3eaef04](https://github.com/foro-sh/foro/commit/3eaef049177ce53054f9adf49130de197faf1e3f))

## [0.18.0](https://github.com/foro-sh/foro/compare/v0.17.0...v0.18.0) (2026-10-27)


### ⚠ BREAKING CHANGES

* **python:** `auth.Identity.workspace` is now a `WorkspaceRef` (id + name) instead of a display-only name string, and `_config.Credentials.workspace` stores a workspace id instead of a name. `GET /api/workspaces` does not exist server-side; workspace listing goes through `GET /api/users/me` instead.

### Features

* **plugin:** add the foro Cursor plugin ([fb7c5b5](https://github.com/foro-sh/foro/commit/fb7c5b520646ccf230f0fbaa284e07e29ae21f61))
* **plugin:** add the foro Cursor plugin ([c72bb5c](https://github.com/foro-sh/foro/commit/c72bb5ca103a235acf4758a012b79eacc1969380))
* **python:** add --ref to foro deploy ([2d57aaa](https://github.com/foro-sh/foro/commit/2d57aaae9f97a9d57fe1c08fb01292227d485dc8))
* **python:** add `foro status` as an alias for `projects show` ([a6dffcc](https://github.com/foro-sh/foro/commit/a6dffcc30419ce7ed2f629a23490f7d9b9e196f2))
* **python:** add foro projects auto-deploy ([693601c](https://github.com/foro-sh/foro/commit/693601c97b43a4090d05b0cdb9ee137e8b9a5220))
* **python:** add hidden foro matrix easter egg ([240b4cb](https://github.com/foro-sh/foro/commit/240b4cbd7dd6641dfbafa8d10b99643ffca3e1a2))
* **python:** add metrics, usage, sessions, scan, readiness and connect ([f883d3b](https://github.com/foro-sh/foro/commit/f883d3b1163d25baf925bca3bdfe07c6219f6de0))
* **python:** add projects create, templates, repos, incidents and workspace create/rename ([f973c3a](https://github.com/foro-sh/foro/commit/f973c3a7f21221331827eadcee88ff788f62159c))
* **python:** add rollback, cancel and deployments commands ([cbb548a](https://github.com/foro-sh/foro/commit/cbb548ac52c4931bef29a9cd4bb2c41756eae4f7))
* **python:** bring the CLI to parity with the foro MCP server ([aa64715](https://github.com/foro-sh/foro/commit/aa64715e2873c37192cebc7409db33483d19fe62))
* **python:** filter and summarize runtime logs ([f006779](https://github.com/foro-sh/foro/commit/f006779569dba280badb14b639aa048fcbb44343))
* **python:** resolve workspace per command, not per token ([6dc1fa7](https://github.com/foro-sh/foro/commit/6dc1fa7a2cf5a05fcbe5897b347c900c41fce2bd)), closes [#129](https://github.com/foro-sh/foro/issues/129)
* **python:** show repo, auto-deploy and auth mode in projects show ([19720d3](https://github.com/foro-sh/foro/commit/19720d3339cf6b15935722b4c14f9914fa96adf4))


### Bug Fixes

* **python:** accept a UTC offset in foro logs --until ([5ce3e8f](https://github.com/foro-sh/foro/commit/5ce3e8f27c7e07fcb495448820b47f77db444272))
* **python:** don't send a pre-[#129](https://github.com/foro-sh/foro/issues/129) name as a workspace header ([35a21ca](https://github.com/foro-sh/foro/commit/35a21caf9b3a950e768f63b2d3bc65a1a722cc9b))
* **python:** drop comments from the fixture-copy test fix ([736420c](https://github.com/foro-sh/foro/commit/736420cb6563cdb796891b67e7bcf44aa068fcab))
* **python:** explain the not-connected error the repo routes send ([82bf1f2](https://github.com/foro-sh/foro/commit/82bf1f29172e417374ab6d7a5066875c111eba4f))
* **python:** follow-ups to the CLI/MCP parity commands ([9df87a9](https://github.com/foro-sh/foro/commit/9df87a9f65838021dc286036a6088ddb7aba2bd3))
* **python:** install pytest as a dev dependency in foro init scaffolds ([bb1c5c5](https://github.com/foro-sh/foro/commit/bb1c5c58d31c52a3376d421a9c97c32a5400f768))
* **python:** install pytest as a dev dependency in foro init scaffolds ([761cd00](https://github.com/foro-sh/foro/commit/761cd000503e1f75c5e95fa547fe93de4e77535d))
* **python:** match on slug, not presence of --project, for a link ([1e7895e](https://github.com/foro-sh/foro/commit/1e7895e9f27cf538f5c76e94d5318ae5a354c11e))
* **python:** print the /mcp endpoint on foro deploy success ([c179f98](https://github.com/foro-sh/foro/commit/c179f98d938809f15921617a2592a87b1c194f14))
* **python:** print the /mcp endpoint on foro deploy success ([a38977c](https://github.com/foro-sh/foro/commit/a38977c6e71fceadae360bc270b41b5012faf5e6))
* **python:** print the banner from foro matrix where curses is missing ([91796c6](https://github.com/foro-sh/foro/commit/91796c6e0e531957347d81b37e9dd73dd254fb56))
* **python:** refuse log filters where foro logs would ignore them ([e4a2b99](https://github.com/foro-sh/foro/commit/e4a2b9931583b16d01bb3da5ea534bbf84f2e571))
* **python:** stop reusing a directory's link for a different project ([b9ca46d](https://github.com/foro-sh/foro/commit/b9ca46dffc6ead4c29a0beb47770302d71951a58))
* **python:** stop the dev-server test from mutating a tracked fixture ([e72369c](https://github.com/foro-sh/foro/commit/e72369c49777609f1123c289f86068d15985f4aa)), closes [#54](https://github.com/foro-sh/foro/issues/54)
* **python:** write non-default manifest fields when scaffolding a new project ([e36e50a](https://github.com/foro-sh/foro/commit/e36e50af9b7f9e0551321e045696a2009dbac425))
* **skills:** cover fetch_url's limits and Swagger 2 in spec queries ([2502bd2](https://github.com/foro-sh/foro/commit/2502bd268b8d5478fc7ce46543314986b35606b4))
* **skills:** give builder steps for authed probes and live probing ([5dfbc67](https://github.com/foro-sh/foro/commit/5dfbc67161e79a78d3c6d225bfa5d610f03a5c5c))
* **skills:** keep the API key out of builder commands ([3340c76](https://github.com/foro-sh/foro/commit/3340c768a4171b44fade7d223959e2f14201139c))
* **skills:** make the builder probe path complete and safe ([0de44c1](https://github.com/foro-sh/foro/commit/0de44c1ab0c49dba647368c8b71f0bc26d5d1bf7))
* **skills:** query specs with the project's interpreter, not jq ([de1844e](https://github.com/foro-sh/foro/commit/de1844e8c883789aaa1828df379b894a85cf9c1f))
* **skills:** query specs without curl or jq in wrap-an-http-api ([17beff3](https://github.com/foro-sh/foro/commit/17beff394845be00590a5ed0c76b5f7408f973f7))
* **skills:** send an auth-locked spec in the builder to step 2 ([d7fced6](https://github.com/foro-sh/foro/commit/d7fced671d20fb22387a867024730bd0a57af1b9))

## 0.16.0 (2026-09-30)

* feat(python)!: move to mcp 2.x and fastmcp 4 ([38f4e94](https://github.com/foro-sh/foro/commit/38f4e94))
* Merge pull request #113 from foro-sh/dependabot/npm_and_yarn/packages/typescript/npm-56e245307c ([1e01c46](https://github.com/foro-sh/foro/commit/1e01c46)), closes [#113](https://github.com/foro-sh/foro/issues/113)
* Merge pull request #114 from foro-sh/dependabot/github_actions/astral-sh/setup-uv-10.2.0 ([4cf26d2](https://github.com/foro-sh/foro/commit/4cf26d2)), closes [#114](https://github.com/foro-sh/foro/issues/114)
* Merge pull request #115 from foro-sh/dependabot/npm_and_yarn/npm-ba56fc004c ([392eba2](https://github.com/foro-sh/foro/commit/392eba2)), closes [#115](https://github.com/foro-sh/foro/issues/115)
* Merge pull request #116 from foro-sh/feat/skills-over-mcp ([c65ff3e](https://github.com/foro-sh/foro/commit/c65ff3e)), closes [#116](https://github.com/foro-sh/foro/issues/116)
* fix(python): parse skill frontmatter with an anchored match ([f5e8588](https://github.com/foro-sh/foro/commit/f5e8588))
* feat(python): serve agent skills over mcp ([668cfd3](https://github.com/foro-sh/foro/commit/668cfd3))
* feat(typescript): serve agent skills over mcp ([c5a95f2](https://github.com/foro-sh/foro/commit/c5a95f2))
* chore(deps-dev): bump @types/node ([0b16c01](https://github.com/foro-sh/foro/commit/0b16c01))
* chore(deps-dev): bump the npm group with 3 updates ([76d0bf2](https://github.com/foro-sh/foro/commit/76d0bf2))
* chore(deps): bump astral-sh/setup-uv from 10.1.0 to 10.2.0 ([582595b](https://github.com/foro-sh/foro/commit/582595b))

### BREAKING CHANGE

* foro now requires mcp>=2.2,<3, so a project pinned
to fastmcp 3 (mcp<2) no longer resolves alongside it.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

## <small>0.15.1 (2026-09-24)</small>

* Merge pull request #112 from foro-sh/fix/comment-hygiene-and-stale-yaml ([bfce05f](https://github.com/foro-sh/foro/commit/bfce05f)), closes [#112](https://github.com/foro-sh/foro/issues/112)
* Merge remote-tracking branch 'origin/main' into fix/comment-hygiene-and-stale-yaml ([9bd517e](https://github.com/foro-sh/foro/commit/9bd517e))
* style(python): strip comments from CLI and init ([53f2dd8](https://github.com/foro-sh/foro/commit/53f2dd8))
* style(python): strip comments from deploy and HTTP modules ([9c2201e](https://github.com/foro-sh/foro/commit/9c2201e))
* style(python): strip comments from project detection ([7a0adff](https://github.com/foro-sh/foro/commit/7a0adff))
* style(python): strip comments from runtime and auth modules ([5a381b0](https://github.com/foro-sh/foro/commit/5a381b0))
* style(python): strip comments from tests ([054474e](https://github.com/foro-sh/foro/commit/054474e))
* style(typescript): strip comments from manifest-cases ([55b24ff](https://github.com/foro-sh/foro/commit/55b24ff))
* docs(python): drop foro.yaml from the deploy README ([e68dcb1](https://github.com/foro-sh/foro/commit/e68dcb1))
* fix(python): point the node-runtime hint at package.json, not foro.yaml ([2aed74c](https://github.com/foro-sh/foro/commit/2aed74c))
* fix(python): require a project config file, not foro.yaml, in deploy archives ([48ca3b9](https://github.com/foro-sh/foro/commit/48ca3b9))
* fix(python): treat a missing logs payload as no lines ([7863bd6](https://github.com/foro-sh/foro/commit/7863bd6))

## 0.15.0 (2026-09-24)

* Merge pull request #110 from foro-sh/feat/dev-once ([6d8ee66](https://github.com/foro-sh/foro/commit/6d8ee66)), closes [#110](https://github.com/foro-sh/foro/issues/110)
* Merge pull request #111 from foro-sh/feat/deploy-skills ([583f441](https://github.com/foro-sh/foro/commit/583f441)), closes [#111](https://github.com/foro-sh/foro/issues/111)
* Merge remote-tracking branch 'origin/main' into feat/dev-once ([8205681](https://github.com/foro-sh/foro/commit/8205681))
* docs(plugins): rewrite deploy-to-foro around foro deploy, add debug-a-foro-deploy ([a1f9b77](https://github.com/foro-sh/foro/commit/a1f9b77)), closes [#40](https://github.com/foro-sh/foro/issues/40) [#36](https://github.com/foro-sh/foro/issues/36) [#40](https://github.com/foro-sh/foro/issues/40)
* feat(python): add foro dev --once ([dfe4d9d](https://github.com/foro-sh/foro/commit/dfe4d9d)), closes [#51](https://github.com/foro-sh/foro/issues/51)

## 0.14.0 (2026-09-24)

* Merge branch 'main' into feat/issue-31-deploy ([f00fa4d](https://github.com/foro-sh/foro/commit/f00fa4d))
* Merge main into feat/issue-31-deploy ([c9d2b7e](https://github.com/foro-sh/foro/commit/c9d2b7e))
* Merge origin/main into feat/issue-31-deploy ([53f348e](https://github.com/foro-sh/foro/commit/53f348e))
* Merge pull request #102 from foro-sh/dependabot/npm_and_yarn/packages/typescript/npm-1283acccde ([b265c0c](https://github.com/foro-sh/foro/commit/b265c0c)), closes [#102](https://github.com/foro-sh/foro/issues/102)
* Merge pull request #103 from foro-sh/dependabot/uv/packages/python/uv-000da262ea ([b6a4db9](https://github.com/foro-sh/foro/commit/b6a4db9)), closes [#103](https://github.com/foro-sh/foro/issues/103)
* Merge pull request #109 from foro-sh/dependabot/github_actions/astral-sh/setup-uv-10.1.0 ([63f8ef4](https://github.com/foro-sh/foro/commit/63f8ef4)), closes [#109](https://github.com/foro-sh/foro/issues/109)
* Merge pull request #36 from foro-sh/feat/issue-31-deploy ([4c44d87](https://github.com/foro-sh/foro/commit/4c44d87)), closes [#36](https://github.com/foro-sh/foro/issues/36)
* fix(python): keep foro deploy usable without a TTY ([b1c6451](https://github.com/foro-sh/foro/commit/b1c6451))
* fix(python): survive a damaged link file and a pre-1980 mtime ([83171b7](https://github.com/foro-sh/foro/commit/83171b7))
* chore(deps-dev): bump @types/node ([83f08ed](https://github.com/foro-sh/foro/commit/83f08ed))
* chore(deps): bump astral-sh/setup-uv from 10.0.1 to 10.1.0 ([3ce0d4d](https://github.com/foro-sh/foro/commit/3ce0d4d))
* chore(deps): bump the uv group across 1 directory with 2 updates ([c241531](https://github.com/foro-sh/foro/commit/c241531))
* docs: make the quickstart end-to-end terminal ([ff0cb9c](https://github.com/foro-sh/foro/commit/ff0cb9c))
* docs(python): document foro auth in the package README ([d1ad7f5](https://github.com/foro-sh/foro/commit/d1ad7f5))
* feat(python): add credential storage and a stdlib HTTP layer ([9448942](https://github.com/foro-sh/foro/commit/9448942))
* feat(python): add foro auth login/status/logout/token ([7013564](https://github.com/foro-sh/foro/commit/7013564)), closes [foro-sh/foro#30](https://github.com/foro-sh/foro/issues/30) [foro-sh/platform#551](https://github.com/foro-sh/platform/issues/551)
* feat(python): add foro deploy, logs, projects, link and open ([731b0d0](https://github.com/foro-sh/foro/commit/731b0d0))
* feat(python): add multipart, SSE and error mapping to the API client ([47ce3bb](https://github.com/foro-sh/foro/commit/47ce3bb))
* feat(python): add the deploy archive builder and directory link ([e912715](https://github.com/foro-sh/foro/commit/e912715))

## <small>0.13.1 (2026-09-13)</small>

* Merge pull request #105 from foro-sh/fix/platform-951-gitignore-foro ([a5bccd5](https://github.com/foro-sh/foro/commit/a5bccd5)), closes [#105](https://github.com/foro-sh/foro/issues/105)
* Merge pull request #108 from foro-sh/fix/platform-951-init-foro-floor ([4d4649e](https://github.com/foro-sh/foro/commit/4d4649e)), closes [#108](https://github.com/foro-sh/foro/issues/108)
* fix(python): floor foro at 0.11 in projects foro init scaffolds ([63dd2d1](https://github.com/foro-sh/foro/commit/63dd2d1)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)
* fix(python): ignore .foro/ in projects foro init scaffolds ([c6938cf](https://github.com/foro-sh/foro/commit/c6938cf)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)

## 0.13.0 (2026-09-13)

* Merge pull request #101 from foro-sh/ci/pin-preset-major ([31e355b](https://github.com/foro-sh/foro/commit/31e355b)), closes [#101](https://github.com/foro-sh/foro/issues/101)
* Merge pull request #104 from foro-sh/fix/platform-951-plugin-text ([b44acad](https://github.com/foro-sh/foro/commit/b44acad)), closes [#104](https://github.com/foro-sh/foro/issues/104)
* Merge pull request #106 from foro-sh/feat/platform-951-wrap-http-api ([185365e](https://github.com/foro-sh/foro/commit/185365e)), closes [#106](https://github.com/foro-sh/foro/issues/106)
* Merge pull request #107 from foro-sh/fix/platform-951-portable-skills ([0fb7a87](https://github.com/foro-sh/foro/commit/0fb7a87)), closes [#107](https://github.com/foro-sh/foro/issues/107)
* docs(plugins): give foro-docs references a URL fallback ([1b6d293](https://github.com/foro-sh/foro/commit/1b6d293)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)
* docs(plugins): list the docs MCP's real tools and scope python-only ([aa98c46](https://github.com/foro-sh/foro/commit/aa98c46)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)
* docs(plugins): list wrap-an-http-api in both plugin READMEs ([a432531](https://github.com/foro-sh/foro/commit/a432531)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)
* fix(plugins): describe the deploy path without foro.yaml ([71b4848](https://github.com/foro-sh/foro/commit/71b4848)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)
* fix(plugins): fit deploy-to-foro to existing repos and node ([3b82ba0](https://github.com/foro-sh/foro/commit/3b82ba0)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)
* feat(plugins): add the wrap-an-http-api skill ([5281aba](https://github.com/foro-sh/foro/commit/5281aba)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)
* ci: fail on stale plugin text and skills without frontmatter ([5cb3542](https://github.com/foro-sh/foro/commit/5cb3542)), closes [foro-sh/platform#951](https://github.com/foro-sh/platform/issues/951)
* ci: hold the conventionalcommits preset at the major semantic-release can render ([a6748f0](https://github.com/foro-sh/foro/commit/a6748f0))

## <small>0.12.2 (2026-09-04)</small>

* Merge pull request #93 from foro-sh/dependabot/npm_and_yarn/packages/typescript/npm-100d231f0b ([9a359be](https://github.com/foro-sh/foro/commit/9a359be)), closes [#93](https://github.com/foro-sh/foro/issues/93)
* Merge pull request #94 from foro-sh/dependabot/uv/packages/python/uv-838fa27cfe ([45207be](https://github.com/foro-sh/foro/commit/45207be)), closes [#94](https://github.com/foro-sh/foro/issues/94)
* Merge pull request #99 from foro-sh/ci/lockfile-and-dependabot ([75a042e](https://github.com/foro-sh/foro/commit/75a042e)), closes [#99](https://github.com/foro-sh/foro/issues/99)
* fix(ci): commit the root lockfile so npm ci has something to install ([0af3ee6](https://github.com/foro-sh/foro/commit/0af3ee6))
* fix(ci): regenerate the root lockfile from a clean tree ([47c2b32](https://github.com/foro-sh/foro/commit/47c2b32))
* ci: install from the lockfile and stop retrying an impossible fastmcp bump ([5cf3dda](https://github.com/foro-sh/foro/commit/5cf3dda)), closes [#97](https://github.com/foro-sh/foro/issues/97)
* chore(deps-dev): bump @types/node ([1ef7f28](https://github.com/foro-sh/foro/commit/1ef7f28))
* chore(deps): bump typer ([af5437a](https://github.com/foro-sh/foro/commit/af5437a))

## <small>0.12.1 (2026-09-04)</small>

* Merge pull request #98 from foro-sh/fix/publish-runners ([ed85453](https://github.com/foro-sh/foro/commit/ed85453)), closes [#98](https://github.com/foro-sh/foro/issues/98)
* fix(ci): publish from GitHub-hosted runners ([88792f5](https://github.com/foro-sh/foro/commit/88792f5)), closes [#91](https://github.com/foro-sh/foro/issues/91) [pypa/#action-pypi-publish](https://github.com/foro-sh/foro/issues/action-pypi-publish)

## 0.12.0 (2026-09-04)

* Merge branch 'main' into claude/issue-79 ([f539d82](https://github.com/foro-sh/foro/commit/f539d82))
* Merge branch 'main' into claude/issue-79 ([b6bf3cd](https://github.com/foro-sh/foro/commit/b6bf3cd))
* Merge branch 'main' into claude/issue-80 ([f6a0fd8](https://github.com/foro-sh/foro/commit/f6a0fd8))
* Merge branch 'main' into claude/issue-81 ([5c4448f](https://github.com/foro-sh/foro/commit/5c4448f))
* Merge branch 'main' into dependabot/npm_and_yarn/packages/typescript/npm-f07d571036 ([4bb7728](https://github.com/foro-sh/foro/commit/4bb7728))
* Merge branch 'main' into dependabot/uv/packages/python/uv-31eaf12883 ([8e12a2c](https://github.com/foro-sh/foro/commit/8e12a2c))
* Merge branch 'main' into dependabot/uv/packages/python/uv-31eaf12883 ([1de2ad6](https://github.com/foro-sh/foro/commit/1de2ad6))
* Merge branch 'main' into fix/docs-mcp-url ([52c8a0d](https://github.com/foro-sh/foro/commit/52c8a0d))
* Merge pull request #73 from foro-sh/dependabot/npm_and_yarn/packages/typescript/npm-f07d571036 ([a48bf7f](https://github.com/foro-sh/foro/commit/a48bf7f)), closes [#73](https://github.com/foro-sh/foro/issues/73)
* Merge pull request #82 from foro-sh/claude/issue-78 ([0590899](https://github.com/foro-sh/foro/commit/0590899)), closes [#82](https://github.com/foro-sh/foro/issues/82)
* Merge pull request #83 from foro-sh/claude/issue-79 ([c927e84](https://github.com/foro-sh/foro/commit/c927e84)), closes [#83](https://github.com/foro-sh/foro/issues/83)
* Merge pull request #84 from foro-sh/claude/issue-80 ([9926c7f](https://github.com/foro-sh/foro/commit/9926c7f)), closes [#84](https://github.com/foro-sh/foro/issues/84)
* Merge pull request #85 from foro-sh/claude/issue-81 ([329e683](https://github.com/foro-sh/foro/commit/329e683)), closes [#85](https://github.com/foro-sh/foro/issues/85)
* Merge pull request #86 from foro-sh/fix/docs-mcp-url ([6381a55](https://github.com/foro-sh/foro/commit/6381a55)), closes [#86](https://github.com/foro-sh/foro/issues/86)
* Merge pull request #87 from foro-sh/dependabot/github_actions/astral-sh/setup-uv-10.0.1 ([f8e5f7b](https://github.com/foro-sh/foro/commit/f8e5f7b)), closes [#87](https://github.com/foro-sh/foro/issues/87)
* Merge pull request #88 from foro-sh/dependabot/uv/packages/python/uv-31eaf12883 ([faa807d](https://github.com/foro-sh/foro/commit/faa807d)), closes [#88](https://github.com/foro-sh/foro/issues/88)
* Merge pull request #90 from foro-sh/docs/readme-rewrite ([150b951](https://github.com/foro-sh/foro/commit/150b951)), closes [#90](https://github.com/foro-sh/foro/issues/90)
* Merge pull request #91 from foro-sh/ci/blacksmith-runners ([f5be6e5](https://github.com/foro-sh/foro/commit/f5be6e5)), closes [#91](https://github.com/foro-sh/foro/issues/91)
* Merge pull request #92 from foro-sh/fix/mcp-upper-bound ([2a5662a](https://github.com/foro-sh/foro/commit/2a5662a)), closes [#92](https://github.com/foro-sh/foro/issues/92)
* Merge pull request #96 from foro-sh/claude/issue-95 ([f995452](https://github.com/foro-sh/foro/commit/f995452)), closes [#96](https://github.com/foro-sh/foro/issues/96)
* Merge pull request #97 from foro-sh/fix/release-preset-pin ([0403b42](https://github.com/foro-sh/foro/commit/0403b42)), closes [#97](https://github.com/foro-sh/foro/issues/97)
* fix(ci): keep UV_PYTHON off the pytest step ([d92bd48](https://github.com/foro-sh/foro/commit/d92bd48))
* fix(ci): pin the conventionalcommits preset semantic-release renders with ([63fc3a6](https://github.com/foro-sh/foro/commit/63fc3a6)), closes [#91](https://github.com/foro-sh/foro/issues/91)
* fix(plugins): point foro-docs MCP at docs.foro.sh ([0191877](https://github.com/foro-sh/foro/commit/0191877))
* fix(python): restore the mcp <2.0 bound and require fastmcp 3 ([45b06eb](https://github.com/foro-sh/foro/commit/45b06eb)), closes [#88](https://github.com/foro-sh/foro/issues/88)
* fix(typescript): declare node types explicitly for TypeScript 7 ([9e73e13](https://github.com/foro-sh/foro/commit/9e73e13))
* test(python): cover auth logout deleting credentials when revoke fails ([d8f421e](https://github.com/foro-sh/foro/commit/d8f421e))
* test(python): cover auth status/logout/token with no stored login ([7862262](https://github.com/foro-sh/foro/commit/7862262))
* test(python): cover auth token prints exactly the stored token ([6252901](https://github.com/foro-sh/foro/commit/6252901))
* test(python): cover dev CLI killing a server that ignores terminate ([71394c2](https://github.com/foro-sh/foro/commit/71394c2))
* test(python): cover dev CLI listing no tools as none ([ba12b5b](https://github.com/foro-sh/foro/commit/ba12b5b))
* test(python): cover dev CLI reporting DevError without a traceback ([f8a2dbf](https://github.com/foro-sh/foro/commit/f8a2dbf))
* test(python): cover dev CLI reporting the ManifestError reason ([3c1e1f1](https://github.com/foro-sh/foro/commit/3c1e1f1))
* test(python): cover dev CLI terminating the server on Ctrl+C ([ec6bcbb](https://github.com/foro-sh/foro/commit/ec6bcbb))
* test(python): cover egress absent-vs-empty and entry validation ([1132126](https://github.com/foro-sh/foro/commit/1132126))
* test(python): cover egress in the shared manifest case table ([6a201d8](https://github.com/foro-sh/foro/commit/6a201d8))
* test(python): cover insecure config permissions warning on auth status ([bbe6265](https://github.com/foro-sh/foro/commit/bbe6265))
* test(python): cover node dependency-manager bun rejection ([1da8827](https://github.com/foro-sh/foro/commit/1da8827))
* test(python): cover node dependency-manager lockfile detection ([1f14b2a](https://github.com/foro-sh/foro/commit/1f14b2a))
* test(python): cover node dependency-manager override short-circuit ([f4736ca](https://github.com/foro-sh/foro/commit/f4736ca))
* test(python): mirror the platform's full egress case list ([4cd11e2](https://github.com/foro-sh/foro/commit/4cd11e2))
* test(python): rename test_a_non_numeric_mcp_port_names_the_variable ([bb25bc6](https://github.com/foro-sh/foro/commit/bb25bc6))
* test(python): rename test_run_defaults_to_port_8000_without_mcp_port ([3bfd5ec](https://github.com/foro-sh/foro/commit/3bfd5ec))
* test(python): rename test_run_reads_port_from_mcp_port_env ([e949e06](https://github.com/foro-sh/foro/commit/e949e06))
* test(python): tighten logged_in fixture perms and add logged_out fixture ([8cbb9f5](https://github.com/foro-sh/foro/commit/8cbb9f5))
* docs: rewrite README as a dev tool overview ([dcf05c2](https://github.com/foro-sh/foro/commit/dcf05c2))
* docs(python): document the egress field ([c58385e](https://github.com/foro-sh/foro/commit/c58385e))
* feat(python): validate the manifest egress allowlist ([9717cd1](https://github.com/foro-sh/foro/commit/9717cd1)), closes [907/#908](https://github.com/foro-sh/foro/issues/908)
* feat(typescript): add invalid_egress to the rejection union ([d2ac6bf](https://github.com/foro-sh/foro/commit/d2ac6bf)), closes [foro-sh/platform#908](https://github.com/foro-sh/platform/issues/908)
* ci: run workflows on Blacksmith runners ([2101c0e](https://github.com/foro-sh/foro/commit/2101c0e))
* chore(deps-dev): bump the npm group across 1 directory with 2 updates ([1e3a271](https://github.com/foro-sh/foro/commit/1e3a271))
* chore(deps): bump astral-sh/setup-uv from 9.0.0 to 10.0.1 ([6c34f24](https://github.com/foro-sh/foro/commit/6c34f24))
* chore(deps): bump the uv group across 1 directory with 4 updates ([587dab7](https://github.com/foro-sh/foro/commit/587dab7))

## [0.11.0](https://github.com/foro-sh/foro/compare/v0.10.1...v0.11.0) (2026-08-14)

## [0.10.1](https://github.com/foro-sh/foro/compare/v0.10.0...v0.10.1) (2026-08-13)

## [0.10.0](https://github.com/foro-sh/foro/compare/v0.9.3...v0.10.0) (2026-08-13)

## <small>0.9.3 (2026-08-07)</small>

* style: trim the commentary added across this branch ([fb8a4ac](https://github.com/foro-sh/foro/commit/fb8a4ac))
* fix(python): make failed handshakes raise HandshakeError on 3.10 ([9abb91a](https://github.com/foro-sh/foro/commit/9abb91a))
* fix(python): narrow hosts.yml to 0600 even when it already existed ([279160e](https://github.com/foro-sh/foro/commit/279160e))
* fix(python): only append /mcp to a URL that has no path of its own ([25fb67b](https://github.com/foro-sh/foro/commit/25fb67b))
* fix(python): poll the device endpoint before sleeping, not after ([ab2f62c](https://github.com/foro-sh/foro/commit/ab2f62c))
* fix(python): read auth responses as shapes rather than trusting them ([ef8890d](https://github.com/foro-sh/foro/commit/ef8890d))
* fix(python): reject path segments that start with a dash ([d43ae88](https://github.com/foro-sh/foro/commit/d43ae88)), closes [#605](https://github.com/foro-sh/foro/issues/605) [#605](https://github.com/foro-sh/foro/issues/605)
* fix(python): report a missing uv or git instead of raising FileNotFoundError ([598e989](https://github.com/foro-sh/foro/commit/598e989))
* fix(python): stop `auth login --with-token` eating the token as a prompt answer ([8b9a626](https://github.com/foro-sh/foro/commit/8b9a626))
* fix(python): stop foro dev waiting on a server that already died ([2775e06](https://github.com/foro-sh/foro/commit/2775e06))
* fix(python): stop foro.run() silently ignoring an explicit port ([2b3cf79](https://github.com/foro-sh/foro/commit/2b3cf79))
* fix(python): stop the fastmcp import scan reading vendored code ([a0a7486](https://github.com/foro-sh/foro/commit/a0a7486))
* fix(python): survive a non-interactive stdin during auth login ([88b3abb](https://github.com/foro-sh/foro/commit/88b3abb))
* fix(typescript): run the test suite on a glob node 18 can expand ([db35a83](https://github.com/foro-sh/foro/commit/db35a83))
* chore(typescript): keep compiled tests out of the published package ([45b1f14](https://github.com/foro-sh/foro/commit/45b1f14))
* ci: block a release on a red test suite ([bcbabf6](https://github.com/foro-sh/foro/commit/bcbabf6))
* docs: fix typo ([991df9b](https://github.com/foro-sh/foro/commit/991df9b))

## <small>0.9.2 (2026-08-04)</small>

* fix(ci): install packages/typescript deps before the release build ([d1151ff](https://github.com/foro-sh/foro/commit/d1151ff)), closes [foro-sh/foro#49](https://github.com/foro-sh/foro/issues/49)
* fix(typescript): add the @types/node dev dependency node:test needs ([5b980a6](https://github.com/foro-sh/foro/commit/5b980a6))
* test(typescript): wire up the first real manifest-cases test ([d637a3d](https://github.com/foro-sh/foro/commit/d637a3d))

## <small>0.9.1 (2026-08-04)</small>

* test(python): cover manifest_path and is_valid_repo_path directly ([eacca34](https://github.com/foro-sh/foro/commit/eacca34))
* fix(python): close build_path/manifest_path validation gap ([52609ae](https://github.com/foro-sh/foro/commit/52609ae))

## 0.9.0 (2026-08-01)

* feat(python): show foro's banner instead of FastMCP's on startup (#45) ([d36d5e0](https://github.com/foro-sh/foro/commit/d36d5e0)), closes [#45](https://github.com/foro-sh/foro/issues/45)
* fix(python): make scaffolded tool registration hard to break silently (#44) ([96bd892](https://github.com/foro-sh/foro/commit/96bd892)), closes [#44](https://github.com/foro-sh/foro/issues/44)
* ci: run the Python and TypeScript test suites (#47) ([9d827dc](https://github.com/foro-sh/foro/commit/9d827dc)), closes [#47](https://github.com/foro-sh/foro/issues/47)

## <small>0.8.1 (2026-08-01)</small>

* fix(ci): relock the minimal-fastmcp fixture on release (#46) ([ecd297f](https://github.com/foro-sh/foro/commit/ecd297f)), closes [#46](https://github.com/foro-sh/foro/issues/46)

## 0.8.0 (2026-08-01)

* fix(python): address the Docker dev stack over plain HTTP too ([058eb3f](https://github.com/foro-sh/foro/commit/058eb3f))
* fix(python): poll on the interval slow_down sends back ([c40226c](https://github.com/foro-sh/foro/commit/c40226c))
* fix(python): remove hosts.yml when the last login goes ([6c7fd68](https://github.com/foro-sh/foro/commit/6c7fd68))
* fix(python): revoke the real token on logout, by prefix lookup ([ca8de02](https://github.com/foro-sh/foro/commit/ca8de02)), closes [platform#574](https://github.com/platform/issues/574)
* fix(python): show the same token prefix /account does ([b0796b4](https://github.com/foro-sh/foro/commit/b0796b4))
* feat(python): add credential storage and a stdlib HTTP layer ([f6ef6f7](https://github.com/foro-sh/foro/commit/f6ef6f7))
* feat(python): add foro auth login/status/logout/token ([3d77947](https://github.com/foro-sh/foro/commit/3d77947)), closes [foro-sh/foro#30](https://github.com/foro-sh/foro/issues/30) [foro-sh/platform#551](https://github.com/foro-sh/platform/issues/551)
* feat(python): reject a malformed --with-token before sending it ([73d2ad8](https://github.com/foro-sh/foro/commit/73d2ad8))
* docs(python): document foro auth in the package README ([be14d8c](https://github.com/foro-sh/foro/commit/be14d8c))

## 0.7.0 (2026-08-01)

* feat(python): add foro verify ([5947564](https://github.com/foro-sh/foro/commit/5947564))
* refactor(python): extract the MCP handshake out of dev ([ea531e3](https://github.com/foro-sh/foro/commit/ea531e3))

## 0.6.0 (2026-08-01)

* feat(python): add foro.bridge() stdio subprocess proxy ([1b58eed](https://github.com/foro-sh/foro/commit/1b58eed)), closes [#8](https://github.com/foro-sh/foro/issues/8)

## <small>0.5.2 (2026-07-31)</small>

* fix(plugin): point the docs MCP at the deployed server ([113ca47](https://github.com/foro-sh/foro/commit/113ca47))

## <small>0.5.1 (2026-07-31)</small>

* fix(python): pin mcp below 2.0 so uvx foro dev works ([5625184](https://github.com/foro-sh/foro/commit/5625184))

## 0.5.0 (2026-07-29)

* feat(plugin): add the foro Codex plugin with docs MCP and shared skills ([cf3466f](https://github.com/foro-sh/foro/commit/cf3466f))

## 0.4.0 (2026-07-29)

* docs(plugin): run foro init with --yes in the skills ([a277ac8](https://github.com/foro-sh/foro/commit/a277ac8))
* feat(python): add --yes to foro init ([649b04c](https://github.com/foro-sh/foro/commit/649b04c))

## 0.3.0 (2026-07-29)

* feat(plugin): foro Claude Code plugin — docs MCP + create/deploy skills (#21) ([1b726f0](https://github.com/foro-sh/foro/commit/1b726f0)), closes [#21](https://github.com/foro-sh/foro/issues/21)

## <small>0.2.1 (2026-07-29)</small>

* fix(python): make `uvx foro init` work without the cli extra ([4cb45e1](https://github.com/foro-sh/foro/commit/4cb45e1))
* ci: authenticate npm publishes with trusted publishing ([b635aa7](https://github.com/foro-sh/foro/commit/b635aa7))
* ci: relock uv.lock when stamping the release version ([b14228f](https://github.com/foro-sh/foro/commit/b14228f))
* ci: route every npm publish through the release workflow ([da95042](https://github.com/foro-sh/foro/commit/da95042))
* ci: stop setup-node writing an npmrc that suppresses npm OIDC ([fa938b5](https://github.com/foro-sh/foro/commit/fa938b5))

## 0.2.0 (2026-07-29)

* feat(typescript): publish the shared manifest-cases table on npm ([4e21f2c](https://github.com/foro-sh/foro/commit/4e21f2c)), closes [foro-sh/foro#5](https://github.com/foro-sh/foro/issues/5)
* ci: publish each SDK on merge when its package changed, and pin releases to 0.x ([aa1341c](https://github.com/foro-sh/foro/commit/aa1341c))

## 1.4.0 (2026-07-20)

* feat(python): add foro init + foro dev (#15) ([30885b8](https://github.com/foro-sh/foro/commit/30885b8)), closes [#15](https://github.com/foro-sh/foro/issues/15) [foro-sh/foro#5](https://github.com/foro-sh/foro/issues/5) [foro-sh/foro#6](https://github.com/foro-sh/foro/issues/6) [foro-sh/foro#6](https://github.com/foro-sh/foro/issues/6) [#948](https://github.com/foro-sh/foro/issues/948)

## 1.3.0 (2026-07-20)

* feat(python): add foro check + shared manifest test fixtures ([f1e97a3](https://github.com/foro-sh/foro/commit/f1e97a3))

## 1.2.0 (2026-07-20)

* feat(python): add foro.run() runtime shim and foro.secret() helper ([864797c](https://github.com/foro-sh/foro/commit/864797c))

## 1.1.0 (2026-07-20)

* feat(python): add foro CLI entry point with check/init/dev stubs ([2512608](https://github.com/foro-sh/foro/commit/2512608))

## 1.0.0 (2026-07-20)

* fix(ci): correct broken commit-sha pins for third-party actions ([46804cc](https://github.com/foro-sh/foro/commit/46804cc))
* ci: add semantic release workflow ([b16bfde](https://github.com/foro-sh/foro/commit/b16bfde))
* ci: add semantic-release workflow and expand gitignore ([43bd000](https://github.com/foro-sh/foro/commit/43bd000))
* ci: pin github actions to commit shas ([1c4d5c7](https://github.com/foro-sh/foro/commit/1c4d5c7))
* refactor(npm): use scoped package @foro-sh/foro ([2c53946](https://github.com/foro-sh/foro/commit/2c53946))
* docs(commits): add instructions on how to write commit messages ([545b80e](https://github.com/foro-sh/foro/commit/545b80e))
* Add pypi environment to Python publish workflow ([0875238](https://github.com/foro-sh/foro/commit/0875238))
* Initialize SDK monorepo scaffolding ([a788f82](https://github.com/foro-sh/foro/commit/a788f82))
