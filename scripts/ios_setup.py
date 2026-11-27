# ビートぽん! の iOS 側だけの設定(何度流してもよい。11/17 作成、11/23 雛形の名残を消す直しを足した)。python -I scripts/ios_setup.py
# - アイコン 1024: Play と同じ絵(リズムゲーム_wt_beta3/android_assets/icon_1024.png)
# - 起動画面: タイトル画面と同じ黄色(--sun #ffd23f)にゲームのロゴ(public/img/ui/logo.png)。起動からタイトルへ色が切れ目なくつながる
# - Info.plist: 表示名・日本語/英語・縦向き・暗号化申告。権限の説明文は写真への保存(共有シートの「画像を保存」)だけ置く(11/27)
# - Xcode: 製品名を App から BeatPon に(実行ファイル・モジュール名)、開発の地域を ja、iPhone だけ、版 1.0
# - PrivacyInfo.xcprivacy(アプリの宣言: 追跡なし。RevenueCat の匿名の ID と購入の記録を、紐づけずアプリの機能のためだけに)を Resources に入れる
from PIL import Image
import os, glob, re, plistlib
HERE = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HERE)
IOS = os.path.join(APP, 'ios', 'App')
ICON = r'C:\Users\yuichi1\Downloads\リズムゲーム_wt_beta3\android_assets\icon_1024.png'
LOGO = os.path.join(APP, 'www', 'img', 'ui', 'logo.png')
SUN = (0xff, 0xd2, 0x3f)
icon = Image.open(ICON).convert('RGB')  # App Store のアイコンは透明なし
icon.resize((1024, 1024), Image.LANCZOS).save(os.path.join(IOS, 'App', 'Assets.xcassets', 'AppIcon.appiconset', 'AppIcon-512@2x.png'))
logo = Image.open(LOGO).convert('RGBA')
for p in glob.glob(os.path.join(IOS, 'App', 'Assets.xcassets', 'Splash.imageset', '*.png')):
    w, h = Image.open(p).size
    im = Image.new('RGBA', (w, h), SUN + (255,))
    lw = int(w * 0.36)  # 縦長の画面で aspectFill に切られても入る幅(正方形の真ん中 約 46%)
    f = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    im.alpha_composite(f, ((w - f.width) // 2, int(h * 0.44) - f.height // 2))
    im.convert('RGB').save(p)
ls = os.path.join(IOS, 'App', 'Base.lproj', 'LaunchScreen.storyboard')
s = open(ls, encoding='utf-8').read()
s = s.replace('<color key="backgroundColor" systemColor="systemBackgroundColor"/>',
              '<color key="backgroundColor" red="1" green="0.8235294118" blue="0.2470588235" alpha="1" colorSpace="custom" customColorSpace="sRGB"/>')
open(ls, 'w', encoding='utf-8', newline='\n').write(s)
pl = os.path.join(IOS, 'App', 'Info.plist')
d = plistlib.load(open(pl, 'rb'))
d['CFBundleDisplayName'] = 'ビートぽん!'
d['CFBundleDevelopmentRegion'] = 'ja'
d['CFBundleLocalizations'] = ['ja', 'en']
d['UISupportedInterfaceOrientations'] = ['UIInterfaceOrientationPortrait']
d.pop('UISupportedInterfaceOrientations~ipad', None)
d['UIRequiresFullScreen'] = True
d['ITSAppUsesNonExemptEncryption'] = False
d['UIRequiredDeviceCapabilities'] = ['arm64']
# 11/27: 結果の絵の共有シート(@capacitor/share)の「画像を保存」は NSPhotoLibraryAddUsageDescription が無いと落ちる。これだけ残し、他の権限の説明文は消す
PHOTO_ADD = '結果の画像を写真に保存するために使います。'
for k in [k for k in d if k.endswith('UsageDescription') and k != 'NSPhotoLibraryAddUsageDescription']: d.pop(k)
d['NSPhotoLibraryAddUsageDescription'] = PHOTO_ADD
plistlib.dump(d, open(pl, 'wb'))
pb = os.path.join(IOS, 'App.xcodeproj', 'project.pbxproj')
s = open(pb, encoding='utf-8').read()
s = s.replace('TARGETED_DEVICE_FAMILY = "1,2";', 'TARGETED_DEVICE_FAMILY = 1;')
s = re.sub(r'MARKETING_VERSION = [^;]+;', 'MARKETING_VERSION = 1.0;', s)
s = s.replace('PRODUCT_NAME = "$(TARGET_NAME)";', 'PRODUCT_NAME = BeatPon;')
s = s.replace('/* App.app */', '/* BeatPon.app */').replace('path = App.app;', 'path = BeatPon.app;')
s = s.replace('developmentRegion = en;', 'developmentRegion = ja;')
s = s.replace('knownRegions = (\n\t\t\t\ten,\n\t\t\t\tBase,', 'knownRegions = (\n\t\t\t\tja,\n\t\t\t\ten,\n\t\t\t\tBase,')
if 'PrivacyInfo.xcprivacy' not in s:
    F, B = 'B7E1A0012F0C000100BEA701', 'B7E1A0022F0C000100BEA701'
    s = s.replace('/* End PBXBuildFile section */',
        f'\t\t{B} /* PrivacyInfo.xcprivacy in Resources */ = {{isa = PBXBuildFile; fileRef = {F} /* PrivacyInfo.xcprivacy */; }};\n/* End PBXBuildFile section */')
    s = s.replace('/* End PBXFileReference section */',
        f'\t\t{F} /* PrivacyInfo.xcprivacy */ = {{isa = PBXFileReference; lastKnownFileType = text.xml; path = PrivacyInfo.xcprivacy; sourceTree = "<group>"; }};\n/* End PBXFileReference section */')
    s = s.replace('\t\t\t\t504EC3131FED79650016851F /* Info.plist */,\n', f'\t\t\t\t504EC3131FED79650016851F /* Info.plist */,\n\t\t\t\t{F} /* PrivacyInfo.xcprivacy */,\n', 1)
    m = re.search(r'(/\* Begin PBXResourcesBuildPhase section \*/.*?files = \(\n)', s, re.S)
    s = s[:m.end()] + f'\t\t\t\t{B} /* PrivacyInfo.xcprivacy in Resources */,\n' + s[m.end():]
    assert s.count('PrivacyInfo.xcprivacy') == 6, s.count('PrivacyInfo.xcprivacy')
open(pb, 'w', encoding='utf-8', newline='\n').write(s)
print('ios setup ok')
