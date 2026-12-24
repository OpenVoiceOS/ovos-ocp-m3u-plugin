# OCP m3u plugin documentation
<!-- agent-hint
covers: the page list and the flow of one extraction
source: ovos_ocp_m3u_plugin/__init__.py, test/test_extractor.py
generated: no
verify: python3 docs/check_examples.py
see: README.md
-->

The plugin turns the address of a playlist into the address of the first stream in it.
This page shows the flow and lists the pages in reading order.

```mermaid
flowchart TD
    A[Address] --> B{Holds .m3u or pls?}
    B -- no --> C[The plugin does not take it]
    B -- yes --> D[Download the address]
    D --> E{A line starts with http?}
    E -- yes --> F[Return the first such line]
    E -- no --> G[Return the address]
```

## Quickstart

[Install the package](../README.md#install).
A player reaches the installed extractors through one `StreamHandler` of `ovos-plugin-manager`.
For a plain address, the handler uses the first extractor that takes it.
[Use from Python](python.md#how-a-player-reaches-the-plugin) gives the full order.
This code calls the same handler:

```python
from ovos_plugin_manager.ocp import load_stream_extractors

handler = load_stream_extractors()
meta = handler.extract_stream("http://example.com/list.m3u")
print(meta["uri"])
```

Replace the address with the address of your playlist.

## Pages

| Page | What you get there |
|---|---|
| [Playlists](playlists.md) | The addresses that the plugin takes, the result, and the limits |
| [Use from Python](python.md) | The class, the entry points, and the programs that call the plugin |
