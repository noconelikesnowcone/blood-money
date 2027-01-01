This is a Blood workspace (`workspace.blood` + member `package.blood` files).
Run `blood guide` for syntax, `blood guide std` for stdlib signatures, and `blood guide ui` for the native UI.
Run `blood check`, `blood lint`, and `blood test` after edits.
Native window: `blood build` writes `./blood_money`; `blood run blood_money.main` opens it.
Mac app bundle: `./build-app.sh` writes `Blood Money.app`; `open "Blood Money.app"` launches it.
Browser preview: build `preview` to wasm32, copy `web/surface.wasm`, then serve `web/`.
