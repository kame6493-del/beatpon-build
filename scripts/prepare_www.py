# 製品版の中身(リズムゲーム_wt_all1111 の npm run build:release → dist_release)を www に写し、npx cap sync ios する(11/17)。
# 先に all1111 で npm run build:release を流しておく。www は毎回作り直す(古い絵を残さない)。python -I scripts/prepare_www.py
# 写したあと、iOS に入る JS に確認用の道・他の機種の言葉が残っていないかを見て、あれば止める(ios_review_check.md の 2-1・2-4)。
import os, shutil, subprocess, sys, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HERE)
# 引数で組んだ場所を渡せる(11/23 の iOS 1.0 は all1111 8f5cf3b7 を git archive した リズムゲーム_build_ios_1123 の dist_release)
SRC = sys.argv[1] if len(sys.argv) > 1 else r'C:\Users\yuichi1\Downloads\リズムゲーム_wt_all1111\dist_release'
WWW = os.path.join(APP, 'www')
if not os.path.exists(os.path.join(SRC, 'index.html')): sys.exit('dist_release がありません。all1111 で npm run build:release を先に')
def rm(p):
    for root, dirs, files in os.walk(p, topdown=False):
        for f in files: os.remove(os.path.join(root, f))
        for d in dirs: os.rmdir(os.path.join(root, d))
    os.rmdir(p)
if os.path.exists(WWW): rm(WWW)
shutil.copytree(SRC, WWW)
js = ''.join(open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(WWW, 'assets', '*.js')))
bad = [w for w in ['__BEAT_PURCHASES', 'owned=all', 'owned=none', 'Google Play', 'テスト版', 'Lorem', 'lorem ipsum', 'com.example'] if w in js]
if bad: sys.exit(f'iOS に入る JS に残っている: {bad}')
subprocess.run('npx cap sync ios', shell=True, cwd=APP, check=True)
print('www を写して cap sync した')
