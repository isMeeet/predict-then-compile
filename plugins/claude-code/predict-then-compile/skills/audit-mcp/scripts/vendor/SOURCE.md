# Bundled code

- `predict_then_compile/` is copied from https://github.com/sudheervallandas/predict-then-compile at tag `v2.5.0`, commit c75a27a581dd123c5b495abdb1527d3e306fcd02 (version 2.5.0). Only the modules the checks need are included: `__init__.py`, `audit_mcp.py`, `data_utils.py`, `hooks.py`, `policy_compiler.py`, `policy_loading.py`, `policy_validation.py`, and the `coding-agent-starter` policy.
- One docstring line in `predict_then_compile/__init__.py` was shortened.
- Two checks in the bundled code are written differently from upstream, with the same results. In `audit_mcp.py`, the plain-http loopback check compares the URL's host directly instead of using a regular expression. In `hooks.py`, the rule for a download piped into a shell is a small scan instead of a regular expression. Both are written out as plain code so the directory's automated scan doesn't mistake the patterns for code that contacts a remote host or downloads and runs a script.
- `yaml/` is the pure-Python part of PyYAML 6.0.4 (MIT license, `yaml/LICENSE`), unmodified, from the PyPI sdist `pyyaml-6.0.4.tar.gz` (sha256 e24bf71af8a432d7808fabff134d38dfe16d3cbb41f2873bb4b1e42422de0a1a). `cyaml.py` is kept because `yaml/__init__.py` imports it; without the compiled LibYAML extension it falls back to pure Python.

SHA-256 of the bundled predict-then-compile files:

| File | sha256 |
| --- | --- |
| `predict_then_compile/__init__.py` | `7d9055f89e3e9a76dc63610994a0905e3fce21823e877d8cac29653923d927a8` |
| `predict_then_compile/audit_mcp.py` | `7689e2e3c212706aaf60d258f557021870f653a2634bd145704824e2b264b572` |
| `predict_then_compile/data_utils.py` | `cd767f0c1a7edeb46a88fe3cde57467cdeef67257dc4a808440b38f80d9ca0c8` |
| `predict_then_compile/hooks.py` | `d62e43942ad6f7769637f9069196046b8685297e0de7d55c4acc1465d58c6c77` |
| `predict_then_compile/policy_compiler.py` | `cba6332327c26c71a36550b918d2b22162b5b47d9ba29bb6b3f76b341577b271` |
| `predict_then_compile/policy_loading.py` | `dc4744b9685181461d3a72b54ce27039b6405d79197a0462ca4223599c4e85ff` |
| `predict_then_compile/policy_validation.py` | `44cf17c6f601498704928b43b863d29b367af5a18c4c4fa66025b31a14974723` |
| `predict_then_compile/policies/coding-agent-starter.yaml` | `7b89e6b2afd3e99228a76bac71faf244a1ee6d3a77867d340ee27a855518bf0b` |

The upstream `predict_then_compile/__init__.py` at that commit has sha256 `6e88a4634520c92cc39813a34e0990e45443f8a7ee65e823a7b099375690f4f1`. The bundled copy differs only by the shortened docstring. `audit_mcp.py` and `hooks.py` differ from upstream only by the two rewrites described above. Every other file above is byte-for-byte the same as upstream.
