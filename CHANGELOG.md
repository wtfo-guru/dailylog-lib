<!-- markdownlint-configure-file { "MD024": false } -->
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-12-23

## Added

feat: frozendict support

### Changed

- poetry update reconciled a security issue urllib2 => 2.7.0 # 0.2.5-dev4
- use ruff instead of isort,black # 0.2.5-dev7
- migrated poetry to uv project (hopefully fixing docutils security issues)
- boiler plate support

## [0.2.4] - 2026-01-08

### Changed

- poetry update reconciled a security issue in the urllib3 dependency

## [0.2.2] - 2025-05-04

### Fixed

- deprecated usage warning for write_yaml_file

## [0.2.1] - 2025-05-04

### Fixed

- kwargs args type for debug, info, warning, error, critical methods of Logger

## [0.2.0] - 2025-05-04

### Added

- module logger, class Logger

## [0.1.0] - 2025-04-30

- _First release._
