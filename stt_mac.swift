import Foundation
import Speech

func emit(_ payload: [String: String]) {
    if let data = try? JSONSerialization.data(withJSONObject: payload),
       let str = String(data: data, encoding: .utf8) {
        print(str)
    }
}

guard CommandLine.arguments.count >= 2 else {
    fputs("Usage: stt_mac <audio-file> [locale]\n", stderr)
    exit(1)
}

let audioPath = CommandLine.arguments[1]
let localeId = CommandLine.arguments.count >= 3 ? CommandLine.arguments[2] : "en-IN"
let fileURL = URL(fileURLWithPath: audioPath)

guard FileManager.default.fileExists(atPath: audioPath) else {
    emit(["error": "Audio file not found."])
    exit(0)
}

// Do not ask for speech permission from a command-line tool: macOS TCC cannot
// show its prompt for a bare executable and the process aborts. Read the
// persisted status only, and let the browser's Web Speech API handle the
// normal demo path.
let status = SFSpeechRecognizer.authorizationStatus()
guard status == .authorized else {
    let statusName: String
    switch status {
    case .notDetermined: statusName = "notDetermined"
    case .restricted: statusName = "restricted"
    case .denied: statusName = "denied"
    case .authorized: statusName = "authorized"
    @unknown default: statusName = "unknown"
    }
    emit(["error": "Speech recognition not authorized (status \(status.rawValue)/\(statusName)). Use the browser Voice button in Chrome/Safari, or enable Speech Recognition for the app running the demo in System Settings > Privacy & Security > Speech Recognition and restart the server."])
    exit(0)
}

guard let rec = SFSpeechRecognizer(locale: Locale(identifier: localeId))
        ?? SFSpeechRecognizer(locale: Locale(identifier: "en-US")),
      rec.isAvailable else {
    emit(["error": "Speech recognizer unavailable for locale \(localeId)."])
    exit(0)
}

let request = SFSpeechURLRecognitionRequest(url: fileURL)
request.shouldReportPartialResults = false

var transcript = ""
var errMsg: String?
var done = false

rec.recognitionTask(with: request) { result, error in
    if let result = result {
        transcript = result.bestTranscription.formattedString
        if result.isFinal { done = true }
    } else if let error = error {
        errMsg = error.localizedDescription
        done = true
    }
}

let deadline = Date().addingTimeInterval(15)
while !done && Date() < deadline {
    RunLoop.current.run(mode: .default, before: Date().addingTimeInterval(0.05))
}

if let errMsg, transcript.isEmpty {
    emit(["error": errMsg])
} else {
    emit(["text": transcript])
}
