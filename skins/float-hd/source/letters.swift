import CoreText
import Foundation

let queries = try JSONSerialization.jsonObject(with: FileHandle.standardInput.readDataToEndOfFile()) as! [[String:Any]]
var out = [String:String]()
for q in queries {
 let size=q["size"] as! Double
 let url = URL(fileURLWithPath:"/Library/Fonts/SF-Pro-" + (q["font"] as! String) + ".otf")
 guard let data = CGDataProvider(url: url as CFURL), let face = CGFont(data) else {
    fputs("Cannot open \(url.path). Install SF Pro in /Library/Fonts.\n", stderr)
    exit(1)
 }
 let font = CTFontCreateWithGraphicsFont(face, size, nil, nil)
 let attrs:[NSAttributedString.Key:Any]=[NSAttributedString.Key(kCTFontAttributeName as String):font,NSAttributedString.Key(kCTKernAttributeName as String):q["tracking"]!]
 let line=CTLineCreateWithAttributedString(NSAttributedString(string:q["txt"] as! String,attributes:attrs))
 let glyphPath=CGMutablePath()
 for run in CTLineGetGlyphRuns(line) as! [CTRun] {
    let count=CTRunGetGlyphCount(run)
    var glyphs=[CGGlyph](repeating:0,count:count)
    var pos=[CGPoint](repeating:.zero,count:count)
    CTRunGetGlyphs(run, CFRangeMake(0, 0), &glyphs)
    CTRunGetPositions(run, CFRangeMake(0, 0), &pos)
    let actual=(CTRunGetAttributes(run) as NSDictionary)[kCTFontAttributeName] as! CTFont
    for i in 0..<count {
      if let path=CTFontCreatePathForGlyph(actual, glyphs[i], nil) {
        glyphPath.addPath(path,transform:CGAffineTransform(a:1,b:0,c:0,d:-1,tx:pos[i].x,ty:-pos[i].y))
      }
    }
 }
 let box=glyphPath.boundingBoxOfPath
 let anchor = q["anchor"] as! String
 let scale = min(1, (q["max"] as! Double)/box.width)
 let dx = (q["x"] as! Double) - scale*(anchor=="l" ? box.minX : (anchor=="r" ? box.maxX : box.midX))
 let dy = (q["y"] as! Double) + (CTFontGetCapHeight(font)/2)
 var result=""
 func num(_ x:CGFloat)->String{String(Double((x*1000).rounded())/1000)}
 glyphPath.applyWithBlock { ptr in
    let el = ptr.pointee
    func pt(_ n:Int)->String{let p=el.points[n];return num(dx+scale*p.x)+" "+num(dy+p.y)}
    switch el.type{
    case .moveToPoint:result+="M"+pt(0)
    case .addLineToPoint:result+="L"+pt(0)
    case .addQuadCurveToPoint:result+="Q"+pt(0)+" "+pt(1)
    case .addCurveToPoint:result+="C"+pt(0)+" "+pt(1)+" "+pt(2)
    case .closeSubpath:result+="Z"
    @unknown default:break
    }
 }
 out[q["id"] as! String]=result
}
FileHandle.standardOutput.write(try JSONSerialization.data(withJSONObject:out))
