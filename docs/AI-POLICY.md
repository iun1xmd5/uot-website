
### `docs/AI-POLICY.md`

```markdown
# AI usage policy — WS4 / WS6

Applies to any AI feature added to the site or the WS4 backend.

## Hard rules

1. **API keys live server-side only.** Never in client JavaScript, never
   in the repo, never in the build output. A key in `index.html` is a
   public key.
2. **No AI call on donor PII without consent.** The current consent text
   does not cover third-party AI processing. If a feature needs it, the
   consent text must be updated first, and existing donors re-consented.
3. **Human review before write.** AI output is a draft. Nothing the model
   produces is stored in the database until a human clicks "accept".
4. **Audit log.** Every AI call on donor data logs: who triggered, which
   record, which model, when.
5. **Minimum data.** Send the model only what the task needs. A
   "draft first email" task does not need the donor's phone number.

## Approved use cases

- Drafting personalised donor emails (human edits, human sends)
- Research briefs on prospect organisations (human verifies every fact)
- English↔Swahili translation drafts (human proofreads before publish)
- Drafting proposals after the Case for Support exists

## Not approved at current scale

- ML scoring of donors (use the weighted formula in the WS4 API)
- Predictive churn / lapsed-donor modelling
- Sentiment analysis of correspondence
- Chatbot (a static FAQ page does the job until traffic justifies it)

## Data residency

Anthropic, OpenAI and Google send prompts to servers outside Tanzania.
That is a PDPA 2022 question. Before enabling any cloud AI on donor data,
WS6 confirms one of:

- The chosen provider offers an African or EU data region and we use it
- A local model (Ollama) is used instead
- Donors are explicitly consented to third-party AI processing

## What this means in the code

- `api/main.py` reads `ANTHROPIC_API_KEY` from the environment only
- `POST /api/prospects/research` returns `{"review_required": true}`
- No AI endpoint writes to the database directly
- The admin UI has an "accept / reject" step for every AI draft
