import Foundation
let pattern = try! NSRegularExpression(pattern: #"%(?:(\d+)\$)?(?:[-+ #0']*)\d*(?:\.\d+)?(?:hh|ll|[hlLzjtq])?[@diuoxXfFeEgGaAcCsSp%]"#)
func tokens(_ s: String) -> [String] {
    var next = 1
    return pattern.matches(in:s,range:NSRange(s.startIndex...,in:s)).compactMap { m in
        let literal = String(s[Range(m.range,in:s)!])
        if literal == "%%" { return nil }
        let position: Int
        if let r = Range(m.range(at: 1), in:s) {position = Int(s[r])!} else {position = next; next += 1}
        let spec = literal.replacingOccurrences(of: #"^%\d+\$"#, with: "%", options: .regularExpression)
        return "\(position):\(spec)"
    }.sorted()
}
var errors = 0
for (k,v) in arabicStrings.sorted(by: {$0.key < $1.key}) {
    if tokens(k) != tokens(v) { print("Placeholder mismatch: \(k)"); errors += 1 }
}
print("Arabic dictionary: \(arabicStrings.count) entries; placeholder mismatches: \(errors)")
precondition(arabicStrings.count == 914 && errors == 0, "Arabic translation validation failed")
