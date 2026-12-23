# OCP m3u plugin
<!-- agent-hint
covers: what the plugin does, install, configuration, one example, the main limits
source: ovos_ocp_m3u_plugin/__init__.py, ovos_ocp_m3u_plugin/config.py, pyproject.toml, test/test_extractor.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This plugin is a stream extractor for OVOS Common Play (OCP), the media playback system of [OpenVoiceOS](https://github.com/OpenVoiceOS).
A stream extractor turns an address into an address that a player can open.
This one downloads a playlist and returns the first line that starts with `http`.

## Install

```bash
uv pip install --prerelease=allow ovos-ocp-m3u-plugin
```

Release 0.0.2, the newest stable release, requires `ovos-plugin-manager` below 1.0.0.
The flag lets uv select a prerelease, which requires `ovos-plugin-manager>=2.1.0,<4.0.0`.

Install the package in the Python environment that runs OpenVoiceOS.
Then restart OpenVoiceOS.

## Configuration

The plugin has no settings. Add nothing to `mycroft.conf`.

`ovos-plugin-manager` loads each installed stream extractor.
To stop this one, uninstall the package.

## Example

```python
from ovos_ocp_m3u_plugin import OCPPlaylistExtractor

extractor = OCPPlaylistExtractor()
print(extractor.extract_stream("http://example.com/list.m3u"))
```

Replace the address with the address of your playlist.
Assume that the address gives this playlist:

```text
#EXTM3U
#EXTINF:0
http://stream.example.com/live
```

The call then returns `{'uri': 'http://stream.example.com/live'}`.

## Limits

- The plugin does not read the `File1=` lines of a PLS file. It returns the address of the `.pls` file.
- Give a plain playlist address. The `m3u//` and `pls//` prefixes do not work.

[Playlists](docs/playlists.md) lists all the limits.

## Documentation

| Page | What you get there |
|---|---|
| [Playlists](docs/playlists.md) | The addresses that the plugin takes, the result, and the limits |
| [Use from Python](docs/python.md) | The class, the entry points, and the programs that call the plugin |
| [OVOS technical manual: OCP plugins](https://openvoiceos.github.io/beta-technical-manual/ocp-plugins/) | The other stream extractors of OCP |

## Related projects

- [ovos-media](https://github.com/OpenVoiceOS/ovos-media) is a media player that calls the stream extractors.
- [ovos-ocp-news-plugin](https://github.com/OpenVoiceOS/ovos-ocp-news-plugin) is a stream extractor for news. It depends on this package.

## License

[Apache-2.0](LICENSE)
