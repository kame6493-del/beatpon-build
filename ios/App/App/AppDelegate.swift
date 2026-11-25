import UIKit
import AVFoundation
import Capacitor

// ビートぽん! の入口。画面は SceneDelegate が CAPBridgeViewController(ゲームの本体)を開く。
@UIApplicationMain
class AppDelegate: UIResponder, UIApplicationDelegate {

    var window: UIWindow?

    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        // 11/26 1.0 の声「マナーモードを切っても・Bluetooth でも音が出ない」: 何もしないと音の扱いは soloAmbient で、
        // 消音スイッチで Web Audio が鳴らない。リズムゲームは音が本体なので .playback にする(ほかのアプリの音とは混ぜない)。
        // 有効にするのは WebKit が鳴らす時(起動しただけでは、ほかのアプリの音楽を止めない)
        do {
            try AVAudioSession.sharedInstance().setCategory(.playback, mode: .default, options: [])
        } catch {
            NSLog("AVAudioSession setCategory failed: \(error)")
        }
        return true
    }

    func application(_ application: UIApplication,
                     configurationForConnecting connectingSceneSession: UISceneSession,
                     options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let config = UISceneConfiguration(name: "Default Configuration",
                                          sessionRole: connectingSceneSession.role)
        config.delegateClass = SceneDelegate.self
        return config
    }
}
