# Blood Money

Blood Money is a native finance tracker written in [Blood](https://github.com/anomalyco/blood). It keeps accounts, spending, income, and transfers in a local ledger and shows monthly totals.

The native app stores the ledger in SQLite. A browser preview of the same Blood UI is included so you can try the tracker without a desktop window.

## What you can do

- See net worth, this month's income and spending, and spending by category
- Browse the ledger and void an entry
- Add checking, savings, cash, or credit accounts
- Record a spend, income, or transfer with an amount, payee, category, date, and note
- Open the Notes tab for the multiline ledger notes editor

The screens use Serum UI `button` and `tabs` on the Crimson Nocturne palette. The Notes tab uses Serum UI `text_editor`. Blood 0.0.27 draws that editor but does not route typing into it, so the Notes tab saves a draft into the editor.

Amounts are stored as integer cents. The first launch loads a labeled sample ledger so the overview is usable immediately.

## Native app

Install [Blood 0.0.27](https://github.com/anomalyco/blood) and a C toolchain, then from this directory:

```sh
blood test
blood run native.main
```

The ledger file defaults to `~/.local/share/blood-money/ledger.sqlite`. Override it with `BLOOD_MONEY_DB`.

Linux desktop builds also need Clang, Vulkan, FreeType, HarfBuzz, Fontconfig, xkbcommon, and Wayland or XCB, plus wgpu-native.

## Browser preview

The preview is the same Blood UI compiled to WebAssembly.

```sh
blood build blood_money_preview --emit cdylib --target wasm32-unknown-unknown -o web/surface.wasm
python3 -m http.server 8765 --bind 127.0.0.1 --directory web
```

Open the local preview and use Overview, Ledger, Accounts, Add, and Notes. Browser changes last until reload.

## Layout

- `core/` — money parsing, ledger rules, and the Blood UI
- `store.blood` / `main.blood` — SQLite persistence and the native window
- `preview/` — Wasm exports for the browser host
- `web/` — static host page and Blood UI JavaScript
