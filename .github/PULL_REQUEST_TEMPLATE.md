## Summary

<!-- What payload is added or updated, and which client/version it imitates. -->

## Checklist

- [ ] All JSON files in `payloads/` are valid and pass validation against `schema.json`.
- [ ] `id` is unique and stable; the file is named `<id>.json`.
- [ ] Only declarative fields are used: no executable code, scripts, URLs, or subscription-target overrides.
- [ ] Header values use only static text and whitelisted placeholders (for example `{{hwid_md5_32}}`).
- [ ] `parser.exclude_name_regex` is valid (or `null`) and was tested against sample names.
- [ ] `dpi_preset_ref` references an existing built-in preset identifier, not a URL or path.
- [ ] No secrets, tokens, or private user data are included.
- [ ] `version` was bumped for changes to an existing payload.
