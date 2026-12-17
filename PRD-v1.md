# Atoms Research · Product requirements v1

**Goal** · A student or creator uploads a source, asks a question and checks the answer against the exact passage. A second session can continue the conversation. A different user cannot find the passage.

**Starter today** · React searches three fixed notes through FastAPI with literal keyword matching. No uploads, retrieval model or Gemini calls. [Engineering and deployment requirements](ENGINEERING.md) apply to every feature below.

## Release path · approximately two weeks after setup

| Order | Deliverable | Exit test |
|---|---|---|
| R1 | Google sign-in, knowledge bases, document drawer, direct private R2 uploads | A valid PDF survives refresh. A second account gets 404 for its ID. |
| R2 | Text extraction, batched embeddings and Qdrant search | A restart halfway through resumes without duplicate chunks. |
| R3 | LangChain retrieval, Gemini answer stream, citations, follow-ups | A cited passage opens the correct page. An absent fact yields an explicit insufficient evidence response. |
| R4 | History, deletion, reindex, quota handling and evaluation | Removing a file immediately excludes it. Rebuild reproduces search from stored originals. |

### Screens and interaction

- /library lists bases, document counts, last update and processing state. Create, rename or delete a base with confirmation. Empty state offers a sample or upload.
- /bases/:id shows a document rail, chat and evidence pane. On mobile, sources open in a keyboard accessible sheet. Preserve draft and scroll position during source inspection.
- /chats/:id restores messages, source labels and interrupted responses. Highlight the selected passage, show page or section, and issue a fresh short-lived file link on demand.
- Show uploaded, extracting, embedding, ready, failed and deleting states. Include completed/total batches and retry the failed batch. Distinguish no evidence, expired link, unsupported scan and provider outage.

### API · relative to /api/v1

| Method and path | Input → output |
|---|---|
| POST /bases · GET /bases | {name} → {id,name} · list owned bases |
| PATCH or DELETE /bases/{id} | {name} or confirmation → updated base or deletion job |
| POST /bases/{id}/uploads | {name,mime,bytes,sha256} → {documentId,putUrl,expiresAt} |
| POST /documents/{id}/complete | Verify stored size and type → 202 {jobId} |
| GET /bases/{id}/documents | Cursor page of documents and progress |
| POST /jobs/{id}/step · GET /jobs/{id} | Process one leased batch or inspect {state,done,total,error} |
| POST /bases/{id}/questions | {conversationId?,question} → streamed metadata, text, citations, done events |
| GET /bases/{id}/chats · GET /chats/{id} | Owned conversation list or paged messages |
| GET /documents/{id}/source | {page,excerpt,downloadUrl} for requested chunkId |
| DELETE /documents/{id} · POST /bases/{id}/reindex | 202 {jobId} |

Use fetch streaming with a final JSON fallback. Persist the user message once, key assistant output to the same request, mark disconnects incomplete and provide explicit retry. Never display fabricated references while waiting.

### Implementation decisions

1. Accept UTF-8 TXT and text PDFs up to 10 MiB and 100 pages initially. Check magic bytes, extraction time and decoded size. Reject encrypted PDFs, scans without text and malformed files with actionable messages. Keep OCR for later.
2. Extract page-aware text with pypdf. Start with 700-token chunks and 100-token overlap within page boundaries. Keep section and page provenance. Hash content and embedding configuration. Use deterministic UUIDs from owner, document, version and ordinal for idempotent upserts.
3. Use LangChain text splitters and Gemini embeddings via the backend. Persist embedding model, dimensions and version. Verify dimensions before creating a cosine collection. Batch at most 16 chunks per step. Store a checkpoint after each batch. Switch the active index generation only after all batches succeed.
4. Rewrite follow-ups using bounded history. Retrieve eight candidates filtered by owner, base and active generation. Check document access and ready status in MongoDB again. Deduplicate to five passages. Calibrate confidence on the evaluation set. With weak evidence, abstain. Treat retrieved text as untrusted data.
5. Supply numbered passages to Gemini. Validate returned citation IDs against retrieved IDs. Resolve exact quotes server-side. Suppress unsupported statements. Never stream unchecked references as final. Keep prior source labels but redact deleted content and invalidate derived chat excerpts.
6. Tombstone first, remove Qdrant points and R2 objects, then finalize metadata deletion. Retry incomplete cleanup. Store source manifests independently of Qdrant.

### Storage and tests

MongoDB atoms_research holds knowledge_bases(ownerId,name), documents(baseId,sha256,key,state,version), jobs(documentId,cursor,leaseUntil), conversations(baseId,updatedAt) and messages(conversationId,role,text,citations,status). Include ownerId throughout. Unique active document on ownerId + baseId + sha256. Index messages by conversationId + createdAt. Qdrant research_documents payload includes ownerId, baseId, documentId, version, page, ordinal and text. R2 uses atoms-research/{ownerId}/{documentId}/original.

Run 20 labeled answerable prompts and 5 absent facts against fixed sample PDFs. Proposed release gate ≥17/20 retrieval hits in top five, 5/5 abstentions, zero invalid source IDs and zero cross-user hits. Test duplicate upload, revoked access, mixed tenants, quota exhaustion and losing the vector collection.

**Next release** · URL ingestion with private-address and redirect checks, AI news feeds, near-duplicate detection, comparisons, research summaries and export. No autonomous web browsing in v1. Port topic selection and evidence checks from lib/server/flows/topics.ts and content.ts as independent Python logic.
