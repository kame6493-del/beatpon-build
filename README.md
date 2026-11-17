# ビートぽん! iOS ビルド用(11/17 用意)

正本はゲームの作業場所 Downloads/リズムゲーム_wt_all1111(枝 all1111)。ここは iOS の殻(Capacitor 8・RevenueCat の課金の部品入り)と、GitHub Actions のクラウド Mac で組み立てて TestFlight へ送る台本だけ。

1. all1111 で `npm run build:release`(製品版: 無料3本+曲セット1の9本。dist_release)
2. ここで `python -I scripts/prepare_www.py`(dist_release → www、確認用の道の見張り、cap sync ios)
3. iOS の設定を直したい時は `python -I scripts/ios_setup.py`(アイコン・縦向き・iPhone だけ・版 1.0)
4. GitHub のリポジトリへ push して `gh workflow run ios-testflight.yml`(シークレット4つは らくがき運動会と同じ物。ios_release/set_secrets_rakugaki.sh の形)

まだやっていない事: App Store Connect のアプリの枠(jp.beatpon.app)が無い(作るのは持ち主の承認が要る)。枠ができるまで TestFlight には上げられない。GitHub のリポジトリは kame6493-del/beatpon-build(非公開、11/17)。
