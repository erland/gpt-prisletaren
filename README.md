# Prisletaren

Svensk assistent för prisjämförelser av nya fysiska produkter. Identifierar exakt produktvariant, söker aktuella butikserbjudanden och jämför verifierbara totalpriser inklusive frakt.

## Version 0.6.0

- Fyra modulära Skills med gemensam kanonisk kärna i `src/canonical/` och exakt sammanställning enligt `canonical/assembly.json`.
- Sex jämbördiga distributionsmål: ChatGPT Chat, OpenAI Plugin, Claude Project, Claude Skills, Claude Plugin och OpenCode.
- `prisletaren/ranking.py` är oförändrat deterministiskt stöd för offline-validering och sortering; det hämtar inte priser och är inte ett deklarerat runtimeverktyg.
- Verifierad, beräknad, indikativ respektive okänd frakt/totalpris redovisas separat. Butikens faktiska köpbarhet har företräde framför aggregatorns uppgift.
- Ingen MCP-server eller separat Prisletaren Engine krävs. Webbåtkomst är ett krav för live-prisjämförelser i samtliga värdmiljöer.

## Bygg och verifiera
```sh
python -m pip install -r requirements-build.txt
export PYTHONDONTWRITEBYTECODE=1
python scripts/lint_gpt_project.py --project-root . --json
python scripts/validate_generated_delivery.py --project-root . --require-current-targets
python scripts/build_distributions.py --project-root . --version 0.6.0 --targets project,chat,plugin,claude_project,claude_skills,claude_plugin,opencode
python scripts/validate_distributions.py --project-root .
python scripts/validate_generated_delivery.py --project-root . --require-current-targets --project-zip dist/prisletaren-project-0.6.0.zip --dist-dir dist
python -m unittest discover -s tests -v
(cd dist && sha256sum -c SHA256SUMS.txt)
```

Motorn är installerad oförändrad från GPT Byggaren 1.7.1. GitHub Actions bygger med projektversionen i CI och taggens version vid release. `dist/` och `build/` är genererade, inte källkod.

## Användning

Välj ett paket för din värdmiljö, följ dess README/START-HERE och aktivera webbåtkomst där det stöds. Utan verifierbara webbkällor ska assistenten uttryckligen avstå från att hävda ett aktuellt lägsta pris.

## Status och historik

Se [STATUS.md](STATUS.md), [runtimeparitet](docs/runtime-parity.md), [utvecklingsplan](docs/development-plan.md) och [migrationsrapport](docs/migration-gpt-byggaren-1.7.1.md).
Äldre paketbyggare, speglar och historiska dokument har bevarats för spårbarhet, inte för aktiv releasebyggning. Se migrationsrapporten för exakt avgränsning.
