# Story publishing API

A FastAPI learning project for drafting, reviewing and publishing stories. The first milestone is a small API that keeps unpublished drafts out of public results.

## Planned milestones

- [ ] Create a draft with a title and body, and validate both fields with Pydantic.
- [ ] Store drafts in PostgreSQL and restrict edits to their authors.
- [ ] Publish a draft and expose the published version through a read-only endpoint.
- [ ] Test validation, permissions and publication with pytest.

## First acceptance test

Create a draft, request the public story list and confirm the draft is absent. Publish it, then check that the same list returns it exactly once.
