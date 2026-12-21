import Cocoa

@testable import MacAmp

let root = URL(fileURLWithPath: FileManager.default.currentDirectoryPath, isDirectory: true)
precondition(root.lastPathComponent.hasPrefix("macamp-skin-check."))
precondition(
  URL(fileURLWithPath: NSHomeDirectory()).resolvingSymlinksInPath().path
    == root.appendingPathComponent("home").resolvingSymlinksInPath().path)
_ = NSApplication.shared
let mgr = SkinManager.shared
let snapshots = URL(fileURLWithPath: CommandLine.arguments[1], isDirectory: true)
func save(_ view: NSView, _ name: String, _ scale: Int, screenPoints: NSSize? = nil, backing: Int? = nil) throws {
  view.layoutSubtreeIfNeeded()
  let bounds = view.bounds
  let size = screenPoints ?? bounds.size
  let density = CGFloat(backing ?? scale)
  let rep = NSBitmapImageRep(
    bitmapDataPlanes: nil, pixelsWide: Int((size.width * density).rounded()),
    pixelsHigh: Int((size.height * density).rounded()), bitsPerSample: 8, samplesPerPixel: 4,
    hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
  rep.size = bounds.size
  view.cacheDisplay(in: bounds, to: rep)
  precondition(bounds.width > 0 && bounds.height > 0, name)
  try rep.representation(using: .png, properties: [:])!.write(
    to: snapshots.appendingPathComponent("\(name)-\(scale)x.png"))
}

// Match PlayerCoordinator.updateWindowMasks after the view has its final bounds.
func maskPlayer(_ main: MainWindowView, _ eq: EqualizerWindowView) {
  let region = mgr.currentSkin?.region
  MainActor.assumeIsolated {
    PlayerCoordinator.applyWindowMask(path: main.isShadeMode ? region?.windowShadeMask : region?.normalMask, to: main)
    PlayerCoordinator.applyWindowMask(path: eq.isShadeMode ? region?.equalizerShadeMask : region?.equalizerMask, to: eq)
  }
}

func savePlayer(_ main: MainWindowView, _ eq: EqualizerWindowView, _ key: String) throws {
  maskPlayer(main, eq)
  let prefs = PersistenceManager.shared
  let prior = prefs.state.interfaceScale
  let dim = prefs.state.dimTitlebars
  defer {
    prefs.state.interfaceScale = prior
    prefs.state.dimTitlebars = dim
  }
  for (label, view) in [("main", main as NSView), ("eq", eq as NSView)] {
    for inactive in [false, true] {
      prefs.state.dimTitlebars = inactive
      view.needsDisplay = true
      let name = key + (inactive ? "-dim-" : "-") + label + (main.isShadeMode ? "-shade" : "")
      prefs.state.interfaceScale = prior
      for scale in 1...4 { try save(view, name, scale) }
      // Keep the logical 275 pt layout across 413 points on the Retina display.
      prefs.state.interfaceScale = .large
      let points = WindowLayoutManager.scaled(view.bounds.size)
      try save(view, name + "-retina150", 3, screenPoints: points, backing: 2)
    }
    view.needsDisplay = true
  }
}

// At 150% MacAmp rounds the frame in points before tiling the sprites in fractional bounds.
func withRetina150(_ view: NSView, _ capture: () throws -> Void) throws {
  let logical = view.frame.size
  let prior = PersistenceManager.shared.state.interfaceScale
  PersistenceManager.shared.state.interfaceScale = .large
  defer {
    view.setFrameSize(logical)
    PersistenceManager.shared.state.interfaceScale = prior
  }
  let points = WindowLayoutManager.scaled(logical)
  let factor = InterfaceScale.large.multiplier
  view.setFrameSize(NSSize(width: points.width / factor, height: points.height / factor))
  view.layoutSubtreeIfNeeded()
  try capture()
}

// Detached views keep tracking at mouse-down. Disconnect actions before staging control states.
func reviewControls(_ key: String) throws {
  let main = MainWindowView()
  let eq = EqualizerWindowView()
  maskPlayer(main, eq)
  let playlist = PlaylistWindowView(playlist: PlaylistModel())
  playlist.setFrameSize(NSSize(width: 275, height: 116))
  let buttons = [main.optionsButton!, main.minimizeButton!, main.shadeButton!, main.closeButton!,
                 eq.shadeButton!, eq.closeButton!, eq.presetsButton!, playlist.shadeButton!, playlist.closeButton!]
  for button in buttons { button.action = nil }
  main.visualizer.isHidden = true
  let switches = [main.eqToggle!, main.plToggle!, main.shuffleToggle!, main.repeatToggle!,
                  eq.onToggle!, eq.autoToggle!]
  for toggle in switches { toggle.onChanged = nil }
  main.seekSlider.isThumbHidden = false
  let sliders = [main.seekSlider!, main.volumeSlider!, main.balanceSlider!, eq.preampSlider!] + eq.bandSliders
  for slider in sliders {
    slider.onValueChanged = nil
    slider.onTrackingEnded = nil
  }
  for pressed in [false, true] {
    if pressed {
      let event = NSEvent.mouseEvent(
        with: .leftMouseDown, location: .zero, modifierFlags: [], timestamp: 0, windowNumber: 0,
        context: nil, eventNumber: 0, clickCount: 1, pressure: 1)!
      let controls = (switches as [NSView]) + sliders + buttons
      for control in controls {
        precondition(control.window == nil)
        control.mouseDown(with: event)
      }
      precondition(buttons.allSatisfy { $0.isPressed } && sliders.allSatisfy { $0.isDragging })
    }
    let suffix = pressed ? "-down" : ""
    try save(playlist, "\(key)-playlist-title\(suffix)", 4)
    for (label, fraction) in [("off", 0.5), ("on", 0.5), ("low", 0.0), ("high", 1.0)] {
      for slider in sliders {
        slider.value = slider.minValue + fraction * (slider.maxValue - slider.minValue)
      }
      for toggle in switches { toggle.isOn = label != "off" }
      eq.needsDisplay = true
      for scale in [1, 2, 3, 4] {
        try save(main, "\(key)-main-\(label)\(suffix)", scale)
        try save(eq, "\(key)-eq-\(label)\(suffix)", scale)
      }
      if label == "on" {
        // Keep the response flat while moving PREAMP so the two strokes never mask each other.
        if !pressed {
          for (name, db) in [("minus", -8.0), ("plus", 8.0)] {
            eq.preampSlider.value = db
            eq.needsDisplay = true
            try save(eq, "\(key)-eq-preamp-\(name)", 4)
          }
          eq.preampSlider.value = 0
        }
        for left in [true, false] {
          for (i, toggle) in switches.enumerated() { toggle.isOn = i.isMultiple(of: 2) == left }
          let side = left ? "left" : "right"
          eq.needsDisplay = true
          for scale in [3, 4] {
            try save(main, "\(key)-main-\(side)\(suffix)", scale)
            try save(eq, "\(key)-eq-\(side)\(suffix)", scale)
          }
        }
      }
    }
  }
}

// The frame-only views omit the inner pixel where AppKit and SwiftUI can round in opposite directions.
@MainActor
func reviewHostedWindows(_ key: String) throws {
  let prior = PersistenceManager.shared.state.interfaceScale
  defer { PersistenceManager.shared.state.interfaceScale = prior }
  func capture(_ content: NSView, _ title: String, _ name: String, _ widths: [Int], _ height: Int) throws {
    let view = GenWindowFrameView(title: title, content: content)
    let id: WindowID = content is ScaledHostingContent ? .library : .plugin("audit-" + name)
    let window = WinampWindow(windowID: id, contentRect: NSRect(x: 0, y: 0, width: widths[0], height: height))
    window.contentView = view
    defer { window.orderOut(nil) }
    print(key, name, "screen backing", window.backingScaleFactor)
    for (zoom, percent) in [(InterfaceScale.standard, 100), (.large, 150), (.extraLarge, 200)] {
      PersistenceManager.shared.state.interfaceScale = zoom
      for width in widths {
        let points = WindowLayoutManager.scaled(NSSize(width: width, height: height))
        window.setContentSize(points)
        window.updateContentScale(zoom.multiplier)
        RunLoop.main.run(until: Date(timeIntervalSinceNow: 0.06))
        for backing in [1, 2] {
          try save(view, "hosted/\(key)-\(name)-\(width)-\(percent)", backing, screenPoints: points)
        }
      }
    }
  }
  let lyrics = PluginLinesView()
  lyrics.setLines(["No lyrics found"])
  try capture(lyrics, "Lyrics", "lyrics", [275], 116)
  let plugin = PluginLinesView()
  plugin.setLines(["Stereo mix", "Room reverb", "Echo"])
  plugin.setControls([PluginControl(["id": "add", "type": "button", "bar": "bottom", "text": "Add", "width": 50])!])
  try capture(plugin, "Effects Mixer", "effects", [300], 145)
  try capture(AlbumArtView(), "Album Art", "cover", [275], 116)
  let library = MediaLibrary(database: LibraryDatabase(url: root.appendingPathComponent(key + ".sqlite")))
  for state in ["empty", "scroll"] {
    if state == "scroll" {
      library.add((1...90).map { MediaLibraryItem(url: root.appendingPathComponent("test-\($0).mp3"), title: "Test \($0)") })
    }
    var page = MediaLibraryView()
    page.library = library
    let host = ScaledHostingContent(page, insideScaledFrame: true)
    try capture(host, "MacAmp Library", "library-" + state, [275, 500, 525, 550, 553], 406)
  }
}

try FileManager.default.createDirectory(at: snapshots.appendingPathComponent("hosted"), withIntermediateDirectories: false)
for (key, ext) in [("classic", "wsz"), ("hd", "msz")] {
  let file = root.appendingPathComponent("\(root.lastPathComponent)-\(key).\(ext)")
  let dest = FileManager.default.temporaryDirectory.appendingPathComponent("MacAmp_Skins")
    .appendingPathComponent(file.deletingPathExtension().lastPathComponent)
  precondition(!FileManager.default.fileExists(atPath: dest.path))
  precondition(mgr.loadSkin(from: file))
  print(key, mgr.currentSkin!.name, mgr.currentSkin!.pixelScale)
  PersistenceManager.shared.state.dimTitlebars = false
  for s in [1, 2, 3, 4] {
    guard GenexTheme.current.button != nil else { continue }
    for vert in [false, true] {
      let bar = SkinnedScrollBar(vertical: vert)
      bar.setFrameSize(vert ? NSSize(width: 14, height: 116) : NSSize(width: 116, height: 14))
      for size in [18, 28, 59] {
        bar.update(position: 0.5, proportion: CGFloat(size) / 88)
        try save(bar, key + (vert ? "-v-" : "-h-") + String(size), s)
      }
    }
    for (w, h) in [(47, 15), (74, 21), (91, 18)] {
      let button = GenexButtonArt.ArtView(frame: NSRect(x: 0, y: 0, width: w, height: h))
      for pressed in [false, true] {
        button.image = pressed ? GenexTheme.current.buttonPressed : GenexTheme.current.button
        button.needsDisplay = true
        try save(button, key + (pressed ? "-p-" : "-b-") + String(w), s)
      }
    }
  }
  for dim in [false, true] {
    PersistenceManager.shared.state.dimTitlebars = dim
    let name = key + (dim ? "-dim" : "")
    let lines = PluginLinesView()
    lines.setLines(["01     First track", "02     Second track", "03     Third track"])
    lines.selectLine(1)
    let gen = GenWindowFrameView(title: "Lyrics", content: lines)
    // Inspect every letter without the atlas delimiters, then test the spacing in words.
    for (sample, title) in [("alphabet", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"), ("library", "MacAmp Library"),
                            ("effects", "Effects Mixer")] {
      gen.title = title
      gen.setFrameSize(NSSize(width: 400, height: 116))
      for scale in [1, 2, 3, 4] { try save(gen, "\(name)-gen-\(sample)", scale) }
    }
    let pl = PlaylistWindowView(playlist: PlaylistModel())
    let mb = MediaWindowFrameView(sheet: "MB", content: NSView())
    let video = MediaWindowFrameView(sheet: "VIDEO", content: NSView())
    mb.info = "https://macamp.app/"
    video.info = "Intro.mp4"
    let titles = ["AVS", "Lyrics", "Album Art", "MilkDrop", "What A Goom", "Effects Mixer",
                  "MacAmp Library", "Visualizer Studio"]
    for (w, h) in [(275, 116), (300, 145), (325, 174), (400, 203), (337, 161), (350, 174),
                   (425, 145), (500, 145), (575, 145)] {
      func captureFrame(_ view: NSView, _ label: String) throws {
        let stem = "\(name)-\(label)-\(w)"
        try save(view, stem, 4)
        try withRetina150(view) { try save(view, stem + "-retina150", 3) }
      }
      gen.title = w == 275 ? "Lyrics" : w == 325 ? "Album Art" : "Visualizer Studio"
      for (label, view) in [("gen", gen as NSView), ("playlist", pl), ("mb", mb), ("video", video)]
      {
        view.setFrameSize(NSSize(width: w, height: h))
        try captureFrame(view, label)
        if dim || w > 400 { continue }
        for scale in 1...3 {
          try save(view, "\(name)-\(label)-\(w)", scale)
        }
        if let media = view as? MediaWindowFrameView {
          let text = media.info
          media.info = ""
          for scale in [1, 2, 3, 4] {
            try save(media, "\(name)-blank-\(label)-\(w)", scale)
          }
          media.info = text
        }
        if w == 275, let window = view as? GenWindowFrameView {
          window.closePressed = true
          window.needsDisplay = true
          if let media = window as? MediaWindowFrameView {
            for i in 0...4 {
              let patch = Pressed(frame: media.buttonRect(i))
              guard
                let sprite = SkinManager.shared.image(
                  for: SpriteSlice(media.sheet, media.sheet, CGFloat(158 + 15 * i), 42, 15, 18))
              else { continue }
              patch.sprite = sprite
              media.addSubview(patch)
            }
          }
          try save(view, "\(name)-\(label)-p", 4)
          view.subviews.filter { $0 is Pressed }.forEach { $0.removeFromSuperview() }
          window.closePressed = false
          window.needsDisplay = true
        }
      }
      // Preserve the original gen-W filenames used by per-skin regression checks.
      let primary = gen.title
      for title in titles where title != primary {
        gen.title = title
        try captureFrame(gen, "gen-" + title.replacingOccurrences(of: " ", with: ""))
      }
    }
    pl.isShadeMode = true
    for width in [275, 325, 337, 400] {
      let label = name + "-pl-shade" + (width == 275 ? "" : "-" + String(width))
      pl.setFrameSize(NSSize(width: width, height: 14))
      for scale in 1...4 { try save(pl, label, scale) }
      try withRetina150(pl) { try save(pl, label + "-retina150", 3) }
    }
  }
  PersistenceManager.shared.state.dimTitlebars = false
  let list = PlaylistModel()
  let tracks: [(String, Double)] = [
    ("DJ Mike Llama - Llama Whippin' Intro", 5), ("Diablo Swing Orchestra - Heroines", 322),
    ("Ecleeckte... - We Are Going To Eclecfunk You...", 190), ("Auto-Pilot - Seventeen", 214),
  ]
  let remaining = (1...9).map { ("Preview track " + String($0), Double($0 == 9 ? 336 : 240)) }
  for (i, (title, duration)) in (tracks + remaining).enumerated() {
    list.add(
      track: .entry(
        url: root.appendingPathComponent("track-\(i).mp3"), title: title, duration: duration))
  }
  list.currentIndex = 0
  let pl = PlaylistWindowView(playlist: list)
  let main = MainWindowView()
  let eq = EqualizerWindowView()
  main.timeDisplay.status = .playing
  main.timeDisplay.currentTime = 180
  main.visualizer.mode = .spectrum
  main.visualizer.update(from: VisualizerFrameBuffer())
  main.marquee.text = "A WHIPPIN' INTRO (0:05)  ***  1"
  main.eqToggle.isOn = true
  main.plToggle.isOn = true
  main.shuffleToggle.isOn = false
  main.repeatToggle.isOn = false
  pl.setFrameSize(NSSize(width: 275, height: 116))
  try savePlayer(main, eq, key)
  for scale in 1...4 { try save(pl, key + "-pl", scale) }
  // MAIN is the idle meter. With metadata both halves of MONOSTER are painted over it.
  let previousMetadata = AudioEngine.shared.currentMetadata
  for (mode, name) in [(AudioChannelMode.mono, "mono"), (.stereo, "stereo")] {
    AudioEngine.shared.currentMetadata = TrackMetadata(
      url: root.appendingPathComponent("meter.wav"), title: "", artist: "", duration: 5,
      bitrate: 192, sampleRate: 44, audioMode: mode)
    main.needsDisplay = true
    for scale in [3, 4] { try save(main, "\(key)-main-\(name)", scale) }
  }
  AudioEngine.shared.currentMetadata = previousMetadata
  main.needsDisplay = true
  let clutter = main.subviews.compactMap { $0 as? ClutterButton }
  precondition(clutter.count == 5 && main.clutterbarShown)
  for button in clutter { button.isSelected = true }
  for scale in 1...4 { try save(main, key + "-clutter-active", scale) }
  for button in clutter { button.isSelected = false }
  PersistenceManager.shared.state.alwaysShowClutterbar = false
  main.updateClutterbar()
  precondition(clutter.allSatisfy { $0.isHidden })
  for scale in 1...4 { try save(main, key + "-clutter-hidden", scale) }
  PersistenceManager.shared.state.alwaysShowClutterbar = true
  main.updateClutterbar()
  let sliders = [eq.preampSlider!] + eq.bandSliders
  for (idx, slider) in sliders.enumerated() { slider.value = idx % 2 == 0 ? -12 : 12 }
  for scale in [2, 3, 4] { try save(eq, key + "-extreme", scale) }
  for (w, h) in [(325, 174), (400, 203)] {
    pl.setFrameSize(NSSize(width: w, height: h))
    for scale in [2, 3, 4] { try save(pl, key + "-pl-\(w)", scale) }
  }
  PersistenceManager.shared.state.dimTitlebars = true
  pl.setFrameSize(NSSize(width: 275, height: 116))
  pl.needsDisplay = true
  try save(pl, key + "-pl-dim", 4)
  PersistenceManager.shared.state.dimTitlebars = false
  try reviewControls(key)
  func saveMenus(_ suffix: String, _ scale: Int) throws {
    for (label, open) in [("add", pl.showAddMenu), ("remove", pl.showRemMenu), ("select", pl.showSelMenu),
                          ("misc", pl.showMiscMenu), ("list", pl.showListMenu)] {
      open()
      guard let menu = pl.subviews.compactMap({ $0 as? SkinnedPopupMenuView }).first else {
        fatalError("Missing playlist popup \(label)")
      }
      for row in -1..<menu.items.count {
        menu.hoveredIndex = row < 0 ? nil : row
        menu.needsDisplay = true
        let state = row < 0 ? "idle" : String(row)
        try save(pl, "\(key)-menu-\(label)-\(state)\(suffix)", scale)
        if scale == 4 && label == "add" && row == 1 { try save(pl, key + "-menu", 4) }
      }
      menu.close()
    }
  }
  try saveMenus("", 4)
  // Open LIST only after layout, since its button follows the rounded right edge.
  try withRetina150(pl) { try saveMenus("-retina150", 3) }
  pl.layoutSubtreeIfNeeded()
  main.visualizer.isHidden = true
  main.needsDisplay = true
  try save(main, key + "-idle", 4)
  main.visualizer.isHidden = false
  for keyButton in [
    main.prevButton!, main.playButton!, main.pauseButton!, main.stopButton!, main.nextButton!,
    main.ejectButton!,
  ] {
    precondition(keyButton.window == nil && keyButton.pressedSlice != nil)
    keyButton.mouseDown(
      with: NSEvent.mouseEvent(
        with: .leftMouseDown, location: .zero, modifierFlags: [], timestamp: 0, windowNumber: 0,
        context: nil, eventNumber: 0, clickCount: 1, pressure: 1)!)
    precondition(keyButton.isPressed)
  }
  for scale in [1, 2, 3, 4] { try save(main, key + "-pressed", scale) }
  main.isShadeMode = true
  eq.isShadeMode = true
  main.setFrameSize(NSSize(width: 275, height: 14))
  eq.setFrameSize(NSSize(width: 275, height: 14))
  try savePlayer(main, eq, key)
  try MainActor.assumeIsolated { try reviewHostedWindows(key) }
}

// Apply the five non-overlapping media patches together without dispatching any commands.
final class Pressed: NSView {
  var sprite: CGImage?
  override var isFlipped: Bool { true }
  override func draw(_ rect: NSRect) {
    guard let ctx = NSGraphicsContext.current?.cgContext else { fatalError() }
    ctx.interpolationQuality = .none
    ctx.drawSkinImage(sprite!, in: bounds)
  }
}
