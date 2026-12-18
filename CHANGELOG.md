# [2.0.0](https://github.com/diodonfrost/terraform-azure-function-app-nuke/compare/v1.1.1...v2.0.0) (2026-02-07)


### Bug Fixes

* **function:** use archive_file resource instead of data source ([21342f5](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/21342f5c08db32a4cb2181b92a2663d9dd9d8487))
* **terraform:** change default scheduler cron expression ([bbbe90f](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/bbbe90f984d824ef00f4858ce87b5b59eddd350d))


### Features

* **outputs:** add resource_group_name output ([fb1f321](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/fb1f3216066db539bf55ddd905cc80d1b5e37364))
* **providers:** upgrade to AzureRM provider v4.x ([a7a627a](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/a7a627a51a759b58c12341ae2d4101f5d2939dfa))


### BREAKING CHANGES

* **providers:** the module now requires the AzureRM provider `>= 4.0.0, < 5.0` ([a7a627a](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/a7a627a51a759b58c12341ae2d4101f5d2939dfa))
* **application_insights:** the module no longer creates an Application Insights resource and its outputs are removed. Pass the connection string of an existing instance through the `application_insights` variable ([9e6c02a](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/9e6c02a67347af775be26960f5c1e9772ad07ca2))



## [1.1.1](https://github.com/diodonfrost/terraform-azure-function-app-nuke/compare/v1.1.0...v1.1.1) (2025-08-25)


### Bug Fixes

* **python:** remove transitive dependencies ([96caf14](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/96caf14ed997dae0186bb6f936197dd3f7ccc229))

# [1.1.0](https://github.com/diodonfrost/terraform-azure-function-app-nuke/compare/v1.0.0...v1.1.0) (2025-08-13)


### Features

* **function:** parameterize python version ([18b1946](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/18b19461a995cb312c53d8a30f078d7d727dac95))
* **monitoring:** add diagnostic settings for function app ([501b5d6](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/501b5d6cf2801662618e6f5e484307a62e3f17c7))
* **terraform:** add automatic service plan name generation ([b5ad6e3](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/b5ad6e3294db0a9af3689c5c57b12f6ac92e970f))
* **terraform:** add OpenTofu compatibility with versions.tofu ([bdd10a0](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/bdd10a08fa3b636d717fa9d984cfef81d1cb23a0))
* **terraform:** bump python  runtime to 3.12 ([fc029e5](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/fc029e5bc70aa2720adad021192b103c03764fc4))
* **terraform:** implement automatic storage account name generation ([d026794](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/d0267943b7986f9611eb20484c786cca7eb9a55c))

# [1.0.0](https://github.com/diodonfrost/terraform-azure-function-app-nuke/compare/v0.10.0...v1.0.0) (2025-07-22)


### Bug Fixes

* **deps:** constrain azurerm provider to versions ([c5f7eb5](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/c5f7eb5fa1787ecdd18ac2fa44cc99fcc82206fd))


### Features

* **terraform:** refactor application insights configuration ([bff4afd](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/bff4afd469cec0e6cf110b603a8bc021ef4f73e3))


### BREAKING CHANGES

* **terraform:** the `enable_application_insights` boolean variable is replaced by the `application_insights` object ([bff4afd](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/bff4afd469cec0e6cf110b603a8bc021ef4f73e3))

# [0.10.0](https://github.com/diodonfrost/terraform-azure-function-app-nuke/compare/v0.9.0...v0.10.0) (2023-09-17)


### Bug Fixes

* **function:** support resource groups with no tags ([4644835](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/464483573f4bc213eeb85197a7ceace3fbbc75fb))


### Features

* **terraform:** change function app replacement ([316221e](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/316221e9cc03c1f73d691cbd370247bea3f5bcbe))
* **terraform:** freeze archive provider version to 2.3.0 ([f752d0d](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/f752d0da9c7edd84920722949318087de41e694a))

# [0.9.0](https://github.com/diodonfrost/terraform-azure-function-app-nuke/compare/38cb98db5560a4e662a17d472c580546e9cc1e64...v0.9.0) (2023-06-27)


### Features

* **python:** add nuke scheduler ([38cb98d](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/38cb98db5560a4e662a17d472c580546e9cc1e64))
* **terraform:** deploy azure function ([d20dfbc](https://github.com/diodonfrost/terraform-azure-function-app-nuke/commit/d20dfbc35e758d4cf7d7acad557e50f11062ed62))
