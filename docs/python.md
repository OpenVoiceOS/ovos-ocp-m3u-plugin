# Use from Python
<!-- agent-hint
covers: the class, its members, the entry points, the programs that call it
source: ovos_ocp_m3u_plugin/__init__.py, ovos_ocp_m3u_plugin/config.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/playlists.md
-->

This page is for a developer who calls the plugin or changes it.
It describes the class and the way that other programs find it.

## The class

`ovos_ocp_m3u_plugin.OCPPlaylistExtractor` is a subclass of `OCPStreamExtractor` from `ovos-plugin-manager`.

| Member | What it does |
|---|---|
| `supported_seis` | Gives the stream extractor ids (SEIs): `m3u`, `pls` |
| `validate_uri(uri)` | Returns `True` when the plugin takes the address |
| `extract_stream(uri, video=True)` | Downloads the address and returns a `dict` with the key `uri`. It ignores `video` |

The constructor accepts an optional `ocp_settings` dictionary.
The plugin keeps the `m3u` section of it and reads no key from that section.

## Entry points

| Group | Name | Object |
|---|---|---|
| `opm.ocp.extractor` | `ovos-ocp-m3u-plugin` | `ovos_ocp_m3u_plugin:OCPPlaylistExtractor` |
| `opm.ocp.extractor.config` | `ovos-ocp-m3u-plugin.config` | `ovos_ocp_m3u_plugin.config:OCPPlaylistExtractorConfig` |

The value of the second entry point is `{"m3u": {}}`.

## How a player reaches the plugin

The `StreamHandler` of `ovos-plugin-manager` creates each installed extractor with no arguments.
For each address, it does these steps:

1. When the address starts with a registered prefix, it calls the extractors of that prefix in turn, until one raises no error.
   The `uri` of the result replaces the address.
   The handler repeats this step while the address starts with a registered prefix.
   A result with no `uri` ends the step.
2. It then asks each extractor whether it takes the resulting address, and calls the first one that does.
   When that call raises an error, it asks the next one.
3. When step 2 gives no result, it keeps the result of step 1, or returns the address.

Thus a different extractor can handle an address before this plugin does.

These programs use the handler:

- [ovos-media](https://github.com/OpenVoiceOS/ovos-media) resolves the address of a media entry before playback.
- [ovos-audio](https://github.com/OpenVoiceOS/ovos-audio) resolves the tracks of each play request to its audio service.
- [ovos-ocp-pipeline-plugin](https://github.com/OpenVoiceOS/ovos-ocp-pipeline-plugin) reads the list of SEIs to filter search results.

---
[← Prev](playlists.md) · [Home](index.md)
