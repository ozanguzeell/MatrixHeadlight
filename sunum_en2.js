// Matrix Headlight System — Graduation Presentation (ENGLISH, Simplified v2)
// Vehbi Ozan GÜZEL — 220504032 — June 2026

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
  light:   "F4F7FB",
  white:   "FFFFFF",
  dark:    "1A1A2E",
  gray:    "546E7A",
  green:   "2E7D32",
  bar:     "0A1420",
  ice:     "B3D4F0",
};

const BASE = "C:/Users/ozang/OneDrive/Desktop/MatrixHeadlight_son/";
const TOTAL = 12;

const makeShadow = () => ({ type:"outer", blur:5, offset:3, angle:135, color:"000000", opacity:0.15 });

function hdr(s, title, pg) {
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:0.52, fill:{color:C.darkBg2}, line:{color:C.darkBg2} });
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:0.07, h:0.52, fill:{color:C.cyan}, line:{color:C.cyan} });
  s.addText(title, { x:0.18, y:0, w:8.5, h:0.52, fontSize:18, bold:true, color:C.white, fontFace:"Calibri", valign:"middle", margin:0 });
  s.addText(pg+" / "+TOTAL, { x:9.0, y:0, w:0.85, h:0.52, fontSize:10, color:C.ice, fontFace:"Calibri", align:"right", valign:"middle", margin:0 });
  s.addShape(pres.shapes.LINE, { x:0.07, y:0.52, w:9.93, h:0, line:{color:C.cyan, width:1.5} });
}

function ftr(s, pg) {
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:5.42, w:10, h:0.2, fill:{color:C.bar}, line:{color:C.bar} });
  s.addText("Matrix Headlight System  •  Vehbi Ozan GÜZEL  •  June 2026", { x:0.2, y:5.43, w:9.6, h:0.18, fontSize:7, color:"4A6080", fontFace:"Calibri", align:"center", margin:0 });
}

function box(s, x, y, w, h, fill, border) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill:{color:fill||C.white}, line:{color:border||"DDE3EE", width:1}, shadow:makeShadow() });
}

// ══════════════════════════════════════════════════════
// SLIDE 1 — COVER
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:0.06, fill:{color:C.cyan}, line:{color:C.cyan} });
  s.addShape(pres.shapes.RECTANGLE, { x:5.8, y:0.06, w:4.2, h:5.36, fill:{color:"0D2137"}, line:{color:"0D2137"} });
  s.addShape(pres.shapes.RECTANGLE, { x:0.5, y:0.85, w:0.07, h:3.2, fill:{color:C.cyan}, line:{color:C.cyan} });

  s.addText("ISTANBUL ATLAS UNIVERSITY", { x:0.7, y:0.15, w:5, h:0.3, fontSize:9.5, color:C.ice, fontFace:"Calibri", margin:0 });
  s.addText("Faculty of Engineering & Natural Sciences  |  Software Engineering", { x:0.7, y:0.42, w:5, h:0.26, fontSize:8, color:"4A6A8A", fontFace:"Calibri", margin:0 });

  s.addText("Matrix Headlight\nSystem", { x:0.7, y:0.85, w:4.9, h:1.5, fontSize:38, bold:true, color:C.white, fontFace:"Calibri", valign:"top", margin:0 });
  s.addText("Camera-Based Adaptive LED Headlight Control", { x:0.7, y:2.42, w:4.9, h:0.42, fontSize:14, color:C.cyan, fontFace:"Calibri", italic:true, margin:0 });

  s.addShape(pres.shapes.LINE, { x:0.7, y:3.0, w:4.9, h:0, line:{color:"1E3A5F", width:1} });

  s.addText([{text:"Student: ", options:{color:C.ice}}, {text:"220504032 — Vehbi Ozan GÜZEL", options:{color:C.white, bold:true}}],
    { x:0.7, y:3.15, w:4.9, h:0.34, fontSize:12, fontFace:"Calibri", margin:0 });
  s.addText([{text:"Advisor: ", options:{color:C.ice}}, {text:"Dr. Adem ÖZYAVAŞ", options:{color:C.white, bold:true}}],
    { x:0.7, y:3.5, w:4.9, h:0.34, fontSize:12, fontFace:"Calibri", margin:0 });
  s.addText("Bachelor's Graduation Project  •  June 2026", { x:0.7, y:3.86, w:4.9, h:0.28, fontSize:10, color:"4A6A8A", fontFace:"Calibri", margin:0 });

  s.addImage({ path:BASE+"foto1.png", x:6.0, y:0.5, w:3.7, h:1.7 });
  s.addImage({ path:BASE+"foto4.png", x:5.9, y:2.4, w:3.8, h:2.0 });
  s.addText("12-Segment LED Headlight Module", { x:5.9, y:4.45, w:3.8, h:0.28, fontSize:8, color:C.ice, fontFace:"Calibri", align:"center", italic:true, margin:0 });

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:5.42, w:10, h:0.2, fill:{color:C.bar}, line:{color:C.bar} });
  s.addText("Istanbul Atlas University  •  Software Engineering Graduation Project  •  2025–2026", { x:0.2, y:5.43, w:9.6, h:0.18, fontSize:7, color:"4A6080", fontFace:"Calibri", align:"center", margin:0 });
}

// ══════════════════════════════════════════════════════
// SLIDE 2 — AGENDA
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "Agenda", 2); ftr(s, 2);

  const items = [
    ["01", "Problem & Objective"],
    ["02", "Literature Review"],
    ["03", "How the System Works"],
    ["04", "Hardware"],
    ["05", "Hardware Demo"],
    ["06", "Software"],
    ["07", "Results"],
    ["08", "Work Package Success"],
    ["09", "Conclusion"],
  ];

  items.forEach(([num, title], i) => {
    const col = Math.floor(i / 5);
    const row = i % 5;
    const x = 1.0 + col * 4.5;
    const y = 0.75 + row * 0.9;
    s.addShape(pres.shapes.RECTANGLE, { x, y, w:0.42, h:0.42, fill:{color:C.blue}, line:{color:C.blue} });
    s.addText(num, { x, y, w:0.42, h:0.42, fontSize:11, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    s.addText(title, { x:x+0.55, y:y+0.06, w:3.7, h:0.32, fontSize:14, bold:true, color:C.dark, fontFace:"Calibri", margin:0 });
    s.addShape(pres.shapes.LINE, { x, y:y+0.52, w:3.8, h:0, line:{color:"E0E7F0", width:0.5} });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 3 — PROBLEM & OBJECTIVE
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "Problem & Objective", 3); ftr(s, 3);

  // LEFT — Problem
  box(s, 0.25, 0.68, 4.5, 4.6);
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.68, w:4.5, h:0.42, fill:{color:C.blue}, line:{color:C.blue} });
  s.addText("The Problem", { x:0.25, y:0.68, w:4.5, h:0.42, fontSize:14, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const problems = [
    "At night, headlights from oncoming vehicles blind the driver",
    "This \"glare\" effect is dangerous and causes accidents",
    "Current headlights are simply ON or OFF — no smart dimming",
    "There is no affordable, open-source solution for research",
  ];
  problems.forEach((t, i) => {
    s.addShape(pres.shapes.OVAL, { x:0.42, y:1.28+i*0.82, w:0.15, h:0.15, fill:{color:C.blue}, line:{color:C.blue} });
    s.addText(t, { x:0.66, y:1.24+i*0.82, w:3.92, h:0.62, fontSize:12, color:C.dark, fontFace:"Calibri", margin:0 });
  });

  // RIGHT — Objective
  box(s, 5.0, 0.68, 4.75, 4.6);
  s.addShape(pres.shapes.RECTANGLE, { x:5.0, y:0.68, w:4.75, h:0.42, fill:{color:C.cyan}, line:{color:C.cyan} });
  s.addText("The Objective", { x:5.0, y:0.68, w:4.75, h:0.42, fontSize:14, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const goals = [
    { label:"Detect oncoming vehicles", desc:"Using a camera and AI (YOLO)" },
    { label:"Dim only the right LEDs",  desc:"12 LEDs controlled independently" },
    { label:"Keep other areas bright",  desc:"Driver still sees the road clearly" },
    { label:"Never go fully dark",      desc:"Fail-safe: LEDs always on if system fails" },
  ];
  goals.forEach((g, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x:5.15, y:1.28+i*0.74, w:0.06, h:0.46, fill:{color:C.cyan}, line:{color:C.cyan} });
    s.addText(g.label, { x:5.3, y:1.28+i*0.74, w:4.3, h:0.26, fontSize:12, bold:true, color:C.dark, fontFace:"Calibri", margin:0 });
    s.addText(g.desc,  { x:5.3, y:1.54+i*0.74, w:4.3, h:0.22, fontSize:10.5, color:C.gray, fontFace:"Calibri", margin:0 });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 4 — LITERATURE REVIEW
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "Literature Review", 4); ftr(s, 4);

  const refs = [
    { num:"[1]",    who:"WHO (2023)",         what:"Glare from headlights is a proven road safety risk" },
    { num:"[4]",    who:"Redmon et al. (2016)",what:"YOLO — a method to detect objects in video in real time" },
    { num:"[5]",    who:"Jocher et al. (2023)",what:"YOLOv8 — faster and more accurate version of YOLO" },
    { num:"[6]",    who:"Hamm et al. (2012)",  what:"How to use cameras to locate vehicle headlights" },
    { num:"[7]",    who:"Bucher et al. (2003)",what:"Image processing for smart vehicle behavior" },
    { num:"[8–10]", who:"Maier / Bradski / Peterson", what:"ESP32, OpenCV and CRC error checking — the tools used" },
  ];

  refs.forEach((r, i) => {
    const col = Math.floor(i / 3);
    const row = i % 3;
    const x = 0.25 + col * 4.9;
    const y = 0.72 + row * 1.32;
    box(s, x, y, 4.65, 1.18);
    s.addShape(pres.shapes.RECTANGLE, { x, y, w:0.62, h:1.18, fill:{color:C.blue}, line:{color:C.blue} });
    s.addText(r.num, { x, y, w:0.62, h:1.18, fontSize:10, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0, wrap:true });
    s.addText(r.who,  { x:x+0.72, y:y+0.1,  w:3.8, h:0.3,  fontSize:11, bold:true, color:C.dark, fontFace:"Calibri", margin:0 });
    s.addText(r.what, { x:x+0.72, y:y+0.44, w:3.8, h:0.62, fontSize:10.5, color:C.gray, fontFace:"Calibri", margin:0 });
  });

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:4.7, w:9.5, h:0.4, fill:{color:C.darkBg}, line:{color:C.darkBg} });
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:4.7, w:0.06, h:0.4, fill:{color:C.cyan}, line:{color:C.cyan} });
  s.addText("What makes this project original:  No paid libraries used — runs on standard hardware — combines two detection methods", {
    x:0.4, y:4.7, w:9.1, h:0.4, fontSize:10.5, color:C.white, fontFace:"Calibri", valign:"middle", margin:0
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 5 — HOW THE SYSTEM WORKS
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "How the System Works", 5); ftr(s, 5);

  s.addText("The system has two parts. Here is everything that happens from video to LED:", {
    x:0.3, y:0.62, w:9.4, h:0.26, fontSize:11, color:C.gray, fontFace:"Calibri", margin:0
  });

  // SOFTWARE box — 5 steps
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.92, w:5.3, h:2.3, fill:{color:"EBF5FF"}, line:{color:"A3C6E8", width:1.5} });
  s.addText("SOFTWARE  (Python — runs on a laptop)", { x:0.25, y:0.92, w:5.3, h:0.36, fontSize:11, bold:true, color:C.blue, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const swSteps = [
    "1. Takes in the video feed frame by frame",
    "2. AI model (YOLO) scans each frame and draws boxes around vehicles",
    "3. A second backup detector checks for bright headlight spots",
    "4. Calculates which of the 12 LEDs should be dimmed",
    "5. Packs brightness values into a 16-byte message and sends it via USB",
  ];
  swSteps.forEach((t, i) => {
    s.addText(t, { x:0.4, y:1.33+i*0.37, w:5.05, h:0.35, fontSize:10.5, color:C.dark, fontFace:"Calibri", margin:0 });
  });

  // Arrow
  s.addText("▼  USB cable (serial port — 115200 baud)  ▼", { x:0.6, y:3.3, w:4.6, h:0.28, fontSize:10, color:C.cyan, bold:true, fontFace:"Calibri", align:"center", margin:0 });

  // HARDWARE box — 4 steps
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:3.62, w:5.3, h:1.62, fill:{color:"E8F5E9"}, line:{color:"81C784", width:1.5} });
  s.addText("HARDWARE  (custom-built ESP32 + LED module)", { x:0.25, y:3.62, w:5.3, h:0.36, fontSize:11, bold:true, color:C.green, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const hwSteps = [
    "6. ESP32 receives the message and checks it for errors (CRC8)",
    "7. Sets each LED to the correct brightness independently (PWM)",
    "8. Safety rule: if no message for 0.2 sec → all 12 LEDs go full ON",
    "9. The module was 3D modeled in Autodesk Fusion 360, built with 12 LEDs + driver circuits",
  ];
  hwSteps.forEach((t, i) => {
    s.addText(t, { x:0.4, y:4.03+i*0.3, w:5.05, h:0.28, fontSize:10.5, color:C.dark, fontFace:"Calibri", margin:0 });
  });

  // Right — images
  s.addImage({ path:BASE+"foto2.png", x:5.75, y:0.92, w:3.95, h:2.32 });
  s.addImage({ path:BASE+"foto3.png", x:5.75, y:3.35, w:3.95, h:1.9 });
  s.addText("LED headlight module — top and front views", { x:5.75, y:5.27, w:3.95, h:0.2, fontSize:7.5, color:C.gray, italic:true, fontFace:"Calibri", align:"center", margin:0 });
}

// ══════════════════════════════════════════════════════
// SLIDE 6 — HARDWARE
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "Hardware", 6); ftr(s, 6);

  const parts = [
    { icon:"", title:"ESP32 Microcontroller", lines:["The brain of the hardware side", "Controls all 12 LEDs independently", "Communicates with the laptop via USB"] },
    { icon:"", title:"12 Power LEDs",          lines:["Each LED can be dimmed separately", "5° narrow beam — simulates a real headlight", "Brightness controlled by PWM signal"] },
    { icon:"", title:"Driver Circuits",         lines:["Each LED needs more current than ESP32 can give", "Small transistor circuits handle the power", "One driver per LED — fully independent"] },
  ];

  parts.forEach((p, i) => {
    const y = 0.72 + i * 1.58;
    box(s, 0.25, y, 5.5, 1.44);
    s.addText(p.title, { x:0.38, y:y+0.1, w:5.2, h:0.36, fontSize:13, bold:true, color:C.blue, fontFace:"Calibri", margin:0 });
    p.lines.forEach((l, j) => {
      s.addText("• "+l, { x:0.48, y:y+0.5+j*0.3, w:5.1, h:0.28, fontSize:11, color:C.dark, fontFace:"Calibri", margin:0 });
    });
  });

  // Right — GPIO table (simplified)
  box(s, 5.95, 0.72, 3.8, 4.55);
  s.addShape(pres.shapes.RECTANGLE, { x:5.95, y:0.72, w:3.8, h:0.38, fill:{color:C.darkBg}, line:{color:C.darkBg} });
  s.addText("LED → GPIO Pin Map", { x:5.95, y:0.72, w:3.8, h:0.38, fontSize:11, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const rows = [
    ["LED 0","GPIO 19","LED 6","GPIO 17"],
    ["LED 1","GPIO 32","LED 7","GPIO 25"],
    ["LED 2","GPIO 21","LED 8","GPIO 23"],
    ["LED 3","GPIO 18","LED 9","GPIO 16"],
    ["LED 4","GPIO 33","LED 10","GPIO 26"],
    ["LED 5","GPIO 13","LED 11","GPIO 27"],
  ];
  rows.forEach((r, i) => {
    const y = 1.15 + i * 0.55;
    const bg = i%2===0 ? "F7FAFF" : C.white;
    [[6.05,6.6],[7.55,8.1]].forEach(([xa,xb], ci) => {
      s.addShape(pres.shapes.RECTANGLE, { x:xa, y, w:0.5, h:0.5, fill:{color:bg}, line:{color:"DDE3EE"} });
      s.addText(r[ci*2], { x:xa, y, w:0.5, h:0.5, fontSize:9.5, color:C.dark, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
      s.addShape(pres.shapes.RECTANGLE, { x:xb, y, w:0.85, h:0.5, fill:{color:bg}, line:{color:"DDE3EE"} });
      s.addText(r[ci*2+1], { x:xb, y, w:0.85, h:0.5, fontSize:9.5, bold:true, color:C.blue, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 7 — HARDWARE DEMO (VIDEO)
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };
  hdr(s, "Hardware Demo", 7); ftr(s, 7);

  s.addText("Autodesk Fusion 360 — LED Headlight Module 3D Model", {
    x:0.3, y:0.62, w:9.4, h:0.26,
    fontSize:11, color:C.ice, fontFace:"Calibri", margin:0
  });

  s.addMedia({
    type: "video",
    path: BASE + "model far v11.avi",
    x: 0.5, y: 0.95, w: 9.0, h: 4.2
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 8 — SOFTWARE
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "Software", 8); ftr(s, 8);

  // Two detection methods
  s.addText("The software uses two methods to detect vehicles — they work together:", {
    x:0.3, y:0.65, w:9.4, h:0.3, fontSize:12, color:C.gray, fontFace:"Calibri", margin:0
  });

  box(s, 0.25, 1.05, 4.55, 2.7);
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:1.05, w:4.55, h:0.4, fill:{color:C.blue}, line:{color:C.blue} });
  s.addText("Method 1 — AI Detection (YOLO)", { x:0.25, y:1.05, w:4.55, h:0.4, fontSize:12, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
  s.addText([
    {text:"• What it does: ", options:{bold:true, color:C.dark}},
    {text:"Finds cars in the video frame using a neural network model\n", options:{color:C.dark}},
    {text:"• Model used: ", options:{bold:true, color:C.dark}},
    {text:"YOLOv8n — small and fast\n", options:{color:C.dark}},
    {text:"• Speed: ", options:{bold:true, color:C.dark}},
    {text:"~30 FPS with a GPU\n", options:{color:C.dark}},
    {text:"• When used: ", options:{bold:true, color:C.dark}},
    {text:"Main method — used whenever it detects something", options:{color:C.dark}},
  ], { x:0.38, y:1.52, w:4.28, h:2.1, fontSize:11, fontFace:"Calibri", margin:0 });

  box(s, 5.2, 1.05, 4.55, 2.7);
  s.addShape(pres.shapes.RECTANGLE, { x:5.2, y:1.05, w:4.55, h:0.4, fill:{color:C.cyan}, line:{color:C.cyan} });
  s.addText("Method 2 — Headlight Detector", { x:5.2, y:1.05, w:4.55, h:0.4, fontSize:12, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
  s.addText([
    {text:"• What it does: ", options:{bold:true, color:C.dark}},
    {text:"Looks for bright spots (headlights) in the image\n", options:{color:C.dark}},
    {text:"• How: ", options:{bold:true, color:C.dark}},
    {text:"Checks brightness and color in each area\n", options:{color:C.dark}},
    {text:"• Speed: ", options:{bold:true, color:C.dark}},
    {text:"Works even without a GPU\n", options:{color:C.dark}},
    {text:"• When used: ", options:{bold:true, color:C.dark}},
    {text:"Backup method — when YOLO misses something", options:{color:C.dark}},
  ], { x:5.33, y:1.52, w:4.28, h:2.1, fontSize:11, fontFace:"Calibri", margin:0 });

  // Flicker prevention
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:3.95, w:9.5, h:1.3, fill:{color:"EBF5FF"}, line:{color:"A3C6E8"} });
  s.addText("Flicker Prevention", { x:0.4, y:4.0, w:3.0, h:0.32, fontSize:12, bold:true, color:C.blue, fontFace:"Calibri", margin:0 });
  s.addText(
    "If a vehicle disappears for a split second, the LEDs don't immediately turn back on — "+
    "they wait 8 frames (~270ms). This prevents the headlight from flickering on and off rapidly.",
    { x:0.4, y:4.35, w:9.1, h:0.8, fontSize:11, color:C.dark, fontFace:"Calibri", margin:0 }
  );
}

// ══════════════════════════════════════════════════════
// SLIDE 9 — RESULTS
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "Results", 9); ftr(s, 9);

  // Hardware tests
  s.addText("Hardware Tests", { x:0.25, y:0.65, w:4.7, h:0.3, fontSize:13, bold:true, color:C.dark, fontFace:"Calibri", margin:0 });

  const hwTests = [
    "Serial communication works correctly",
    "All 12 LEDs respond to commands",
    "LED mapping is accurate",
    "PWM brightness control works",
    "Neighbor LED dimming works",
    "All 12 LEDs individually tested",
  ];
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.98, w:4.7, h:0.36, fill:{color:C.darkBg}, line:{color:C.darkBg} });
  s.addText("Test", { x:0.35, y:0.98, w:3.0, h:0.36, fontSize:10, bold:true, color:C.white, fontFace:"Calibri", valign:"middle", margin:0 });
  s.addText("Result", { x:3.4, y:0.98, w:1.45, h:0.36, fontSize:10, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
  hwTests.forEach((name, i) => {
    const y = 1.38 + i * 0.52;
    s.addShape(pres.shapes.RECTANGLE, { x:0.25, y, w:4.7, h:0.5, fill:{color:i%2===0?"F7FAFF":C.white}, line:{color:"E0E7F0"} });
    s.addText(name, { x:0.35, y, w:3.0, h:0.5, fontSize:10, color:C.dark, fontFace:"Calibri", valign:"middle", margin:0 });
    s.addShape(pres.shapes.RECTANGLE, { x:3.4, y:y+0.1, w:1.45, h:0.3, fill:{color:"E8F5E9"}, line:{color:"A5D6A7"} });
    s.addText("✓  PASS", { x:3.4, y:y+0.1, w:1.45, h:0.3, fontSize:9.5, bold:true, color:C.green, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
  });

  // Software results
  s.addText("Software Performance", { x:5.2, y:0.65, w:4.55, h:0.3, fontSize:13, bold:true, color:C.dark, fontFace:"Calibri", margin:0 });

  const swPerf = [
    { label:"Speed — with GPU",           val:"28–32 FPS", clr:C.blue },
    { label:"Nearby car detection rate",  val:"~95%",      clr:C.green },
    { label:"Distant car detection rate", val:"~70%",      clr:"F57C00" },
    { label:"Headlight detection (night)",val:"~80%",      clr:C.cyan },
    { label:"Total system delay",         val:"< 35 ms",   clr:C.blue },
  ];
  swPerf.forEach((p, i) => {
    const y = 0.98 + i * 0.69;
    box(s, 5.2, y, 4.55, 0.62);
    s.addShape(pres.shapes.RECTANGLE, { x:5.2, y, w:0.07, h:0.62, fill:{color:p.clr}, line:{color:p.clr} });
    s.addText(p.label, { x:5.36, y:y+0.1, w:3.0, h:0.42, fontSize:11, color:C.dark, fontFace:"Calibri", margin:0 });
    s.addText(p.val,   { x:8.42, y:y+0.04, w:1.25, h:0.54, fontSize:15, bold:true, color:p.clr, fontFace:"Calibri", align:"right", valign:"middle", margin:0 });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 10 — WORK PACKAGE SUCCESS
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "Work Package Success Rate", 10); ftr(s, 10);

  s.addText("Every planned task was completed successfully:", {
    x:0.25, y:0.65, w:9.5, h:0.28, fontSize:12, color:C.gray, fontFace:"Calibri", margin:0
  });

  const pkgs = [
    { name:"Hardware Design & Assembly",  pct:100 },
    { name:"ESP32 Firmware Development",   pct:100 },
    { name:"Python Host Application",      pct:100 },
    { name:"AI (YOLO) Integration",        pct:100 },
    { name:"Headlight Detector",           pct:90  },
    { name:"System Testing & Verification",pct:85  },
    { name:"Reporting & Documentation",    pct:100 },
  ];

  pkgs.forEach((p, i) => {
    const y = 0.93 + i * 0.54;
    const clr = p.pct === 100 ? C.green : C.cyan;
    s.addText(p.name, { x:0.25, y, w:4.0, h:0.5, fontSize:11, color:C.dark, fontFace:"Calibri", valign:"middle", margin:0 });
    s.addShape(pres.shapes.RECTANGLE, { x:4.35, y:y+0.12, w:4.5, h:0.26, fill:{color:"E0E7F0"}, line:{color:"D0D9EC"} });
    s.addShape(pres.shapes.RECTANGLE, { x:4.35, y:y+0.12, w:4.5*p.pct/100, h:0.26, fill:{color:clr}, line:{color:clr} });
    s.addText(p.pct+"%", { x:8.9, y, w:0.85, h:0.5, fontSize:13, bold:true, color:clr, fontFace:"Calibri", align:"right", valign:"middle", margin:0 });
  });

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:4.88, w:9.5, h:0.28, fill:{color:"E8F5E9"}, line:{color:"A5D6A7"} });
  s.addText("Overall Success Rate:  96.4%  —  All core requirements met", {
    x:0.35, y:4.88, w:9.2, h:0.28, fontSize:11, bold:true, color:C.green, fontFace:"Calibri", valign:"middle", margin:0
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 11 — CONCLUSION & FUTURE WORK
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  hdr(s, "Conclusion & Future Work", 11); ftr(s, 11);

  box(s, 0.25, 0.65, 4.65, 4.62);
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.65, w:4.65, h:0.4, fill:{color:C.green}, line:{color:C.green} });
  s.addText("What Was Achieved", { x:0.25, y:0.65, w:4.65, h:0.4, fontSize:12, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const done = [
    "A fully working adaptive LED headlight system",
    "Vehicles detected in real time using AI",
    "12 LEDs dimmed independently and accurately",
    "Safe communication — errors detected automatically",
    "Fail-safe: headlight never goes completely dark",
    "Flicker prevention keeps operation smooth",
    "All done with low cost, open-source tools",
  ];
  done.forEach((a, i) => {
    s.addShape(pres.shapes.OVAL, { x:0.38, y:1.14+i*0.52, w:0.15, h:0.15, fill:{color:C.green}, line:{color:C.green} });
    s.addText(a, { x:0.62, y:1.11+i*0.52, w:4.16, h:0.42, fontSize:10.5, color:C.dark, fontFace:"Calibri", margin:0 });
  });

  box(s, 5.1, 0.65, 4.65, 4.62);
  s.addShape(pres.shapes.RECTANGLE, { x:5.1, y:0.65, w:4.65, h:0.4, fill:{color:C.cyan}, line:{color:C.cyan} });
  s.addText("Future Improvements", { x:5.1, y:0.65, w:4.65, h:0.4, fontSize:12, bold:true, color:C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const future = [
    { t:"Better night detection",   d:"Train YOLO specifically on night-time vehicle images" },
    { t:"Gradual dimming",           d:"Smooth brightness transitions instead of binary on/off" },
    { t:"Smarter prediction",       d:"Pre-dim LEDs based on vehicle speed & direction" },
    { t:"More LED segments",        d:"Finer zones = smoother, more precise dimming" },
    { t:"Run on a car",             d:"Deploy on Raspberry Pi / Jetson Nano in a real vehicle" },
  ];
  future.forEach((f, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x:5.2, y:1.14+i*0.8, w:0.06, h:0.6, fill:{color:C.cyan}, line:{color:C.cyan} });
    s.addText(f.t, { x:5.35, y:1.14+i*0.8, w:4.25, h:0.3, fontSize:11.5, bold:true, color:C.dark, fontFace:"Calibri", margin:0 });
    s.addText(f.d, { x:5.35, y:1.44+i*0.8, w:4.25, h:0.3, fontSize:10.5, color:C.gray, fontFace:"Calibri", margin:0 });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 12 — THANK YOU
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:0.06, fill:{color:C.cyan}, line:{color:C.cyan} });
  s.addShape(pres.shapes.RECTANGLE, { x:5.15, y:0.06, w:0.04, h:5.56, fill:{color:"1E3A5F"}, line:{color:"1E3A5F"} });

  s.addImage({ path:BASE+"foto1.png", x:0.4, y:0.5, w:4.5, h:2.1 });
  s.addImage({ path:BASE+"foto4.png", x:0.4, y:2.8, w:4.5, h:2.0 });
  s.addText("12-Segment LED Headlight Module", { x:0.4, y:4.88, w:4.5, h:0.22, fontSize:8, color:"4A6A8A", fontFace:"Calibri", align:"center", italic:true, margin:0 });

  s.addText("Thank You", { x:5.3, y:1.1, w:4.4, h:0.9, fontSize:40, bold:true, color:C.white, fontFace:"Calibri", align:"center", margin:0 });
  s.addShape(pres.shapes.LINE, { x:5.5, y:2.15, w:4.0, h:0, line:{color:C.cyan, width:2} });
  s.addText("Questions?", { x:5.3, y:2.3, w:4.4, h:0.5, fontSize:24, color:C.cyan, fontFace:"Calibri", align:"center", italic:true, margin:0 });

  s.addText("Vehbi Ozan GÜZEL  —  220504032", { x:5.3, y:3.2, w:4.4, h:0.35, fontSize:13, bold:true, color:C.white, fontFace:"Calibri", align:"center", margin:0 });
  s.addText("Dr. Adem ÖZYAVAŞ (Advisor)", { x:5.3, y:3.56, w:4.4, h:0.3, fontSize:11, color:C.ice, fontFace:"Calibri", align:"center", margin:0 });
  s.addText("Software Engineering  •  June 2026", { x:5.3, y:3.88, w:4.4, h:0.3, fontSize:10, color:"4A6A8A", fontFace:"Calibri", align:"center", margin:0 });

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:5.42, w:10, h:0.2, fill:{color:C.bar}, line:{color:C.bar} });
  s.addText("Istanbul Atlas University  •  Faculty of Engineering & Natural Sciences  •  2025–2026", { x:0.2, y:5.43, w:9.6, h:0.18, fontSize:7, color:"4A6080", fontFace:"Calibri", align:"center", margin:0 });
}

// SAVE
pres.writeFile({ fileName: BASE + "MatrixHeadlight_Presentation_EN_v2.pptx" })
  .then(() => console.log("✅  MatrixHeadlight_Presentation_EN_v2.pptx saved!"))
  .catch(e => console.error("ERROR:", e));
