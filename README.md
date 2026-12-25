# Soilhosting

Map files for [Soilguessr](https://soilguessr.com): the places its games are played on, hosted here so the game can
load them.

- `maps/`: one JSON file per map (each under 3 MB), in the shape Soilguessr reads:
  `{"name": ..., "spots": [{"lat", "lng", "label"?, "panoId"?, "heading"?, "soil"?}]}`
- `world/`: the world map file.

Where each map came from, and its licence, is listed in `SOURCES.md`.
