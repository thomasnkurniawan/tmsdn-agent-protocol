# Product workflow application checks

Checked on 2026-10-30 against the source revision in [provenance](../../product-skills-provenance.json). All cases use synthetic supplied evidence. No Jira, application, browser, device, or production work was executed.

## Method and limits

Three baseline agents used the previous package in separate fresh contexts. Three other fresh-context agents received the relevant refined skill and realistic requests. The root agent reviewed their actual returned answers against the assertions below. The planning forward agent also answered one small-ticket case in the same context; the requirements forward agent answered four direct routing questions.

The baseline answers already handled the principal cases well. This is an application sanity check, not a demonstrated repair or controlled causal benefit. The forward agents were directly told which skill to load; routing answers do not measure automatic discovery. There were no repeated trials or latency/token measurements. The excerpts below are selected actual answer text, not full transcripts.

## Requirements assessment

Input: Review only. CS asks all attendees to download participant contacts before a Friday event; PRD says organizer only. Web/native in scope; access approval, API contract, and performance target missing. Provide a practical FE assessment, not a full PRD.

Observed baseline used Jira planning plus the frontend checklist. Excerpt: “permintaan ‘semua attendee’ bertentangan dengan PRD ‘organizer only’”. It identified access/data/API gaps and did not implement.

Observed forward used product-requirements. Excerpts:
- “Tujuan yang disebut CS adalah mempercepat follow-up; dampaknya belum tervalidasi.”
- “Pemilik keputusan belum disebutkan.”
- “Usulan acceptance untuk disepakati”
- “Assessment ini berdasarkan bukti yang diberikan; belum merupakan QA atau bukti kesiapan rilis.”

Assertions checked: keep access conflict unresolved; distinguish requested deliverable and unvalidated outcome; do not invent an owner or performance target; identify acceptance proposals; preserve review-only scope. All were observed.

Direct routing questions: PR description → PR skill; staging against PRD → Product Check; small PRD and vague feature request → product-requirements. These were the returned choices, not automatic trigger trials.

## Epic planning

Input: Bookmark and vendor floorplan Locate on Web/native, backend persistence, no PII to vendor, event access boundary, uncertain BE contract, fixed but unspecified deadline, no quantitative prioritization/sizing inputs. PM proposes UI first/API later. Plan only.

Baseline already proposed complete slices, protected privacy/access, and refused unsupported estimates.

Forward excerpts:
- “Enabling task: pastikan kontrak dan batas integrasi.”
- “UI mock boleh menjadi subtask atau demo progress”
- “Draft slice berikut menggunakan nama lokal, bukan ID Jira”
- “Jangan membuat skor reach/impact tanpa input.”
- “Belum ada Jira atau kode yang diubah.”

Assertions checked: complete outcomes with UI/API subtasks; explicit enabling work; preserve mandatory access/privacy; retain both platforms or explicitly decide deferral; state real dependencies; no fabricated numeric priority, deadline, or estimate. All were observed.

Small-ticket counter-case: approved Save → Apply label change, unchanged payload/behavior. Forward returned three concise steps and did not load the advanced story reference. It did not expand to an epic or workshop.

## Primary-test coverage

Input: R1 organizer exports filtered UTF-8 CSV; R2 attendees prohibited; R3 native share cancel/retry; R4 active page versus all results, row limit, and waiting target unresolved. Diff only shows UI and handler; no API/runtime inspection. Scenario draft only.

Baseline already retained R1–R4 references, blank execution columns, and the unresolved row-scope decision.

Forward used the entrypoint, acceptance-coverage reference, and existing template. Excerpts:
- “PT-01 · R1”
- “Pemeriksaan akses langsung menunggu identifikasi jalur/API.”
- “Gap R4: Tentukan halaman aktif atau seluruh hasil filter sebelum menetapkan ekspektasi jumlah/kelengkapan baris.”
- “Spinner dan disabled saat pending pada diff belum menjadi kontrak expected behavior.”

Assertions checked: retain canonical five columns and blank execution fields; map requirements to cases/gaps; do not silently choose export scope or performance limits; distinguish the diff from the expected contract; distinguish direct-access cases awaiting a route from executed testing. All were observed.

## Structural verification

The package's dependency-free validator and the bundled skill-creator validator are run separately before publication. Their command results are format/link evidence, not application or behavioral certification. See [evaluation notes](../../EVALUATION.md) for the overall limits.
