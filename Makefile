.DEFAULT_GOAL := help
PROJECT := src/TheoryDigestion/TheoryDigestion.csproj
COMMANDS := ingest search-atoms show-atom atom-context migrate-atom-context source-dispatch decompose settle settle-context-check settle-batch settle-clear retire-sources cover cover-batch cover-gid-check
.PHONY: help build test $(COMMANDS)

help:
	@cat README.md

build:
	dotnet build "$(PROJECT)" -c Release -p:RestoreLockedMode=true --nologo

test: build
	dotnet test tests/TheoryDigestion.Tests -c Release -p:RestoreLockedMode=true --nologo
	@python3 -m unittest discover -s tests -p 'test_*.py' -v

export SOURCE SOURCES ATOM_ID GID ATOMS REQUEST REQUESTS PLAN ALLOW_MISSING SELECTION TEXT STATE LIMIT DEFAULT SPLIT_AT DRY_RUN MODE WRITE SOURCE_REVISION TRUTH_BRANCH TRUTH_EXPORT SOURCE_COMMIT EXPORT_SHA256

$(COMMANDS): build
	@bash scripts/digestion.sh "$@"

.PHONY: scan-template-check
scan-template-check: export SCAN_RESULT := $(value SCAN_RESULT)
scan-template-check:
	@mise -C Meta/scan-template exec http:trureturing-scan-template -- /usr/bin/env -C "$(CURDIR)" trureturing-scan-template "$${SCAN_RESULT:?SCAN_RESULT is required}"
