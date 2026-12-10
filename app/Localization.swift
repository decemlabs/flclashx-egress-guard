import Foundation

enum L10n {
    static let panelWidth: CGFloat = 600
    static let menuWidth: CGFloat = 340
    static let appName = Bundle.main.object(forInfoDictionaryKey: "CFBundleDisplayName") as? String
        ?? "FlClashX Egress Guard"

    private static let locale = Locale(identifier: "en_US")
    private static let english = Bundle.main.url(forResource: "en", withExtension: "lproj")
        .flatMap { Bundle(url: $0) } ?? .main

    static func text(_ key: String, _ arguments: CVarArg...) -> String {
        let value = english.localizedString(forKey: key, value: key, table: "Localizable")
        return arguments.isEmpty ? value : String(format: value, locale: locale, arguments: arguments)
    }

    static func time(_ date: Date) -> String {
        let format = DateFormatter()
        format.locale = locale
        format.timeStyle = .medium
        format.dateStyle = .none
        return format.string(from: date)
    }

    // Display controller output in English while preserving the wire protocol and stored logs.
    static func message(_ raw: String) -> String {
        guard !raw.isEmpty else { return raw }
        let exact = text(raw)
        if exact != raw { return exact }
        let prefix = "防火墙已确认专用核心、监视器和虚拟网卡（"
        if raw.hasPrefix(prefix), raw.hasSuffix("）。") {
            return text("防火墙已确认专用核心、监视器和虚拟网卡（%@）。", String(raw.dropFirst(prefix.count).dropLast(2)))
        }
        return GuardMessages.localize(raw, resources: english)
    }
}
