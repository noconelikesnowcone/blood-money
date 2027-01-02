# Blood Money

Blood Money is a native finance tracker written in [Blood](https://github.com/anomalyco/blood). It keeps accounts, spending, income, and transfers in a local ledger and shows monthly totals.

The native app stores the ledger in SQLite. A browser preview of the same Blood UI is included so you can try the tracker without a desktop window.

## What you can do

- See net worth, this month's income and spending, and spending by category
- Browse the ledger, add an entry, mark it pending or posted, edit it for a correction, and void an entry
- Add checking, savings, petty cash, credit, gift card, digital cash, or investment accounts
- Update an investment account's market value
- Record a spend, income, or transfer with a money pad, payee, category, nearby date, and note
- Open the Notes tab for the multiline ledger notes editor
- Use Studio on laptops and desktops, and Desk on phones

The screens use Serum UI on the Crimson Nocturne palette. Wide windows use the Studio layout: a side rail, KPI cards, and tables. Narrow windows use the Desk layout: a bento overview and floating dock, with a spotlight navbar on wider phones and tablets. Add account and Add entry each open a Serum UI `sheet`. The entry sheet stays compact: the amount pad and date strip stay closed until tapped, accounts use dropdowns, and Studio collapses the left rail with a sidebar icon. Money values use a 10-digit pad that also accepts the keyboard. Dates default to today. The closed date reads today, yesterday, or a localized date. The scrolling day strip opens when the date is tapped and closes after a day is chosen. The Notes tab uses Serum UI `text_editor`. Blood 0.0.27 draws that editor but does not route typing into it, so the Notes tab saves a draft into the editor.

Investment accounts keep a market value and count that value toward net worth. Credit accounts keep a debt balance: spending raises the debt, and a transfer to the card is a payment that reduces it. Existing Cash accounts are shown as petty cash. Digital cash covers balances such as Apple Cash.

Each live entry is pending or posted. New entries start posted. Pending entries still change balances and monthly totals. Existing ledger files load as posted. Edit opens the same entry sheet so amount, payee, category, date, accounts, note, and status can be corrected.

Amounts are stored as integer cents. The first launch asks whether to start with a clean ledger or load the labeled sample. A sample ledger can be cleared later with Start clean.

## Native app

Install [Blood 0.0.27](https://github.com/anomalyco/blood) and a C toolchain, then from this directory:

```sh
blood test
blood build
./blood_money
```

On a Mac, build a Finder-launchable app bundle:

```sh
./build-app.sh
open "Blood Money.app"
```

The ledger file defaults to `~/.local/share/blood-money/ledger.sqlite`. Override it with `BLOOD_MONEY_DB`.

Linux desktop builds also need Clang, Vulkan, FreeType, HarfBuzz, Fontconfig, xkbcommon, and Wayland or XCB, plus wgpu-native.

## Settings

Pick a country to look up its current rate. The native window asks the Federal Reserve (through FRED) for the United States, the Bank of Canada for Canada, and the World Bank for every other country. Each request carries only the country code. World Bank figures are yearly lending rates, some are years old, and some countries have none, so the screen shows the source and date. The last rate is saved and stays on screen when you are offline.

Rate display shows rates as they are (`24.99%`) or against the country rate (`prime + 17.74%`).

Times follow the zone you pick, or the device's zone until you pick one, or UTC if the device's zone is unknown. The ledger stores times in UTC and converts them only for display. Entry dates are plain calendar dates and do not move when the zone changes. Zone rules come from `core/zone_table.blood`, which `python3 tools/gen_zone_table.py > core/zone_table.blood` regenerates from the system's tzdata.

The browser preview has the same settings but no live lookup.

## Browser preview

The preview is the same Blood UI compiled to WebAssembly.

```sh
blood build blood_money_preview --emit cdylib --target wasm32-unknown-unknown -o web/surface.wasm
python3 -m http.server 8765 --bind 127.0.0.1 --directory web
```

Open the local preview and use Overview, Ledger, Accounts, Notes, and Settings. Browser changes last until reload.

## Layout

- `core/` — money parsing, ledger rules, and the Blood UI
- `store.blood` / `main.blood` — SQLite persistence and the native window
- `rate_lookup.blood` — country rate lookup and device time zone, native only
- `preview/` — Wasm exports for the browser host
- `web/` — static host page and Blood UI JavaScript
