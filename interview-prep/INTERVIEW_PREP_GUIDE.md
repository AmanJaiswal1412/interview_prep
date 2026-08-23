# Interview Preparation Guide — Python Full Stack + AI Developer (2026–27)
**For: Aman Jaiswal | Target: FastAPI + React + AI-integrated roles | 10–18 LPA**

This guide is built directly off your resume and current experience (ISPARK, Phoenixrise, Callmaster Analytics, HRMS) and your known gap areas (LangChain, RAG, vector DBs, Docker, AWS). Use it to prepare story-based answers, not memorized scripts.

---

## 1. How Interviews Are Structured in 2026–27 (2–3 YOE, Python/AI roles)

Most companies hiring for "Python Full Stack + AI" at your level run 3–5 rounds:

1. **Screening call** (recruiter/HR) — background, notice period, comp expectations
2. **Technical Round 1** — DSA/problem-solving + Python fundamentals (live coding, 45–60 min)
3. **Technical Round 2** — System design / project deep-dive + FastAPI/React specifics
4. **AI/GenAI Round** (increasingly common in 2026) — LLM integration, prompt engineering, RAG basics, cost/latency tradeoffs
5. **Hiring Manager / Culture round** — behavioral, ownership, past project narrative

Companies are now routinely testing "can you actually ship an AI feature into production" rather than pure LeetCode — this favors you because you've done it (Deepgram + OpenAI in Callmaster Analytics). Lean into that hard.

---

## 2. Core Python Questions You Must Nail

- Mutable vs immutable types, and what breaks when you use a mutable default argument
- `@staticmethod` vs `@classmethod` vs instance method
- Generators/iterators, `yield` vs `return`, memory implications for large datasets (relevant to your Deepgram transcript processing)
- GIL — what it is, how it affects multithreading vs multiprocessing, when you'd use `asyncio` instead
- Decorators — write one from scratch (e.g., a timing or logging decorator) — expect this live
- Context managers (`with`) — write a custom one using `__enter__`/`__exit__`
- Exception handling design — custom exception classes for API error responses (tie to your FastAPI error handling)
- Shallow vs deep copy
- List comprehension vs generator expression — when each is appropriate for large-scale data (call recordings, HR records)

**Practice tip:** Be ready to write 2–3 of these live on a shared editor without an IDE's autocomplete.

---

## 3. FastAPI / Backend — Deep Dive Questions

Since FastAPI is your strongest listed skill, expect probing questions, not surface-level ones:

- How does FastAPI achieve async performance vs Django/Flask? What's actually happening under the hood (Starlette + ASGI + uvicorn)?
- Dependency Injection in FastAPI (`Depends`) — how have you used it? (e.g., DB session injection, auth dependency for HRMS admin routes)
- Pydantic models — validation, `BaseModel` vs `dataclass`, response models vs request models, and how you'd version an API schema
- Background tasks (`BackgroundTasks`) vs Celery — when would you use each? (Relevant: Deepgram transcription is a good candidate for background/async job processing — be ready to explain how you actually implemented this)
- JWT authentication — token expiry, refresh token flow, where you store tokens on the frontend and why (XSS/CSRF tradeoffs)
- Rate limiting and API throttling — have you implemented any, and how would you for a public-facing analytics API?
- Sync vs async DB drivers with MySQL (are you using `pymysql`/`SQLAlchemy` sync, or async with `databases`/`asyncpg`-style drivers?) — be honest about what you've used and explain the tradeoff even if it's sync
- How would you design pagination + filtering for a candidate search API with 100k+ HRMS records?

**Your strongest story:** "Built 30+ production APIs across HRMS and analytics" — have 2–3 of these ready to describe end-to-end: request → validation → business logic → DB → response, including one failure you hit and fixed.

---

## 4. React.js — What You'll Be Asked

- Controlled vs uncontrolled components
- `useEffect` dependency array pitfalls — stale closures, infinite loops
- State lifting vs Context API vs Redux — when did you choose one over another for your dashboards?
- How do you handle API loading/error states in a dashboard with multiple async calls? (Tie to your HRMS/analytics dashboards)
- Performance: `useMemo`/`useCallback`, why re-renders happen, `React.memo`
- How did you structure components for the HRMS recruitment module (candidate pipeline, interview tracking)? Expect a whiteboard/verbal component-tree question.

---

## 5. Database / MySQL — Expect Real Scenarios, Not Just Syntax

- Indexing — when to add one, composite index order, and a real example from your HRMS or analytics schema
- N+1 query problem — have you hit this, how did you fix it?
- Normalization vs denormalization tradeoff for a reporting/dashboard table (real-time dashboards were in your resume — this WILL come up)
- Query optimization: `EXPLAIN`, slow query log basics
- Transactions and isolation levels — relevant if HRMS has concurrent interview-stage updates
- Schema design: be ready to draw the candidate/job/interview schema from memory

---

## 6. AI/GenAI Round — Your Differentiator AND Your Gap

Your OpenAI + Deepgram production experience is genuinely rare at 2.5 YOE — lead with it. But be ready to be pushed past what you've shipped into what you *understand conceptually*, since 2026 interviewers assume most candidates have used an LLM API and now probe deeper:

**You'll likely be asked to explain, even if not implemented:**
- Prompt engineering — few-shot vs zero-shot, how you structured prompts for call-summary generation, how you handled hallucination/inconsistent output in production
- Token limits and cost control — how do you chunk long call transcripts before sending to OpenAI? (You almost certainly solved this for Callmaster Analytics — narrate it precisely)
- RAG (Retrieval-Augmented Generation) — **this is your flagged gap.** At minimum be able to explain: embeddings → vector store → similarity search → context injection into prompt → generation. You don't need to have built one, but you must be able to describe the pipeline coherently and say "I've studied this and have a prototype in progress" rather than going blank.
- Vector databases (Pinecone, Weaviate, FAISS, pgvector) — know the concept of embedding similarity search even if you haven't used one in production yet
- LangChain / LlamaIndex — know what problem they solve (orchestration of LLM calls, chaining, memory) even at a conceptual level
- How would you reduce latency in an AI pipeline with speech-to-text (Deepgram) followed by an LLM call (OpenAI)? Streaming responses, async processing, caching repeated queries

**Action item before interviews:** Build one small RAG demo (even a toy project — PDF Q&A bot using OpenAI + FAISS/pgvector) so you can speak from direct experience rather than theory. This single project would close your biggest gap fast.

---

## 7. System Design (Right-Sized for Your Level)

You won't get Google-scale design questions, but expect "design X for our product" style:

- Design the Callmaster Analytics pipeline from scratch: call recording → storage (S3) → Deepgram transcription (async/queue) → OpenAI analysis → DB → dashboard. Practice drawing this exact flow — it's literally your own project.
- Design an HRMS candidate pipeline with role-based access (recruiter vs admin vs interviewer permissions)
- How would you scale the Deepgram transcription pipeline if call volume grew 50x? (Queue-based processing — Celery/RabbitMQ/SQS — this is where your Docker/AWS gap will get probed, so have an honest, thoughtful answer even without hands-on production use)

---

## 8. Behavioral / STAR Stories to Prepare

Prepare 5–6 STAR (Situation, Task, Action, Result) stories from your actual work. Strong candidates from your resume:

1. **Building Callmaster Analytics end-to-end** — ownership story, especially the Deepgram + OpenAI integration challenges
2. **Reducing manual HR workflow effort through automation** — quantify if possible (even roughly)
3. **A bug or production issue you fixed under pressure** — SDLC/maintenance work you listed
4. **A disagreement or tradeoff decision** — e.g., choosing sync vs async, a schema design debate, or a frontend architecture choice
5. **Moving from Django (Phoenixrise) to FastAPI (ISPARK)** — what you learned, why FastAPI fit better for the analytics platform
6. **A time you had to learn something fast** — good opening for pivoting into your RAG/LangChain learning plan

---

## 9. Questions to Ask the Interviewer (Shows Seniority Despite 2.5 YOE)

- "What does your current AI/LLM stack look like — are you using RAG, agents, or mostly direct API calls?"
- "How is the team handling LLM cost and latency at scale?"
- "What's the biggest technical debt in the current backend, and where do you see the next 6 months of architecture work going?"
- "How is deployment/CI-CD handled — is there room for me to grow into more DevOps/AWS ownership?" (turns your gap into a growth narrative)

---

## 10. Two-Week Prep Priority (Given Your Known Gaps)

| Priority | Action |
|---|---|
| 1 | Build a small RAG demo (OpenAI + FAISS or pgvector) — closes your biggest interview gap |
| 2 | Review Docker basics — build/run a container for one of your existing FastAPI projects |
| 3 | Get comfortable narrating the Callmaster Analytics architecture end-to-end without notes |
| 4 | Practice 3 live Python coding problems (decorators, generators, a small API design problem) |
| 5 | Skim AWS EC2/S3 basics — you have "Basic" listed, be ready for one or two conceptual questions |
| 6 | Write out and rehearse your 5–6 STAR stories out loud |

---

*Guide generated based on your resume and current job search profile (target: Noida/Gurugram/Bengaluru/remote, 10–18 LPA, Python/FastAPI/AI-focused roles).*
