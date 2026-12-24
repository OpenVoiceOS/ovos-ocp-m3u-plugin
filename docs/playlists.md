# Playlists
<!-- agent-hint
covers: which addresses the plugin takes, which line it returns, failures and limits
source: ovos_ocp_m3u_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/python.md
-->

This page tells you which addresses the plugin takes and what it returns.
It also lists the limits.

## Which addresses the plugin takes

The plugin takes an address that holds the text `.m3u` or the text `pls`.
The text can be at any position in the address. The test is case-sensitive.

| Address | The plugin takes it |
|---|---|
| `http://example.com/list.m3u` | yes |
| `http://example.com/list.pls` | yes |
| `http://example.com/live.m3u8` | yes |
| `http://example.com/stream?format=pls` | yes |
| `http://example.com/LIST.M3U` | no |
| `http://example.com/song.mp3` | no |

An HLS playlist ends with `.m3u8`, and `.m3u8` holds `.m3u`.
Thus the plugin also takes HLS playlists.

## What the plugin returns

The plugin downloads the address. It splits the text at each newline character.
It returns the first line that starts with `http`, as `{"uri": line}`.
It ignores the other lines.

| Playlist line | Result |
|---|---|
| `http://stream.example.com/live` | returned |
| `https://stream.example.com/live` | returned |
| `#EXTINF:0` | skipped |
| `File1=http://stream.example.com/live` | skipped |
| `tracks/song.mp3` | skipped |

When no line starts with `http`, the plugin returns the address that you gave it.

## When the download fails

The plugin does not catch a request error. The caller receives the exception.
The `StreamHandler` of `ovos-plugin-manager` catches it and logs the type of the error.
When no other extractor gives a result, the handler returns the address unchanged.

## Limits

- **PLS files.** A PLS file holds its streams in lines such as `File1=http://...`.
  The plugin skips these lines and returns the address of the `.pls` file.
- **Prefixes.** The plugin registers the `m3u//` and `pls//` prefixes, but it does not remove them.
  The request for such an address fails. A skill must give the plain playlist address.
- **Relative entries.** The plugin does not resolve a relative path against the playlist address.
- **CRLF line endings.** The returned address keeps the carriage return at its end.
- **One stream.** The plugin returns one line. It does not return the other entries of the playlist.
- **HTTP status.** The plugin does not examine the status code. It reads the body of an error page in the same way.
- **Large or endless responses.** The plugin reads the full response before it reads a line.
  The request has no time limit.

---
[← Prev](index.md) · [Home](index.md) · [Next →](python.md)
