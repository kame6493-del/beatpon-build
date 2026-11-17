# ビートぽん! の iOS 側だけの設定(何度流してもよい、11/17): アイコン 1024・起動画面・Info.plist(縦向き・暗号化申告・表示名)・iPhone だけ・版 1.0
# アイコンは Play と同じ絵(リズムゲーム_wt_beta3/android_assets/icon_1024.png、ChatGPT の絵)。python -I scripts/ios_setup.py
from PIL import Image
import os, glob, re, plistlib
HERE = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HERE)
IOS = os.path.join(APP, 'ios', 'App')
ICON = r'C:\Users\yuichi1\Downloads\リズムゲーム_wt_beta3\android_assets\icon_1024.png'
icon = Image.open(ICON).convert('RGB')  # App Store のアイコンは透明なし
icon.resize((1024, 1024), Image.LANCZOS).save(os.path.join(IOS, 'App', 'Assets.xcassets', 'AppIcon.appiconset', 'AppIcon-512@2x.png'))
BG = (250, 225, 253)  # #fae1fd(capacitor.config の backgroundColor・Android のテスト版と同じ)
for p in glob.glob(os.path.join(IOS, 'App', 'Assets.xcassets', 'Splash.imageset', '*.png')):
    w, h = Image.open(p).size
    im = Image.new('RGB', (w, h), BG)
    f = icon.resize((int(w * 0.24), int(w * 0.24)), Image.LANCZOS)
    im.paste(f, ((w - f.width) // 2, (h - f.height) // 2)); im.save(p)
pl = os.path.join(IOS, 'App', 'Info.plist')
d = plistlib.load(open(pl, 'rb'))
d['CFBundleDisplayName'] = 'ビートぽん!'
d['CFBundleDevelopmentRegion'] = 'ja'
d['UISupportedInterfaceOrientations'] = ['UIInterfaceOrientationPortrait']
d.pop('UISupportedInterfaceOrientations~ipad', None)
d['UIRequiresFullScreen'] = True
d['ITSAppUsesNonExemptEncryption'] = False
d['UIRequiredDeviceCapabilities'] = ['arm64']
plistlib.dump(d, open(pl, 'wb'))
pb = os.path.join(IOS, 'App.xcodeproj', 'project.pbxproj')
s = open(pb, encoding='utf-8').read()
s = s.replace('TARGETED_DEVICE_FAMILY = "1,2";', 'TARGETED_DEVICE_FAMILY = 1;')
s = re.sub(r'MARKETING_VERSION = [^;]+;', 'MARKETING_VERSION = 1.0;', s)
open(pb, 'w', encoding='utf-8', newline='\n').write(s)
print('ios setup ok')
