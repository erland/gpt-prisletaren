# Migrering till GPT Byggaren 1.7.1

Källrevision: `9bf46e57fb6ef2b7de0e716f94b15c315675f586` (main, 76 blobbar, samtliga hashverifierade).
Projektversion: 0.5.0 → 0.6.0. Motorversion: 1.7.1. GitHub-arbetsflöde kvarstår.

## Resultat
- Originalmotor: självtest PASS (källa, materialisering, SHA-256, installation och provbygge).
- Säker kopieringsmigrering: äldre `chat_zip`-mål-ID stoppade automatiskt installationsförsök. Profil normaliserad till exakt motorstandard, därefter originalinstallerare och sex paket.
- Fyra befintliga modulernas text, gemensam kärna, assembly, kontrakt, rankingkod och acceptansfixtures är byteidentiska mot källan. Monolitisk instruktion kvar som historisk jämförelsemall; sammanställningen testas byte för byte. Skill-resurser isoleras explicit; övergripande prisjämförelseskill har explicita handoffs till övriga tre.
- Engine-kandidater granskade: ranking är offline-bibliotek, övriga Python-filer är test/byggkod. Ingen ny projektspecifik runtime-Engine; inget fiktivt verktyg eller MCP.
- CI och release använder nu `scripts/` (verifierad installerad motor) och samtliga sex mål; versionsnumret hämtas från taggen vid release.
- Källprojektets 76 ursprungliga filsökvägar kvarstår. Inga borttagna källfiler.
- Två lintvarningar om identiska Markdown-speglar kvarstår avsiktligt. `src/runtime/chatgpt-chat.md` och `src/plugin/prisletaren/...` samt `tools/build.py`, `build-system.json` och `tools/upstream_gpt_byggaren/` är äldre historiska bygg-/regressionsresurser och inte aktiva releasekällor. `src/canonical/instructions.md` bevaras som snapshot. Äldre dokument med tidigare status är historiska; aktuell status i STATUS.md och development-plan.md.
- Slutkontroll: 74 regressionstester, kanonisk lint (0 fel, 2 spegelvarningar), sex distributionsvalideringar, käll- och leveransvalidering, SHA-256. Taggsimulering ingår i CI.
- Ej verifierat: GitHub CI på PR, installation/hostacceptans i de sex värdmiljöerna, levande prisjämförelse och kassa. Ingen release godkänd.

Historisk migrationsrapport för 1.6.19 finns kvar. Maskinell initialrapport `MIGRATION-REPORT.json` visar den automatiska kopieringsmigreringens ursprungliga fynd; denna rapport beskriver efterföljande korrigeringar och verifierat slutresultat.
