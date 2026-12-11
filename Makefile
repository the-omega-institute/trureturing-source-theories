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

.PHONY: erdos699-prime-gap
PRIME_GAP_ENDPOINT ?= 2147483648
erdos699-prime-gap: export PRIME_GAP_ENDPOINT := $(value PRIME_GAP_ENDPOINT)
erdos699-prime-gap: Meta/erdos699-prime-gap/mise.toml
	@mise -C Meta/erdos699-prime-gap exec -- trureturing-erdos699-prime-gap "$$PRIME_GAP_ENDPOINT"

.PHONY: figure-eight-f9
figure-eight-f9: Meta/figure-eight-f9/mise.toml
	@mise -C Meta/figure-eight-f9 exec http:trureturing-figure-eight-f9 -- trureturing-figure-eight-f9

.PHONY: kneser-embeddings
kneser-embeddings: Meta/kneser-embeddings/mise.toml
	@mise -C Meta/kneser-embeddings exec http:trureturing-kneser-embeddings -- trureturing-kneser-embeddings
