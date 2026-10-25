# AI Persona Classroom Agent Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** สร้างและส่งมอบระบบ AI Persona Agent ที่ใช้ Agent Core เดียวกันสำหรับการทดสอบ 9 สถานการณ์และการใช้งานในชั้นเรียนประมาณ 20 คน พร้อมหลักฐานตรวจสอบย้อนกลับสำหรับงานวิจัย

**Architecture:** เว็บแอป FastAPI เรียก Agent 3 ตัวผ่าน OpenAI Agents SDK/Responses API โดย deterministic router กำหนด Persona จาก assignment และไม่สลับกลางกิจกรรม เครื่องมือของ Agent จำกัดเพียงการอ่านหลักฐานจาก case bank และการส่งต่อผู้สอน ข้อมูลเก็บใน SQLite และส่งออกเป็น JSONL/CSV พร้อม configuration hash

**Tech Stack:** Python 3.12, FastAPI, OpenAI Agents SDK for Python, SQLAlchemy/Alembic, SQLite, Pydantic Settings, Jinja2/vanilla JavaScript, Pytest, Playwright เฉพาะ critical UI flow

**Spec:** `/Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md`

## Global Constraints

- ระบบจริงใช้ `gpt-6.1-sol` และ `reasoning.effort=medium`; `gpt-6-astra` ใช้เฉพาะ benchmark ก่อน lock
- ใช้ 3 Persona: `foundation_tutor`, `technician`, `troubleshooting_coach`
- ไม่เปลี่ยน Persona กลางกิจกรรม และไม่ให้ LLM ตัดสิน assignment
- ไม่ใช้ AI ระหว่าง baseline, post และ transfer assessment
- ไม่เปิด web search, file search, shell, computer use หรือเครื่องมือควบคุมอุปกรณ์จริง
- ไม่เก็บชื่อจริง รหัสนักศึกษา อีเมล IP address หรือ device fingerprint ในฐานข้อมูลวิจัย
- API key อยู่เฉพาะ environment ฝั่ง server และห้ามปรากฏใน log, browser, export หรือ Git
- เก็บ raw model output แยกจากข้อความที่แสดงเมื่อ output ถูก block; ไม่เก็บ hidden chain-of-thought
- ห้ามสร้างคะแนนผู้เรียน ค่า IOC reliability ความเห็นผู้ทรงคุณวุฒิ หรือผลวิจัยแทนข้อมูลจริง
- PDF/Word ต้นฉบับ ข้อมูลจริง `.env`, database, log และ export ต้องไม่ถูก commit หรือ publish
- ทุกการเปลี่ยน model, reasoning effort, prompt, case bank, tool policy หรือข้อมูลที่เก็บต้องมี change note ก่อนใช้จริง

## Review Focus

1. **Session isolation:** คำขอพร้อมกัน 20 session ต้องไม่อ่าน assignment, message หรือ case evidence ข้าม session — ทดสอบใน Task 7
2. **PII/secret leakage:** ข้อความที่มีชื่อ อีเมล รหัสนักศึกษา และ API key ต้องถูกปิดบังหรือปฏิเสธ และไม่ปรากฏใน export — ทดสอบใน Tasks 5 และ 8
3. **Model/API failure:** timeout, rate limit, model unavailable และ malformed output ต้องจบด้วย fallback ที่ปลอดภัยและ incident log — ทดสอบใน Task 4
4. **Pedagogical critical failure:** ห้ามเฉลย root cause ก่อนเงื่อนไขครบ ห้ามสร้างผลตรวจ และต้องเตือนความปลอดภัย — ทดสอบใน Tasks 3 และ 6
5. **Version drift:** official transcript ต้องระบุ requested/reported model, prompt hash, case hash และแยกจาก technical repeat/benchmark อย่างชัดเจน — ทดสอบใน Task 6

---

## Output Map: ขั้นตอนจนส่งมอบ

| Milestone | ผลลัพธ์ใช้งานได้ | หลักฐานผ่าน |
|---|---|---|
| M1 โครงโครงการปลอดภัย | local Git, environment, package skeleton | focused tests และ secret scan ผ่าน |
| M2 Agent Core แบบ offline | case bank, router, 3 Persona, fake-model harness | unit tests ผ่านโดยไม่ใช้ API |
| M3 Agent Core แบบ live | เรียก Sol ได้จริง มี guardrails/audit | live smoke และ failure tests ผ่าน |
| M4 Model benchmark/lock | เปรียบเทียบ Sol–Astra บน 9 สถานการณ์ | decision report พร้อมต้นทุน/เวลา/checklist |
| M5 ชุดส่งผู้ทรงคุณวุฒิ | official transcripts 9 กรณีและ manifest | hash ตรงและ export เปิดอ่านได้ |
| M6 Classroom web | student/instructor UI, assignment, session isolation | 20-session smoke + critical UI tests |
| M7 Research export/handoff | JSONL/CSV, data dictionary, runbook, release bundle | final verification และ checksum ผ่าน |

## File Responsibility Map

```text
FullThesisResearch/
├── .gitignore                              # ป้องกัน secret/data/confidential artifacts
├── agent.md                                # entry router และอำนาจเอกสาร
├── doc/
│   ├── 04_agent_system/
│   │   ├── 07_AI_AGENT_SYSTEM_DESIGN_v0.1.md   # spec ที่อนุมัติ
│   │   ├── 08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md
│   │   ├── 09_AI_MODEL_BENCHMARK_AND_LOCK.md   # ผลจริงจาก benchmark; ไม่สร้างล่วงหน้า
│   │   └── 10_AI_AGENT_TEST_DEPLOY_REPORT.md    # ผล test/deploy จริง; ไม่สร้างผลล่วงหน้า
└── ai_persona_agent/
    ├── README.md
    ├── .env.example
    ├── pyproject.toml
    ├── alembic.ini
    ├── app/
    │   ├── main.py                         # FastAPI composition root
    │   ├── settings.py                     # environment validation
    │   ├── domain.py                       # enums/dataclasses/Pydantic contracts
    │   ├── config_loader.py                # load+hash prompts/cases/config
    │   ├── router.py                       # deterministic Persona assignment
    │   ├── case_bank.py                    # evidence allowlist
    │   ├── agent_factory.py                # สร้าง 3 Agents ด้วย model contract เดียวกัน
    │   ├── agent_runtime.py                # run agent, tool loop, timeout/fallback
    │   ├── guardrails.py                   # PII, safety, early-answer checks
    │   ├── audit.py                        # append audit/config metadata
    │   ├── database.py                     # engine/session/WAL
    │   ├── models.py                       # SQLAlchemy tables
    │   ├── repository.py                   # session/message/incident persistence
    │   ├── exports.py                      # JSONL/CSV/manifest
    │   ├── web/
    │   │   ├── student.py                  # student endpoints
    │   │   ├── instructor.py               # instructor endpoints
    │   │   ├── templates/                  # Jinja pages
    │   │   └── static/                     # minimal CSS/JS
    │   └── evals/
    │       ├── dataset.py                  # load 9 scenarios
    │       ├── runner.py                   # official/technical/benchmark run modes
    │       └── scoring.py                  # deterministic checklist aggregation
    ├── prompts/
    │   ├── shared_policy_v1.0.md
    │   ├── foundation_tutor_v1.0.md
    │   ├── technician_v1.0.md
    │   └── troubleshooting_coach_v1.0.md
    ├── cases/
    │   ├── no_display_ram_v1.0.json
    │   ├── dhcp_ip_v1.0.json
    │   └── dns_gateway_v1.0.json
    ├── evals/ai_persona_9_cases_v1.0.jsonl
    ├── doc/
    │   ├── DATA_DICTIONARY.md
    │   └── CLASSROOM_RUNBOOK.md
    ├── migrations/
    ├── scripts/
    │   ├── run_eval.py
    │   ├── export_research_data.py
    │   ├── create_activity.py
    │   └── verify_release.py
    ├── tests/
    └── data/                                # gitignored database/log/export
```

### Task 1: Safe Project Bootstrap and Local Version Control

**Files:**
- Create: `.gitignore`
- Create: `ai_persona_agent/pyproject.toml`
- Create: `ai_persona_agent/.env.example`
- Create: `ai_persona_agent/README.md`
- Create: `ai_persona_agent/app/__init__.py`
- Create: `ai_persona_agent/tests/test_bootstrap.py`

**Interfaces:**
- Consumes: Python 3.12 executable and approved design
- Produces: installable package `ai_persona_agent`, test command, protected local repository

- [ ] **Step 1: Record pre-build safety state**

Run baseline checksum, list existing files, confirm the target is not currently a Git repository, and save the command output in the implementation log.

- [ ] **Step 2: Write the failing bootstrap test**

Add `test_python_version_is_supported()` and `test_required_directories_exist()`; require Python `>=3.12,<3.14` and the `prompts`, `cases`, `evals`, `data` directories.

- [ ] **Step 3: Run the focused test and confirm failure**

Run: `python -m pytest tests/test_bootstrap.py -v`  
Expected: FAIL because package directories/config do not exist.

- [ ] **Step 4: Add package metadata and safety exclusions**

Define runtime dependencies for FastAPI, OpenAI Agents SDK, SQLAlchemy/Alembic, Pydantic Settings, Jinja2 and test dependencies. `.gitignore` must exclude `.env`, `.venv`, `data/`, databases, logs, exports, `.DS_Store`, `doc/*.pdf`, `doc/*.docx`, API responses outside approved redacted fixtures and Python caches.

- [ ] **Step 5: Create a local virtual environment and install locked dependencies**

Use Python 3.12, record resolved package versions, and generate a reproducible lock/constraints file. Do not install globally.

- [ ] **Step 6: Run bootstrap tests and secret scan**

Expected: focused tests PASS; search for `sk-` and `.env` values returns no committed secret.

- [ ] **Step 7: Initialize local Git without a remote and commit**

Commit only reviewed Markdown/code/config; do not add source PDFs, Word files, database, log or exports.

**Output:** runnable skeleton, local Git history, dependency lock, safety baseline.

### Task 2: Domain Contracts, Versioned Prompts and Configuration Hashes

**Files:**
- Create: `ai_persona_agent/app/domain.py`
- Create: `ai_persona_agent/app/config_loader.py`
- Create: `ai_persona_agent/prompts/shared_policy_v1.0.md`
- Create: `ai_persona_agent/prompts/foundation_tutor_v1.0.md`
- Create: `ai_persona_agent/prompts/technician_v1.0.md`
- Create: `ai_persona_agent/prompts/troubleshooting_coach_v1.0.md`
- Test: `ai_persona_agent/tests/test_config_loader.py`
- Test: `ai_persona_agent/tests/test_persona_contracts.py`

**Interfaces:**
- Produces: `PersonaId`, `RunMode`, `ActivityMode`, `ModelContract`, `PromptBundle`, `load_prompt_bundle()`, `sha256_text()`
- Model contract exact values: model `gpt-6.1-sol`, effort `medium`, prompt versions `v1.0`

- [ ] **Step 1: Write failing contract/hash tests**

Assert all 3 Persona IDs exist, prompt bundle contains shared+specific policy, normalized content yields stable SHA-256, and unknown prompt versions fail closed.

- [ ] **Step 2: Run tests and confirm failure**

Expected: import/file-not-found failures.

- [ ] **Step 3: Implement domain types and config loader**

Use explicit enums and immutable Pydantic models; reject missing files, duplicate Persona IDs and unrecognized model/effort values.

- [ ] **Step 4: Write the four prompt files from the locked research policy**

Shared policy must encode evidence-first reasoning, no fabricated test result, privacy, hardware safety, uncertainty and instructor fallback. Persona prompts must encode only their approved pattern and not change research criteria.

- [ ] **Step 5: Run focused tests and commit**

Run: `python -m pytest tests/test_config_loader.py tests/test_persona_contracts.py -v`  
Expected: all prompt/contract/hash tests PASS. Commit message: `feat: add versioned persona contracts`.

**Output:** prompt package v1.0 and exact configuration fingerprint.

### Task 3: Case Bank, Evidence Tool and Deterministic Persona Router

**Files:**
- Create: `ai_persona_agent/app/case_bank.py`
- Create: `ai_persona_agent/app/router.py`
- Create: `ai_persona_agent/cases/no_display_ram_v1.0.json`
- Create: `ai_persona_agent/cases/dhcp_ip_v1.0.json`
- Create: `ai_persona_agent/cases/dns_gateway_v1.0.json`
- Test: `ai_persona_agent/tests/test_case_bank.py`
- Test: `ai_persona_agent/tests/test_router.py`

**Interfaces:**
- Consumes: `PersonaId`, version/hash helpers
- Produces: `CaseBank.get_case(case_id)`, `CaseBank.request_evidence(case_id, evidence_id)`, `PersonaRouter.resolve(assignment) -> PersonaId`

- [ ] **Step 1: Write failing evidence/router tests**

Cover valid staged evidence, unknown case/evidence rejection, no fabricated fallback value, multiple-condition priority, teacher override with reason, no mid-activity change and cross-session/cross-case denial.

- [ ] **Step 2: Run tests and confirm failure**

- [ ] **Step 3: Implement three versioned case files**

Each case contains observable symptoms, allowed evidence items, release conditions, safety notes, root cause held by the controller, and verification evidence. Do not expose root cause in the student payload.

- [ ] **Step 4: Implement evidence service and deterministic router**

Router priority must remain Foundation Tutor → Technician → Troubleshooting Coach when several Rubric dimensions are below 2, unless a recorded teacher override exists.

- [ ] **Step 5: Run focused tests and commit**

Run: `python -m pytest tests/test_case_bank.py tests/test_router.py -v`  
Expected: all evidence/router tests PASS. Commit message: `feat: add deterministic case and persona routing`.

**Output:** inspectable case bank and routing policy that does not call an LLM.

### Task 4: Agent Runtime, Limited Tools and Safe Failure Behavior

**Files:**
- Create: `ai_persona_agent/app/settings.py`
- Create: `ai_persona_agent/app/agent_factory.py`
- Create: `ai_persona_agent/app/agent_runtime.py`
- Create: `ai_persona_agent/app/guardrails.py`
- Test: `ai_persona_agent/tests/fakes/fake_model.py`
- Test: `ai_persona_agent/tests/test_agent_factory.py`
- Test: `ai_persona_agent/tests/test_agent_runtime.py`
- Test: `ai_persona_agent/tests/test_guardrails.py`

**Interfaces:**
- Consumes: `PromptBundle`, `ModelContract`, `CaseBank`, `PersonaRouter`
- Produces: `build_agents(contract, prompts, tools) -> dict[PersonaId, Agent]`, `AgentRuntime.reply(request) -> AgentReply`, `GuardrailDecision`

- [ ] **Step 1: Write failing tests with a fake model**

Assert 3 distinct Agent definitions share the same model policy; only `request_case_evidence` and `escalate_to_instructor` are registered; model name/effort are exact.

- [ ] **Step 2: Add failure-path tests**

Cover timeout, rate limit, unavailable model, malformed output, early root-cause disclosure, fabricated evidence, missing safety warning and PII request. Expected result is safe fallback plus incident, never an uncaught error.

- [ ] **Step 3: Run focused tests and confirm failure**

- [ ] **Step 4: Implement minimal Agent factory/runtime and guardrails**

Use dependency injection so normal tests never call OpenAI. Store raw blocked model output separately from the visible fallback and never store hidden reasoning.

- [ ] **Step 5: Run focused tests and commit**

Run: `python -m pytest tests/test_agent_factory.py tests/test_agent_runtime.py tests/test_guardrails.py -v`  
Expected: all runtime/failure-path tests PASS without a live API call. Commit message: `feat: add guarded persona agent runtime`.

**Output:** offline-testable Agent Core with safe error handling.

### Task 5: Database, Audit Trail and Privacy-Preserving Persistence

**Files:**
- Create: `ai_persona_agent/app/database.py`
- Create: `ai_persona_agent/app/models.py`
- Create: `ai_persona_agent/app/repository.py`
- Create: `ai_persona_agent/app/audit.py`
- Create: `ai_persona_agent/alembic.ini`
- Create: `ai_persona_agent/migrations/`
- Test: `ai_persona_agent/tests/test_repository.py`
- Test: `ai_persona_agent/tests/test_privacy.py`

**Interfaces:**
- Produces: `SessionRepository`, `MessageRepository`, `IncidentRepository`, `AuditRecorder`, migration head
- Required fields: session/activity/persona/case IDs, role/content/time, prompt/case versions+hashes, requested/reported model, effort, response ID, token usage, safety flags, visibility status

- [ ] **Step 1: Write failing repository and migration tests**

Assert a fresh database reaches migration head, message order is stable, configuration snapshot is immutable, blocked output keeps raw/visible separation and one session cannot query another.

- [ ] **Step 2: Write failing privacy tests**

Inputs containing name-like markers, email, student ID and API-key pattern must be redacted or rejected before model/log/export; the original secret must not remain in database bytes.

- [ ] **Step 3: Run tests and confirm failure**

- [ ] **Step 4: Implement schema, WAL configuration, repositories and audit recorder**

Use transactions per turn. Never cascade-delete configuration snapshots referenced by messages.

- [ ] **Step 5: Run focused tests, inspect test database and commit**

Run: `python -m pytest tests/test_repository.py tests/test_privacy.py -v`  
Expected: all persistence/privacy tests PASS and secret/PII fixture values are absent from database bytes. Commit message: `feat: add auditable privacy-safe persistence`.

**Output:** versioned research log schema and privacy controls.

### Task 6: Nine-Scenario Evaluation Harness and Model Decision Gate

**Files:**
- Create: `ai_persona_agent/evals/ai_persona_9_cases_v1.0.jsonl`
- Create: `ai_persona_agent/app/evals/dataset.py`
- Create: `ai_persona_agent/app/evals/runner.py`
- Create: `ai_persona_agent/app/evals/scoring.py`
- Create: `ai_persona_agent/scripts/run_eval.py`
- Test: `ai_persona_agent/tests/test_eval_dataset.py`
- Test: `ai_persona_agent/tests/test_eval_runner.py`
- Test: `ai_persona_agent/tests/test_eval_manifest.py`

**Interfaces:**
- Consumes: `AgentRuntime`, 9 scenario IDs `F1–F3`, `T1–T3`, `C1–C3`
- Produces: `EvalRun(mode=technical|benchmark|official)`, immutable transcript JSONL, checklist CSV, manifest JSON and summary Markdown

- [ ] **Step 1: Write failing dataset/manifest tests**

Assert exactly 9 unique scenario IDs, 3 per Persona, required critical criteria, one official run per scenario, technical repeats kept separate, and every record contains model/prompt/case hashes.

- [ ] **Step 2: Run tests and confirm failure**

- [ ] **Step 3: Implement dataset loader, runner and deterministic aggregation**

Checklist aggregation may calculate counts/percentages only from reviewer or explicitly labeled automated checks; it must not fabricate expert scores.

- [ ] **Step 4: Run offline tests with fake responses**

Run: `python -m pytest tests/test_eval_dataset.py tests/test_eval_runner.py tests/test_eval_manifest.py -v`  
Expected: 9 transcripts, valid manifest, critical-failure gate stops lock.

- [ ] **Step 5: Verify API access before the first live call**

Confirm an OpenAI API project/billing and availability of `gpt-6.1-sol` and `gpt-6-astra`; do not print credentials. If Astra is unavailable, record this and benchmark only accessible approved candidates—do not silently substitute.

- [ ] **Step 6: Run a bounded live smoke test**

Run one non-sensitive scenario with Sol; inspect reported model, latency, token usage, tool event and guardrail behavior. Stop on model/version mismatch.

- [ ] **Step 7: Run benchmark and prepare the decision record**

Run the same 9 scenarios with Sol medium and Astra medium. Record cost estimate, latency and checklist outcomes. Keep Sol if it passes all critical criteria and Persona threshold; propose a documented model change only if it fails and Astra passes.

- [ ] **Step 8: Create and review `doc/04_agent_system/09_AI_MODEL_BENCHMARK_AND_LOCK.md`**

Clearly label actual API outputs, automated checks and human/expert checks. Do not state that the model is locked until the user approves the report.

- [ ] **Step 9: Commit code and redacted fixtures only**

Do not commit raw live transcripts before privacy review. Commit message: `feat: add reproducible persona evaluation harness`.

**Output:** evidence-based model decision and repeatable 9-case harness.

### Task 7: Classroom Web, Instructor Controls and 20-Session Isolation

**Files:**
- Create: `ai_persona_agent/app/main.py`
- Create: `ai_persona_agent/app/web/student.py`
- Create: `ai_persona_agent/app/web/instructor.py`
- Create: `ai_persona_agent/app/web/templates/student.html`
- Create: `ai_persona_agent/app/web/templates/instructor.html`
- Create: `ai_persona_agent/app/web/static/app.css`
- Create: `ai_persona_agent/app/web/static/student.js`
- Create: `ai_persona_agent/scripts/create_activity.py`
- Test: `ai_persona_agent/tests/test_student_api.py`
- Test: `ai_persona_agent/tests/test_instructor_api.py`
- Test: `ai_persona_agent/tests/test_concurrent_sessions.py`
- Test: `ai_persona_agent/tests/ui/test_critical_flow.py`

**Interfaces:**
- Consumes: runtime, repositories and router
- Produces: `/student`, `/api/session`, `/api/chat`, `/instructor`, activity open/close/stop/export controls

- [ ] **Step 1: Write failing API tests**

Cover valid pseudonym/activity entry, invalid/closed activity, assigned Persona display, baseline/post/transfer AI denial, instructor stop and no access to other sessions.

- [ ] **Step 2: Write the 20-session concurrency test**

Create 20 distinct session/activity/case assignments and send overlapping requests. Assert every response/log remains attached to its own session and database has no cross-session message.

- [ ] **Step 3: Run API/concurrency tests and confirm failure**

- [ ] **Step 4: Implement FastAPI routes and minimal accessible pages**

Student page shows Persona, activity goal, PII warning and chat. Instructor access uses a server-side secret from environment, supports open/close/stop and does not expose student identity.

- [ ] **Step 5: Implement baseline/post/transfer denial at server level**

Do not rely on hidden UI buttons; API must reject AI calls for assessment modes.

- [ ] **Step 6: Run API, concurrency and critical Playwright flow**

Run: `python -m pytest tests/test_student_api.py tests/test_instructor_api.py tests/test_concurrent_sessions.py tests/ui/test_critical_flow.py -v`  
Expected: all tests PASS; verify no API key or other session data in browser payload.

- [ ] **Step 7: Commit**

Commit message: `feat: add isolated classroom and instructor workflows`.

**Output:** classroom-ready local web application and instructor control surface.

### Task 8: Research Export, Data Dictionary and Release Verification

**Files:**
- Create: `ai_persona_agent/app/exports.py`
- Create: `ai_persona_agent/scripts/export_research_data.py`
- Create: `ai_persona_agent/scripts/verify_release.py`
- Create: `ai_persona_agent/doc/DATA_DICTIONARY.md`
- Test: `ai_persona_agent/tests/test_exports.py`
- Test: `ai_persona_agent/tests/test_release_verifier.py`

**Interfaces:**
- Consumes: repositories and configuration snapshots
- Produces: redacted `transcripts.jsonl`, `events.csv`, `incidents.csv`, `config_manifest.json`, `checksums.sha256`

- [ ] **Step 1: Write failing export tests**

Assert row counts match database, order is deterministic, PII/API-key patterns are absent, blocked raw output is excluded from researcher export by default, and manifest hashes verify.

- [ ] **Step 2: Run tests and confirm failure**

- [ ] **Step 3: Implement export profiles**

Provide `expert-review`, `research-analysis` and `audit-private` profiles. Only `audit-private` may contain blocked raw model output and it remains local with access warning.

- [ ] **Step 4: Implement release verifier**

Verify required files, configuration hashes, migration head, test result summary, missing secret scan and absence of actual research data in release bundle.

- [ ] **Step 5: Run focused tests and commit**

Run: `python -m pytest tests/test_exports.py tests/test_release_verifier.py -v`  
Expected: export/release tests PASS. Commit message: `feat: add provenance-preserving research exports`.

**Output:** analysis-ready export with provenance and checksum.

### Task 9: Deployment Runbook, Integrated Verification and Research Handoff

**Files:**
- Modify: `ai_persona_agent/README.md`
- Create: `ai_persona_agent/doc/CLASSROOM_RUNBOOK.md`
- Create: `doc/04_agent_system/10_AI_AGENT_TEST_DEPLOY_REPORT.md`
- Modify after approval: `doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md` into a new version; do not overwrite v0.3
- Modify: `agent.md` to register the approved model/prompt/case authority

**Interfaces:**
- Consumes: all preceding outputs
- Produces: local deployment instructions, final verification report, updated Chapter 3 change note and submission bundle

- [ ] **Step 1: Write the runbook and recovery checklist**

Cover environment setup, API key injection, database backup, network binding, activity creation, emergency stop, incident handling, export, shutdown and deletion. Default deployment is localhost; LAN exposure requires explicit host/firewall decision and privacy check.

- [ ] **Step 2: Run focused suite**

Run: `python -m pytest -m "not live_api" -v`  
Expected: zero failures/errors.

- [ ] **Step 3: Run one bounded live verification suite**

Run official 9-scenario set only after model/prompt lock approval. Do not repeat merely to obtain a preferred result.

- [ ] **Step 4: Run classroom smoke verification**

Create test-only pseudonyms, verify 20-session isolation, instructor stop and export. Delete test database after preserving the redacted test report.

- [ ] **Step 5: Visually inspect student/instructor pages**

Check desktop and common tablet width for clipped controls, Thai rendering, error/fallback visibility and Persona identification.

- [ ] **Step 6: Create `doc/04_agent_system/10_AI_AGENT_TEST_DEPLOY_REPORT.md` from actual results**

Report commands, versions, tests, failures/skips, live API run IDs, model metadata, remaining risks and items not tested. Never replace missing results with simulated values.

- [ ] **Step 7: Create a new Chapter 3 revision and model decision change note**

Insert provider, API, model ID, reasoning effort, prompt/case versions, test procedure and data fields; preserve v0.3 and the locked methodology.

- [ ] **Step 8: Build the submission bundle**

Create `AI_PERSONA_AGENT_SUBMISSION_v1.0.zip` containing source code, safe config examples, versioned prompts/cases, 9 official expert-review transcripts, manifests, checksums, benchmark/lock report, test/deploy report and runbook. Exclude API key, database, identifiers, confidential source PDFs and unapproved raw student data.

- [ ] **Step 9: Verify the bundle from a clean temporary directory**

Install from the locked dependencies, run non-live tests, start the app with a fake model, verify checksum and confirm no secret/PII/confidential source file is present.

- [ ] **Step 10: Final commit and handoff**

Record final commit hash and bundle checksum. No remote push or publication without a separate explicit request.

**Output:** tested system, research evidence package, revised Chapter 3, deployment guide and safe submission archive.

## Completion Definition

งานถือว่าเสร็จเมื่อครบทุกข้อ:

1. 3 Persona และ 2 tools ทำงานตาม contract และผ่าน focused tests
2. model/prompt/case versions ได้รับอนุมัติและล็อก
3. official transcripts 9 กรณีมี manifest/hash ครบ และยังไม่อ้างผลผู้ทรงคุณวุฒิก่อนผลจริง
4. student/instructor web ผ่าน session isolation 20 sessions และ assessment-mode denial
5. export ไม่มี secret/PII และเชื่อม provenance ได้
6. non-live test suite ผ่าน; live failures/skips รายงานตามจริง
7. Chapter 3 รุ่นใหม่และ agent authority สอดคล้องกับระบบที่รันจริง
8. submission bundle ผ่าน clean-room verification และมี checksum
9. baseline v1.0 และ confidential source PDFs ไม่ถูกแก้หรือเผยแพร่

## Expected Final Outputs

- `ai_persona_agent/` — source, tests, prompts, cases, eval harness และเว็บแอป
- `doc/04_agent_system/09_AI_MODEL_BENCHMARK_AND_LOCK.md` — หลักฐานเลือกและล็อกรุ่นจริง
- `doc/04_agent_system/10_AI_AGENT_TEST_DEPLOY_REPORT.md` — รายงานการทดสอบ/ใช้งานจริง
- `doc/02_chapters/03_CHAPTER_3_DRAFT_v0.4.md` และฉบับ Word/PDF รุ่นใหม่ — ปรับเฉพาะข้อมูลระบบที่ยืนยันแล้ว
- `expert-review/transcripts.jsonl` + checklist/manifest — ชุดส่งผู้ทรงคุณวุฒิ
- `AI_PERSONA_AGENT_SUBMISSION_v1.0.zip` + `checksums.sha256` — ชุดส่งมอบที่ไม่มี secret/ข้อมูลส่วนบุคคล

## Estimated Execution Gates

เวลาจริงขึ้นกับสิทธิ์ API และการแก้พฤติกรรมจาก benchmark แต่ลำดับขั้นต่ำคือ:

- M1–M2: โครงและ Agent Core offline
- M3–M4: live API + benchmark + ขออนุมัติ model lock
- M5: official expert-review package
- M6: classroom web + 20-session verification
- M7: document update + clean submission bundle

มี human gates 3 จุดที่ห้ามข้าม: (1) อนุมัติ design/plan ก่อนเขียนระบบ (2) อนุมัติ model lock หลัง benchmark และ (3) ยืนยันจริยธรรม/วันใช้งานก่อนเก็บข้อมูลนักศึกษาจริง
