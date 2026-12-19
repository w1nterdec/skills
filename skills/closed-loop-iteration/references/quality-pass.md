# Quality-pass variant for sites and READMEs

- Check live output against source, because deployed pages drift from local files through caching, partial deploys, and manual edits.

- Check every link and image reference, including anchors, feeds, sitemaps, and badges, and confirm each returns success.

- Check structured data and metadata by parsing them, not by eyeballing tags. Confirm descriptions are unique per page and canonical URLs point where they should.

- Check data truthfulness. Recompute displayed numbers such as stats cards, counts, and dates from their source and compare.

- Check consistency across themes, templates, and sibling documents, since drift between near-duplicate surfaces is where regressions hide.

- Check build reproducibility from a clean state and confirm sync or deploy records match the remote head before pushing.

Run `scripts/link-check.py` and `scripts/feed-validate.py` for the mechanical checks instead of improvising them each round.
