# Collaborative Documents

## Purpose

Use a collaborative document when feedback becomes span-level and a coherent section or
draft exists. Chat is usually better for the first short probes. A document is better
for inline reactions, direct rewrites, suggestions, paragraph movement, and late-stage
review.

## Trigger

Move or mirror the canonical artifact into a collaborative document when:

- the user is refining rather than discovering the basic topic;
- the artifact is long enough that quoted feedback becomes cumbersome;
- comments need stable anchors;
- multiple revision passes or asynchronous review are likely;
- direct editing would provide higher-quality evidence than abstract discussion.

Do not force a document integration. Fall back to a local Markdown file with stable
line or paragraph identifiers.

## Adapter boundary

Treat the editor as an interchangeable adapter with capabilities such as:

```text
create_document
read_document
update_document
get_revision
list_comments
add_comment
list_suggestions
accept_suggestion
reject_suggestion
```

Google Drive or Google Docs MCP tools may implement this interface when available. Do
not make the writing-partner architecture depend on one vendor's exact tool schema.

## Canonical ownership

Record:

- document ID or file path;
- current revision ID;
- selected tab or section;
- last imported comment/suggestion cursor;
- whether the document or local file is canonical.

Avoid two silently diverging canonical drafts. If chat and document copies differ,
resolve the source of truth before substantial revision.

## Feedback importer

Represent an inline comment or suggestion as:

```yaml
document_id:
revision_id:
comment_or_suggestion_id:
author:
timestamp:
anchor:
  tab_id:
  start_index:
  end_index:
  quoted_text:
  surrounding_text:
feedback:
  raw_comment:
  replies:
  status:
  user_replacement_text:
interpretation:
  proposed_issue:
  proposed_scope:
  confidence:
```

Store the raw event before interpreting it.

## Evidentiary rules

- A spontaneous direct user rewrite is strong evidence.
- An explicit rejected suggestion is useful negative evidence.
- An accepted suggestion is evidence of acceptance in this context, not necessarily a
  global voice preference.
- A resolved comment does not prove the proposed change was accepted.
- A comment anchored to one span is local unless the user states broader scope.
- An AI-authored comment or suggestion is not evidence about the user until the user
  reacts to it.
- Preserve before-and-after text and revision IDs when possible.

## Recommended refinement loop

```text
canonical draft
  -> document revision
  -> user inline comments and edits
  -> import raw events
  -> diagnose local vs. structural issues
  -> apply or propose changes
  -> user accepts/rejects/rewrites
  -> update canonical revision
  -> selectively update hypotheses
```

Do not respond to every comment with a separate conversational message. Batch related
changes and surface only ambiguous or consequential decisions.

## Privacy and access

Use the minimum document permissions needed. Do not broaden sharing, copy unrelated
comments, or ingest other documents without the user's direction. Store stable IDs and
small anchored excerpts rather than duplicating entire external documents into the
feedback ledger.
