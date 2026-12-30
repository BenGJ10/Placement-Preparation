# tools

Scripts that generate the repo's graphics. You only need them to *regenerate* diagrams; editing a `.drawio` file by hand in draw.io works too.

| Script | Output |
|---|---|
| `readme_assets.py` | `assets/banner.svg`, `assets/roadmap.svg`, `assets/rounds.svg` |
| `diagrams/build.py` | `<Subject>/<Section>/diagrams/*.svg` + `*.drawio` |

```bash
cd tools && npm install          # icon set: @tabler/icons (MIT)
cd .. && python3 tools/diagrams/build.py               # all subjects
python3 tools/diagrams/build.py cn_upper_layers        # one module
```

- `gen.py` turns a description (nodes, boxes, edges, lines) into two files with the same layout: the `.svg` that GitHub shows and the editable `.drawio`.
- `kit.py` holds the shared colours and the sequence-diagram helper.
- Each subject has its own modules, for example `cn_basics.py` for Computer Networks.
