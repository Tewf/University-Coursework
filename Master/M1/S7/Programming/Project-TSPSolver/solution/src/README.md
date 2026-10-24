# src/

The library: one `.cpp` per header of [`include/`](../include/), in the same
folders, so the contract of anything here is in the header of the same name.
A method not written yet throws `std::logic_error` until its header's
pseudocode becomes code. A file added here is built at the next build, with
no CMake edit.

Generated with Claude Code (Anthropic) on 2026-10-06. DALIA D3, see the report.
