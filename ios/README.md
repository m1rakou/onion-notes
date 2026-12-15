# 念 for iPhone (home-screen web app)
Made from `onion/index.html` by `python3 ios/build.py` (rerun after changing the page; the test fails if `ios/index.html` is out of date). 问一问 is off and no Q&A files are in this folder.
Serve this folder over HTTPS from any path (all links are relative), open it in Safari, Share > Add to Home Screen. Do not publish before the checks in `.ai/cloud-out/nian-ios.md`.
Notes stay in the phone's browser storage (localStorage + IndexedDB for voice). Nothing is uploaded. Use 设置 > 备份 regularly: iOS can clear web storage if the app is not added to the Home Screen or is unused for a long time.
Icons: `python3 ios/make-icons.py` draws them from the Android icon.
