// Matrix Headlight System — Graduation Project Presentation (ENGLISH)
// Vehbi Ozan GÜZEL — 220504032
// June 2026

const pptxgen = require("pptxgenjs");
const pres = new pptxgen();
pres.layout = "LAYOUT_16x9";
pres.author = "Vehbi Ozan GÜZEL";
pres.title = "Matrix Headlight System";

const C = {
  darkBg:  "0B1929",
  darkBg2: "122236",
  blue:    "1565C0",
  cyan:    "00B4D8",
  cyanD:   "0096B7",
  light:   "F4F7FB",
  white:   "FFFFFF",
  dark:    "1A1A2E",
  gray:    "546E7A",
  amber:   "F59E0B",
  green:   "2E7D32",
  greenL:  "4CAF50",
  bar:     "0A1420",
  ice:     "B3D4F0",
};

const BASE = "C:/Users/ozang/OneDrive/Desktop/MatrixHeadlight_son/";

const makeShadow = () => ({ type:"outer", blur:6, offset:3, angle:135, color:"000000", opacity:0.18 });

function addSlideHeader(slide, title, subtitle) {
  slide.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:0.55, fill:{ color: C.darkBg2 }, line:{ color: C.darkBg2 } });
  slide.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:0.07, h:0.55, fill:{ color: C.cyan }, line:{ color: C.cyan } });
  slide.addText(title, { x:0.18, y:0, w:7.5, h:0.55, fontSize:18, bold:true, color: C.white, fontFace:"Calibri", valign:"middle", margin:0 });
  if (subtitle) {
    slide.addText(subtitle, { x:0.18, y:0, w:9.6, h:0.55, fontSize:10, color: C.ice, fontFace:"Calibri", align:"right", valign:"middle", margin:0 });
  }
  slide.addShape(pres.shapes.LINE, { x:0.07, y:0.55, w:9.93, h:0, line:{ color: C.cyan, width:1.5 } });
}

function addFooter(slide, pageNum, total) {
  slide.addShape(pres.shapes.RECTANGLE, { x:0, y:5.425, w:10, h:0.2, fill:{ color: C.bar }, line:{ color: C.bar } });
  slide.addText("Matrix Headlight System  •  Vehbi Ozan GÜZEL  •  June 2026", { x:0.2, y:5.43, w:8, h:0.18, fontSize:7, color:"4A6080", fontFace:"Calibri", margin:0 });
  slide.addText(`${pageNum} / ${total}`, { x:8.8, y:5.43, w:1, h:0.18, fontSize:7, color:"4A6080", fontFace:"Calibri", align:"right", margin:0 });
}

function card(slide, x, y, w, h, opts={}) {
  slide.addShape(pres.shapes.RECTANGLE, {
    x, y, w, h,
    fill:{ color: opts.fill || C.white },
    line:{ color: opts.border || "DDE3EE", width: opts.lw || 1 },
    shadow: opts.shadow ? makeShadow() : undefined
  });
}

const TOTAL = 13;

// ══════════════════════════════════════════════════════════════
// SLIDE 1 — COVER
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:0.06, fill:{ color: C.cyan }, line:{ color: C.cyan } });
  s.addShape(pres.shapes.RECTANGLE, { x:5.8, y:0.06, w:4.2, h:5.365, fill:{ color:"0D2137" }, line:{ color:"0D2137" } });
  s.addShape(pres.shapes.RECTANGLE, { x:0.5, y:0.85, w:0.07, h:3.3, fill:{ color: C.cyan }, line:{ color: C.cyan } });

  s.addText("ISTANBUL ATLAS UNIVERSITY", { x:0.7, y:0.15, w:5, h:0.32, fontSize:9.5, color: C.ice, fontFace:"Calibri", margin:0 });
  s.addText("Faculty of Engineering & Natural Sciences  |  Computer Engineering", { x:0.7, y:0.43, w:5, h:0.28, fontSize:8, color:"4A6A8A", fontFace:"Calibri", margin:0 });

  s.addText("Matrix Headlight\nSystem", { x:0.7, y:0.85, w:4.9, h:1.55, fontSize:38, bold:true, color: C.white, fontFace:"Calibri", valign:"top", margin:0 });
  s.addText("Camera-Based Adaptive LED Headlight Control", { x:0.7, y:2.45, w:4.9, h:0.45, fontSize:14, color: C.cyan, fontFace:"Calibri", italic:true, margin:0 });

  s.addShape(pres.shapes.LINE, { x:0.7, y:3.05, w:4.9, h:0, line:{ color:"1E3A5F", width:1 } });

  s.addText([
    { text:"Student: ", options:{ color: C.ice } },
    { text:"220504032 — Vehbi Ozan GÜZEL", options:{ color: C.white, bold:true } }
  ], { x:0.7, y:3.2, w:4.9, h:0.35, fontSize:12, fontFace:"Calibri", margin:0 });

  s.addText([
    { text:"Advisor: ", options:{ color: C.ice } },
    { text:"Asst. Prof. Dr. Adem ÖZYAVAŞ", options:{ color: C.white, bold:true } }
  ], { x:0.7, y:3.55, w:4.9, h:0.35, fontSize:12, fontFace:"Calibri", margin:0 });

  s.addText("Bachelor's Capstone Project  •  June 2026", { x:0.7, y:3.9, w:4.9, h:0.3, fontSize:10, color:"4A6A8A", fontFace:"Calibri", margin:0 });

  s.addImage({ path: BASE+"foto1.png", x:6.0, y:0.5, w:3.7, h:1.7 });
  s.addImage({ path: BASE+"foto4.png", x:5.9, y:2.4, w:3.8, h:2.0 });
  s.addText("12-Segment LED Headlight Module", { x:5.9, y:4.45, w:3.8, h:0.3, fontSize:8, color: C.ice, fontFace:"Calibri", align:"center", italic:true, margin:0 });

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:5.425, w:10, h:0.2, fill:{ color: C.bar }, line:{ color: C.bar } });
  s.addText("Istanbul Atlas University  •  Computer Engineering Capstone Project  •  2025–2026", { x:0.2, y:5.43, w:9.6, h:0.18, fontSize:7, color:"4A6080", fontFace:"Calibri", align:"center", margin:0 });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 2 — AGENDA
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Agenda", "2 / "+TOTAL);
  addFooter(s, 2, TOTAL);

  const items = [
    ["01", "Problem Definition & Objectives",       "Glare problem · Limitations of existing solutions · Goal"],
    ["02", "Literature Review & Originality",       "6 key references · Original contributions"],
    ["03", "Methodology",                           "System architecture · Hardware · Serial protocol · Software pipeline"],
    ["04", "Individual Contribution",               "Single student · Firmware + host app + hardware"],
    ["05", "Results",                               "Hardware tests · Software performance"],
    ["06", "Work Package Success Rate",             "Planning vs. actual completion"],
    ["07", "Conclusion & Future Work",              "Key achievements · Improvement suggestions"],
  ];

  items.forEach(([num, title, desc], i) => {
    const y = 0.75 + i * 0.65;
    s.addShape(pres.shapes.RECTANGLE, { x:0.3, y, w:0.45, h:0.45, fill:{ color: C.blue }, line:{ color: C.blue } });
    s.addText(num, { x:0.3, y, w:0.45, h:0.45, fontSize:11, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    s.addText(title, { x:0.88, y: y+0.01, w:4.0, h:0.24, fontSize:13, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(desc, { x:0.88, y: y+0.24, w:4.0, h:0.2, fontSize:9, color: C.gray, fontFace:"Calibri", margin:0 });
    if (i < items.length - 1) {
      s.addShape(pres.shapes.LINE, { x:0.3, y: y+0.5, w:9.4, h:0, line:{ color:"E0E7F0", width:0.5 } });
    }
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 3 — PROBLEM DEFINITION & OBJECTIVES
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Problem Definition & Objectives", "3 / "+TOTAL);
  addFooter(s, 3, TOTAL);

  card(s, 0.25, 0.7, 4.5, 4.55, { shadow:true, border:"D0DCF0" });
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.7, w:4.5, h:0.42, fill:{ color: C.blue }, line:{ color: C.blue } });
  s.addText("⚠  Problem", { x:0.25, y:0.7, w:4.5, h:0.42, fontSize:13, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const problems = [
    "High-beam headlights from oncoming vehicles cause dangerous glare during night driving",
    "Traditional 2-position (on/off) headlight systems are insufficient",
    "Premium Matrix LED systems (Audi, Mercedes, BMW) are very expensive",
    "Closed source — not available for research or customization",
  ];
  problems.forEach((t, i) => {
    s.addShape(pres.shapes.OVAL, { x:0.42, y:1.25+i*0.73, w:0.16, h:0.16, fill:{ color: C.blue }, line:{ color: C.blue } });
    s.addText(t, { x:0.68, y:1.22+i*0.73, w:3.9, h:0.55, fontSize:11, color: C.dark, fontFace:"Calibri", margin:0 });
  });

  card(s, 5.0, 0.7, 4.75, 4.55, { shadow:true, border:"D0DCF0" });
  s.addShape(pres.shapes.RECTANGLE, { x:5.0, y:0.7, w:4.75, h:0.42, fill:{ color: C.cyan }, line:{ color: C.cyan } });
  s.addText("🎯  Project Objectives", { x:5.0, y:0.7, w:4.75, h:0.42, fontSize:13, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const goals = [
    { label:"Low cost",           desc:"Open-source alternative to industrial systems" },
    { label:"12 independent LEDs",desc:"Per-segment control via ESP32 LEDC PWM" },
    { label:"Real-time",          desc:"~30 FPS — YOLOv8n ONNX + CUDA" },
    { label:"Hybrid detection",   desc:"YOLO + threshold-based headlight detector" },
    { label:"Fail-safe on",       desc:"200 ms watchdog — all LEDs on if connection lost" },
  ];
  goals.forEach((g, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x:5.15, y:1.25+i*0.7, w:0.06, h:0.45, fill:{ color: C.cyan }, line:{ color: C.cyan } });
    s.addText(g.label, { x:5.3, y:1.25+i*0.7, w:4.3, h:0.25, fontSize:12, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(g.desc,  { x:5.3, y:1.5+i*0.7,  w:4.3, h:0.2,  fontSize:10, color: C.gray, fontFace:"Calibri", margin:0 });
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 4 — LITERATURE REVIEW & ORIGINALITY
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Literature Review & Originality", "4 / "+TOTAL);
  addFooter(s, 4, TOTAL);

  const refs = [
    { num:"[1–3]", authors:"WHO (2023) · Audi AG (2013) · Berlak (2013)",  topic:"Glare safety risk, commercial Matrix LED systems" },
    { num:"[4]",   authors:"Redmon et al. (2016)",  topic:"YOLO — foundation of real-time object detection" },
    { num:"[5]",   authors:"Jocher et al. (2023)",  topic:"YOLOv8 — higher accuracy, improved speed" },
    { num:"[6]",   authors:"Hamm et al. (2012)",    topic:"Vehicle detection for pixel-based headlight control" },
    { num:"[7]",   authors:"Bucher et al. (2003)",  topic:"Image processing & behavior planning in intelligent vehicles" },
    { num:"[8–10]",authors:"Maier (2021) · Bradski (2008) · Peterson (1961)", topic:"ESP32 RT control, OpenCV, CRC standards" },
  ];

  refs.forEach((r, i) => {
    const row = Math.floor(i / 2);
    const col = i % 2;
    const x = 0.25 + col * 4.85;
    const y = 0.72 + row * 1.35;
    card(s, x, y, 4.6, 1.2, { shadow:true });
    s.addShape(pres.shapes.RECTANGLE, { x, y, w:0.7, h:1.2, fill:{ color: C.blue }, line:{ color: C.blue } });
    s.addText(r.num, { x, y, w:0.7, h:1.2, fontSize:10, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0, wrap:true });
    s.addText(r.authors, { x: x+0.78, y: y+0.1, w:3.7, h:0.35, fontSize:10, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(r.topic,   { x: x+0.78, y: y+0.46, w:3.7, h:0.55, fontSize:9.5, color: C.gray, fontFace:"Calibri", margin:0 });
  });

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:4.78, w:9.5, h:0.55, fill:{ color: C.darkBg }, line:{ color: C.darkBg } });
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:4.78, w:0.07, h:0.55, fill:{ color: C.cyan }, line:{ color: C.cyan } });
  s.addText("Originality:  no ultralytics dependency — ONNX + onnxruntime-gpu  |  hybrid headlight detector  |  low-cost embedded system integration", {
    x:0.4, y:4.78, w:9.1, h:0.55, fontSize:10, color: C.white, fontFace:"Calibri", valign:"middle", margin:0
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 5 — SYSTEM ARCHITECTURE
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Methodology — System Architecture", "5 / "+TOTAL);
  addFooter(s, 5, TOTAL);

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.72, w:5.4, h:2.05, fill:{ color:"EBF5FF" }, line:{ color:"A3C6E8", width:1.5 } });
  s.addText("SOFTWARE LAYER  (Python — Host Computer)", { x:0.25, y:0.72, w:5.4, h:0.36, fontSize:10, bold:true, color: C.blue, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const swBlocks = ["USB Camera\n1280×720@30FPS", "YOLOv8n ONNX\n(CUDAExecutionProvider)", "Headlight Detector\n(Brightness+HSV)", "LED Mapping\nbbox→LED idx", "Serial Send\n16-byte CRC8"];
  swBlocks.forEach((t, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x: 0.35 + i*1.05, y:1.15, w:0.95, h:1.45, fill:{ color: C.white }, line:{ color: C.blue, width:1 }, shadow: makeShadow() });
    s.addText(t, { x: 0.35 + i*1.05, y:1.15, w:0.95, h:1.45, fontSize:8, color: C.dark, fontFace:"Calibri", align:"center", valign:"middle" });
    if (i < swBlocks.length-1) {
      s.addShape(pres.shapes.LINE, { x:1.28+i*1.05, y:1.88, w:0.12, h:0, line:{ color: C.cyan, width:2 } });
    }
  });

  s.addShape(pres.shapes.LINE, { x:2.95, y:2.77, w:0, h:0.3, line:{ color: C.cyan, width:2.5 } });
  s.addText("▼", { x:2.7, y:3.0, w:0.5, h:0.22, fontSize:14, color: C.cyan, align:"center", margin:0 });

  s.addShape(pres.shapes.RECTANGLE, { x:1.8, y:3.22, w:2.3, h:0.35, fill:{ color:"FFF3CD" }, line:{ color:"F0AD4E" } });
  s.addText("USB-UART Bridge  —  115200 baud", { x:1.8, y:3.22, w:2.3, h:0.35, fontSize:9, color:"7A5200", fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  s.addText("▼", { x:2.7, y:3.57, w:0.5, h:0.22, fontSize:14, color: C.cyan, align:"center", margin:0 });

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:3.78, w:5.4, h:1.5, fill:{ color:"E8F5E9" }, line:{ color:"81C784", width:1.5 } });
  s.addText("HARDWARE LAYER  (ESP32 DevKit V1)", { x:0.25, y:3.78, w:5.4, h:0.33, fontSize:10, bold:true, color: C.green, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
  const hwBlocks = ["LEDC PWM\n12 Channels\n5 kHz / 8-bit", "GPIO Pins\n19·32·21·18·33·13\n17·25·23·16·26·27", "Transistor\nDrivers\n(350 mA/LED)", "12 × 3W\nPower LED\n5° Lens"];
  hwBlocks.forEach((t, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x:0.38+i*1.3, y:4.15, w:1.15, h:1.0, fill:{ color: C.white }, line:{ color:"81C784", width:1 }, shadow: makeShadow() });
    s.addText(t, { x:0.38+i*1.3, y:4.15, w:1.15, h:1.0, fontSize:8, color: C.dark, fontFace:"Calibri", align:"center", valign:"middle" });
    if (i < hwBlocks.length-1) {
      s.addShape(pres.shapes.LINE, { x:1.51+i*1.3, y:4.65, w:0.25, h:0, line:{ color:"81C784", width:1.5 } });
    }
  });

  s.addImage({ path: BASE+"foto2.png", x:5.85, y:0.72, w:3.9, h:2.3 });
  s.addImage({ path: BASE+"foto3.png", x:5.85, y:3.15, w:3.9, h:2.2 });
  s.addText("3D Design — Front and Top Views", { x:5.85, y:5.2, w:3.9, h:0.2, fontSize:7.5, color: C.gray, fontFace:"Calibri", align:"center", italic:true, margin:0 });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 6 — HARDWARE COMPONENTS
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Methodology — Hardware Components", "6 / "+TOTAL);
  addFooter(s, 6, TOTAL);

  const specs = [
    { icon:"⚡", title:"ESP32 DevKit V1", lines:["Xtensa LX6 dual-core  •  240 MHz", "520 KB SRAM  •  LEDC PWM peripheral", "5 kHz / 8-bit resolution (0–255)"] },
    { icon:"💡", title:"12 × 3W Power LED", lines:["White  •  5° narrow-angle optical lens", "Transistor-based driver (350 mA/channel)", "Inverted PWM: 0 = full bright, 255 = off"] },
    { icon:"📷", title:"USB Camera",        lines:["Microsoft LifeCam HD-3000", "1280×720 @ 30 FPS  •  USB connected", "Mirroring compensation via cv2.flip"] },
  ];
  specs.forEach((sp, i) => {
    const y = 0.72 + i*1.55;
    card(s, 0.25, y, 4.8, 1.42, { shadow:true });
    s.addText(sp.icon+"  "+sp.title, { x:0.35, y: y+0.08, w:4.5, h:0.35, fontSize:13, bold:true, color: C.blue, fontFace:"Calibri", margin:0 });
    sp.lines.forEach((l, j) => {
      s.addText("• "+l, { x:0.45, y: y+0.45+j*0.3, w:4.5, h:0.28, fontSize:10.5, color: C.dark, fontFace:"Calibri", margin:0 });
    });
  });

  card(s, 5.25, 0.72, 4.5, 4.55, { shadow:true });
  s.addShape(pres.shapes.RECTANGLE, { x:5.25, y:0.72, w:4.5, h:0.38, fill:{ color: C.darkBg }, line:{ color: C.darkBg } });
  s.addText("GPIO Pin Assignment (LED 0 → 11)", { x:5.25, y:0.72, w:4.5, h:0.38, fontSize:11, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const gpioData = [
    [["LED No","Pin"],["LED No","Pin"]],
    [["LED 0","GPIO 19"],["LED 6","GPIO 17"]],
    [["LED 1","GPIO 32"],["LED 7","GPIO 25"]],
    [["LED 2","GPIO 21"],["LED 8","GPIO 23"]],
    [["LED 3","GPIO 18"],["LED 9","GPIO 16"]],
    [["LED 4","GPIO 33"],["LED 10","GPIO 26"]],
    [["LED 5","GPIO 13"],["LED 11","GPIO 27"]],
  ];
  gpioData.forEach((row, ri) => {
    const y = 1.15 + ri*0.55;
    const isHead = ri === 0;
    const bg = isHead ? C.blue : (ri%2===0 ? "F7FAFF" : C.white);
    const tc = isHead ? C.white : C.dark;
    [[5.35,5.95],[6.9,7.5]].forEach(([x1,x2], ci) => {
      s.addShape(pres.shapes.RECTANGLE, { x:x1, y, w:0.55, h:0.5, fill:{ color: bg }, line:{ color:"DDE3EE" } });
      s.addText(row[ci][0], { x:x1, y, w:0.55, h:0.5, fontSize:isHead?10:9.5, bold:isHead, color:tc, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
      s.addShape(pres.shapes.RECTANGLE, { x:x2, y, w:0.85, h:0.5, fill:{ color: bg }, line:{ color:"DDE3EE" } });
      s.addText(row[ci][1], { x:x2, y, w:0.85, h:0.5, fontSize:isHead?10:9.5, bold:isHead, color: isHead?tc:C.blue, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    });
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 7 — SERIAL PROTOCOL & SOFTWARE PARAMETERS
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Methodology — Serial Protocol & Software Parameters", "7 / "+TOTAL);
  addFooter(s, 7, TOTAL);

  s.addText("16-Byte Serial Packet Structure  (115200 baud — USB-UART):", { x:0.25, y:0.65, w:9.5, h:0.3, fontSize:12, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });

  const pktCells = [
    { label:"0xAA", sub:"Sync 1", w:0.9, color: C.blue },
    { label:"0x55", sub:"Sync 2", w:0.9, color: C.blue },
    { label:"b0",   sub:"LED 0", w:0.65, color:"1E88E5" },
    { label:"b1",   sub:"LED 1", w:0.65, color:"1E88E5" },
    { label:"b2",   sub:"LED 2", w:0.65, color:"1E88E5" },
    { label:"...",  sub:"...", w:0.45, color:"546E7A" },
    { label:"b11",  sub:"LED 11", w:0.65, color:"1E88E5" },
    { label:"CRC8", sub:"Dallas", w:0.9, color:"D32F2F" },
  ];
  let px = 0.25;
  pktCells.forEach(c => {
    s.addShape(pres.shapes.RECTANGLE, { x:px, y:1.02, w:c.w, h:0.52, fill:{ color: c.color }, line:{ color:"FFFFFF", width:1.5 } });
    s.addText(c.label, { x:px, y:1.02, w:c.w, h:0.3, fontSize:10.5, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    s.addText(c.sub,   { x:px, y:1.32, w:c.w, h:0.22, fontSize:7.5, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    px += c.w + 0.04;
  });

  const protNotes = [
    "🔵  0xAA / 0x55 — Synchronization bytes (packet start detection)",
    "🟦  b0–b11 — 12 LED brightness values (0–255, inverted PWM: 255 = off)",
    "🔴  CRC8 — Error detection with Dallas/Maxim polynomial",
    "🛡  Watchdog — If no packet received within 200 ms, all LEDs turn on (fail-safe)",
  ];
  protNotes.forEach((n, i) => {
    s.addText(n, { x:0.25, y:1.65+i*0.3, w:9.5, h:0.28, fontSize:10.5, color: C.dark, fontFace:"Calibri", margin:0 });
  });

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:2.97, w:9.5, h:0.36, fill:{ color: C.darkBg2 }, line:{ color: C.darkBg2 } });
  s.addText("Key Software Parameters", { x:0.25, y:2.97, w:9.5, h:0.36, fontSize:11, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const params = [
    ["YOLO_CONF",            "0.18",           "Confidence threshold (low for night-time vehicles)"],
    ["YOLO_PERSIST_FRAMES",  "25 frames",      "Bbox retention after YOLO loss"],
    ["HOLD_FRAMES",          "8 frames (~270ms)","Keep LED off after target loss"],
    ["NEIGHBOR_SPREAD",      "1",              "Adjacent LED spread (3 LEDs dimmed)"],
    ["MIN_BBOX_WIDTH",       "20 px",          "Noise filter minimum bbox width"],
  ];
  params.forEach(([name, val, desc], i) => {
    const y = 3.38 + i*0.42;
    const bg = i%2===0 ? "F7FAFF" : C.white;
    s.addShape(pres.shapes.RECTANGLE, { x:0.25, y, w:9.5, h:0.4, fill:{ color: bg }, line:{ color:"E0E7F0" } });
    s.addText(name, { x:0.35, y, w:2.4, h:0.4, fontSize:10, bold:true, color: C.blue, fontFace:"Calibri", valign:"middle", margin:0 });
    s.addText(val,  { x:2.8, y, w:1.8, h:0.4, fontSize:10, color: C.dark, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    s.addText(desc, { x:4.65, y, w:5.0, h:0.4, fontSize:10, color: C.gray, fontFace:"Calibri", valign:"middle", margin:0 });
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 8 — IMAGE PROCESSING PIPELINE
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Methodology — Image Processing Pipeline", "8 / "+TOTAL);
  addFooter(s, 8, TOTAL);

  const steps = [
    { n:"1", t:"Image Acquisition",  d:"1280×720 @ 30 FPS\nUSB Camera" },
    { n:"2", t:"Pre-processing",     d:"cv2.flip\nMirror compensation" },
    { n:"3", t:"YOLO Detection",     d:"YOLOv8n ONNX\nCUDA ~30 FPS" },
    { n:"4", t:"Headlight Detector", d:"Brightness threshold\nHSV red filter" },
    { n:"5", t:"Hybrid Decision",    d:"If YOLO bbox → use YOLO\nElse → headlight detector" },
    { n:"6", t:"LED Mapping",        d:"bbox→LED index\nNeighbor spread" },
    { n:"7", t:"Hold Mechanism",     d:"8 frames (~270ms)\nFlicker prevention" },
    { n:"8", t:"Serial Transmission",d:"16-byte packet\nCRC8 to ESP32" },
  ];

  [[0,4],[4,8]].forEach(([from, to], row) => {
    const y = 0.72 + row * 2.25;
    steps.slice(from, to).forEach((st, i) => {
      const x = 0.2 + i * 2.45;
      const colors = ["1565C0","0277BD","0288D1","00838F","00695C","2E7D32","1565C0","6A1B9A"];
      const clr = colors[from+i];
      s.addShape(pres.shapes.RECTANGLE, { x, y, w:2.25, h:2.0, fill:{ color: C.white }, line:{ color: clr, width:2 }, shadow: makeShadow() });
      s.addShape(pres.shapes.OVAL, { x: x+0.88, y: y+0.08, w:0.48, h:0.48, fill:{ color: clr }, line:{ color: clr } });
      s.addText(st.n, { x: x+0.88, y: y+0.08, w:0.48, h:0.48, fontSize:13, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
      s.addText(st.t, { x: x+0.1, y: y+0.62, w:2.05, h:0.52, fontSize:11, bold:true, color: C.dark, fontFace:"Calibri", align:"center", margin:0 });
      s.addText(st.d, { x: x+0.1, y: y+1.18, w:2.05, h:0.65, fontSize:9.5, color: C.gray, fontFace:"Calibri", align:"center", margin:0 });
      if (i < 3) {
        s.addText("→", { x: x+2.25, y: y+0.85, w:0.2, h:0.3, fontSize:14, bold:true, color: clr, align:"center", margin:0 });
      }
    });
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 9 — INDIVIDUAL CONTRIBUTION
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Individual Contribution", "9 / "+TOTAL);
  addFooter(s, 9, TOTAL);

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.68, w:9.5, h:0.52, fill:{ color:"EBF5FF" }, line:{ color:"B3D4F0" } });
  s.addText("This work was carried out entirely by a single student — all design, development, and testing phases were completed by Vehbi Ozan GÜZEL.", {
    x:0.4, y:0.68, w:9.2, h:0.52, fontSize:11, color: C.blue, fontFace:"Calibri", valign:"middle", italic:true, margin:0
  });

  const cats = [
    {
      icon:"🔧", title:"Firmware (ESP32 C)", color: C.blue,
      items:["LEDC PWM — 12 independent channel control","16-byte binary protocol parser (ring buffer)","Dallas/Maxim CRC8 verification","200 ms watchdog & fail-safe mechanism","Knight Rider startup animation"]
    },
    {
      icon:"🐍", title:"Host Application (Python)", color:"1565C0",
      items:["YOLOv8n ONNX — onnxruntime-gpu integration","Threshold-based headlight detector (detector_headlight.py)","Hybrid decision engine & LED mapping algorithm","HOLD/PERSIST flicker prevention mechanism","Configuration module (config.py)"]
    },
    {
      icon:"🔩", title:"Hardware Design & Assembly", color: C.green,
      items:["12 × 3W LED + 5° lens mechanical mounting","Transistor-based driver circuit design","CAD modeling (SolidWorks/Fusion 360)","System integration & cable management"]
    },
  ];

  cats.forEach((cat, i) => {
    const x = 0.25 + i * 3.2;
    card(s, x, 1.3, 3.05, 3.95, { shadow:true });
    s.addShape(pres.shapes.RECTANGLE, { x, y:1.3, w:3.05, h:0.42, fill:{ color: cat.color }, line:{ color: cat.color } });
    s.addText(cat.icon+"  "+cat.title, { x: x+0.08, y:1.3, w:2.9, h:0.42, fontSize:10.5, bold:true, color: C.white, fontFace:"Calibri", valign:"middle", margin:0 });
    cat.items.forEach((item, j) => {
      s.addText([
        { text:"• ", options:{ color: cat.color, bold:true } },
        { text:item, options:{ color: C.dark } }
      ], { x: x+0.12, y:1.8+j*0.66, w:2.82, h:0.58, fontSize:10, fontFace:"Calibri", margin:0 });
    });
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 10 — RESULTS
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Results — Test Outcomes", "10 / "+TOTAL);
  addFooter(s, 10, TOTAL);

  s.addText("Hardware Test Results", { x:0.25, y:0.68, w:4.7, h:0.32, fontSize:12, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });

  const hwTests = [
    ["Knight Rider Animation",   "✓ PASS"],
    ["CRC8 Error Detection",      "✓ PASS"],
    ["Watchdog (200 ms)",         "✓ PASS"],
    ["PWM Inversion",             "✓ PASS"],
    ["Neighbor LED Spread",       "✓ PASS"],
    ["Single LED PWM Control",    "✓ PASS"],
  ];

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:1.02, w:4.7, h:0.38, fill:{ color: C.darkBg }, line:{ color: C.darkBg } });
  s.addText("Test Name", { x:0.35, y:1.02, w:3.0, h:0.38, fontSize:10, bold:true, color: C.white, fontFace:"Calibri", valign:"middle", margin:0 });
  s.addText("Result",    { x:3.4,  y:1.02, w:1.45, h:0.38, fontSize:10, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  hwTests.forEach(([name, result], i) => {
    const y = 1.44 + i * 0.52;
    s.addShape(pres.shapes.RECTANGLE, { x:0.25, y, w:4.7, h:0.5, fill:{ color: i%2===0?"F7FAFF":C.white }, line:{ color:"E0E7F0" } });
    s.addText(name, { x:0.35, y, w:3.0, h:0.5, fontSize:10, color: C.dark, fontFace:"Calibri", valign:"middle", margin:0 });
    s.addShape(pres.shapes.RECTANGLE, { x:3.4, y: y+0.1, w:1.45, h:0.3, fill:{ color:"E8F5E9" }, line:{ color:"A5D6A7" } });
    s.addText(result, { x:3.4, y: y+0.1, w:1.45, h:0.3, fontSize:9.5, bold:true, color: C.green, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
  });

  s.addText("Software Performance Results", { x:5.2, y:0.68, w:4.55, h:0.32, fontSize:12, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });

  const swPerf = [
    { metric:"GPU FPS (RTX 3060 + CUDA)",   val:"28–32 FPS", clr: C.blue },
    { metric:"CPU FPS (without CUDA)",       val:"5–7 FPS",   clr: C.gray },
    { metric:"Near vehicle detection (YOLO)",val:"~95%+",     clr: C.green },
    { metric:"Far vehicle detection (YOLO)", val:"~70%",      clr:"F57C00" },
    { metric:"Headlight detector (night)",   val:"~80%",      clr: C.cyan },
    { metric:"Serial packet latency",        val:"< 5 ms",    clr: C.blue },
    { metric:"End-to-end latency",           val:"< 35 ms",   clr: C.blue },
  ];

  swPerf.forEach((p, i) => {
    const y = 1.02 + i * 0.62;
    card(s, 5.2, y, 4.55, 0.58, { border:"DDE3EE" });
    s.addShape(pres.shapes.RECTANGLE, { x:5.2, y, w:0.07, h:0.58, fill:{ color: p.clr }, line:{ color: p.clr } });
    s.addText(p.metric, { x:5.36, y: y+0.04, w:3.0, h:0.26, fontSize:10.5, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(p.val, { x:8.42, y: y+0.04, w:1.25, h:0.5, fontSize:14, bold:true, color: p.clr, fontFace:"Calibri", align:"right", valign:"middle", margin:0 });
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 11 — WORK PACKAGE SUCCESS RATE
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Work Package Success Rate", "11 / "+TOTAL);
  addFooter(s, 11, TOTAL);

  const packages = [
    { name:"Hardware Design\n& Assembly",          pct:100 },
    { name:"ESP32 Firmware\nDevelopment",           pct:100 },
    { name:"Python Host\nApplication",              pct:100 },
    { name:"YOLO Integration\n(ONNX+CUDA)",         pct:100 },
    { name:"Headlight Detector\nDevelopment",       pct:100 },
    { name:"System Testing\n& Verification",        pct:90 },
    { name:"Reporting",                             pct:100 },
  ];

  s.addText("All 7 planned work packages have been successfully completed.", {
    x:0.25, y:0.65, w:9.5, h:0.3, fontSize:11, color: C.gray, fontFace:"Calibri", margin:0
  });

  packages.forEach((pkg, i) => {
    const y = 1.02 + i * 0.63;
    const barW = 6.0;
    const fillW = barW * pkg.pct / 100;
    const clr = pkg.pct === 100 ? C.green : C.cyan;

    s.addText(pkg.name, { x:0.25, y, w:2.9, h:0.58, fontSize:10, color: C.dark, fontFace:"Calibri", valign:"middle", margin:0 });
    s.addShape(pres.shapes.RECTANGLE, { x:3.2, y: y+0.14, w:barW, h:0.3, fill:{ color:"E0E7F0" }, line:{ color:"D0D9EC" } });
    s.addShape(pres.shapes.RECTANGLE, { x:3.2, y: y+0.14, w:fillW, h:0.3, fill:{ color: clr }, line:{ color: clr } });
    s.addText(`${pkg.pct}%`, { x:9.3, y, w:0.7, h:0.58, fontSize:13, bold:true, color: clr, fontFace:"Calibri", align:"right", valign:"middle", margin:0 });
  });

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:5.07, w:9.5, h:0.32, fill:{ color:"E8F5E9" }, line:{ color:"A5D6A7" } });
  s.addText("Overall Success Rate:  98.6%  —  All core requirements have been met", {
    x:0.35, y:5.07, w:9.2, h:0.32, fontSize:11, bold:true, color: C.green, fontFace:"Calibri", valign:"middle", margin:0
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 12 — CONCLUSION & FUTURE WORK
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Conclusion & Future Work", "12 / "+TOTAL);
  addFooter(s, 12, TOTAL);

  card(s, 0.25, 0.68, 4.65, 4.6, { shadow:true });
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.68, w:4.65, h:0.4, fill:{ color: C.green }, line:{ color: C.green } });
  s.addText("✅  Key Achievements", { x:0.25, y:0.68, w:4.65, h:0.4, fontSize:12, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const achievements = [
    "12-channel independent PWM — ~30 FPS real-time",
    "YOLOv8n ONNX + headlight detector hybrid pipeline",
    "Reliable communication with CRC8 & 200 ms watchdog",
    "Bbox-overlap based LED mapping algorithm",
    "LED flicker prevented via PERSIST + HOLD",
    "Fail-safe: all LEDs on when hardware connection is lost",
    "Low cost — open-source architecture",
  ];
  achievements.forEach((a, i) => {
    s.addShape(pres.shapes.OVAL, { x:0.38, y:1.16+i*0.52, w:0.16, h:0.16, fill:{ color: C.green }, line:{ color: C.green } });
    s.addText(a, { x:0.62, y:1.13+i*0.52, w:4.18, h:0.42, fontSize:10.5, color: C.dark, fontFace:"Calibri", margin:0 });
  });

  card(s, 5.1, 0.68, 4.65, 4.6, { shadow:true });
  s.addShape(pres.shapes.RECTANGLE, { x:5.1, y:0.68, w:4.65, h:0.4, fill:{ color: C.cyan }, line:{ color: C.cyan } });
  s.addText("🔭  Future Work", { x:5.1, y:0.68, w:4.65, h:0.4, fontSize:12, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const future = [
    { t:"Night-Trained Model",     d:"COCO insufficient — fine-tune with night vehicle dataset" },
    { t:"Optical Calibration",     d:"LED angle ↔ pixel coordinate mapping tool" },
    { t:"Predictive Control",      d:"Proactive LED transitions using vehicle speed/direction" },
    { t:"More Segments",           d:"Finer granularity dimming zones" },
    { t:"Embedded Deployment",     d:"On-vehicle operation with Raspberry Pi / Jetson Nano" },
  ];
  future.forEach((f, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x:5.2, y:1.16+i*0.78, w:0.06, h:0.6, fill:{ color: C.cyan }, line:{ color: C.cyan } });
    s.addText(f.t, { x:5.36, y:1.16+i*0.78, w:4.25, h:0.28, fontSize:11, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(f.d, { x:5.36, y:1.44+i*0.78, w:4.25, h:0.3, fontSize:10, color: C.gray, fontFace:"Calibri", margin:0 });
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 13 — THANK YOU / QUESTIONS
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:0.06, fill:{ color: C.cyan }, line:{ color: C.cyan } });

  s.addImage({ path: BASE+"foto1.png", x:0.4, y:0.5, w:4.5, h:2.1 });
  s.addImage({ path: BASE+"foto4.png", x:0.4, y:2.8, w:4.5, h:2.0 });
  s.addText("Matrix Headlight — 12-Segment LED Headlight Module", { x:0.4, y:4.88, w:4.5, h:0.22, fontSize:8, color:"4A6A8A", fontFace:"Calibri", align:"center", italic:true, margin:0 });

  s.addShape(pres.shapes.RECTANGLE, { x:0.0, y:0.06, w:0.06, h:5.565, fill:{ color:"0A1420" }, line:{ color:"0A1420" } });
  s.addShape(pres.shapes.RECTANGLE, { x:5.15, y:0.06, w:0.04, h:5.565, fill:{ color:"1E3A5F" }, line:{ color:"1E3A5F" } });

  s.addText("Thank You for\nListening", { x:5.3, y:1.0, w:4.4, h:1.2, fontSize:34, bold:true, color: C.white, fontFace:"Calibri", align:"center", margin:0 });

  s.addShape(pres.shapes.LINE, { x:5.5, y:2.32, w:4.0, h:0, line:{ color: C.cyan, width:2 } });

  s.addText("Questions?", { x:5.3, y:2.45, w:4.4, h:0.5, fontSize:22, color: C.cyan, fontFace:"Calibri", align:"center", italic:true, margin:0 });

  s.addText("Vehbi Ozan GÜZEL  —  220504032", { x:5.3, y:3.15, w:4.4, h:0.35, fontSize:13, color: C.white, bold:true, fontFace:"Calibri", align:"center", margin:0 });
  s.addText("Asst. Prof. Dr. Adem ÖZYAVAŞ  (Advisor)", { x:5.3, y:3.5, w:4.4, h:0.3, fontSize:11, color: C.ice, fontFace:"Calibri", align:"center", margin:0 });
  s.addText("Computer Engineering  •  June 2026", { x:5.3, y:3.82, w:4.4, h:0.3, fontSize:10, color:"4A6A8A", fontFace:"Calibri", align:"center", margin:0 });

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:5.425, w:10, h:0.2, fill:{ color: C.bar }, line:{ color: C.bar } });
  s.addText("Istanbul Atlas University  •  Faculty of Engineering & Natural Sciences  •  2025–2026", { x:0.2, y:5.43, w:9.6, h:0.18, fontSize:7, color:"4A6080", fontFace:"Calibri", align:"center", margin:0 });
}

// ══════════════════════════════════════════════════════════════
// SAVE
// ══════════════════════════════════════════════════════════════
pres.writeFile({ fileName: BASE + "MatrixHeadlight_Presentation_EN.pptx" })
  .then(() => console.log("✅  MatrixHeadlight_Presentation_EN.pptx saved!"))
  .catch(e => console.error("ERROR:", e));
