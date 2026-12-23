// Slide bảo vệ phần Thuỳ Anh (BG-19). Số lấy từ data.json (sinh bởi make_data.py).
// Chạy: node make_slides.js  (trong thư mục bao_ve/) → slides.pptx
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");

const APPLY_THEME = process.env.APPLY_THEME; // đường dẫn tới apply_theme.js của skill pptx (tuỳ chọn)
const D = JSON.parse(fs.readFileSync(path.join(__dirname, "data.json"), "utf8"));
// Lời nói của từng slide: các dòng "> ..." dưới mỗi mục "## Slide N" trong loi_noi.md
const LOI = fs.readFileSync(path.join(__dirname, "loi_noi.md"), "utf8");
const notes = (n) => {
  const part = LOI.split(/^## /m).find((p) => p.startsWith(`Slide ${n} `));
  if (!part) throw new Error(`loi_noi.md thiếu mục Slide ${n}`);
  return part.split("\n").filter((l) => l.startsWith("> ")).map((l) => l.slice(2)).join("\n");
};
const pct = (k, n) => (100 * k / n).toFixed(1).replace(".", ",") + "%";

const THEME = {
  name: "WS3 bao ve",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B2333", lt1: "FFFFFF", dk2: "2B3A55", lt2: "F2F4F7",
    accent1: "9AA3B2", // chép lại ví dụ (xám)
    accent2: "E89B2C", // không kiểm được (hổ phách)
    accent3: "15937F", // ca biên mới (xanh ngọc)
    accent4: "C0392B", // trái đề (đỏ)
    accent5: "2B3A55", // nhánh A
    accent6: "15937F", // nhánh A+
    hlink: "2B3A55", folHlink: "2B3A55",
  },
};
const HEX = THEME.colors;

async function icon(Comp, color) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = "Đặc tả UT của công cụ BA tạo sinh và nhánh A+";
  pres.author = "Đinh Thuỳ Anh";
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "NOI_DUNG",
    background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.55, w: 9.0, h: 0.6,
        fontFace: THEME.headFontFace, fontSize: 24, bold: true, color: C.text2, valign: "middle", margin: 0 }, text: "" } },
      { text: { text: "Nhóm M3 · đề tài 1TT · phần Thuỳ Anh · RQ4a: đặc tả UT có làm test bắt lỗi tốt hơn không",
        options: { x: 0.5, y: 5.2, w: 7.5, h: 0.3, fontSize: 10, color: C.accent1, margin: 0 } } },
    ],
    slideNumber: { x: 9.1, y: 5.2, w: 0.4, h: 0.3, fontSize: 10, color: C.accent1, align: "right" },
  });
  pres.addSection({ title: "Phần Thuỳ Anh" });

  const tag = (s, text) => s.addText(text, { x: 0.5, y: 0.22, w: 9.0, h: 0.3, fontSize: 12, bold: true,
    color: C.accent3, margin: 0, isTextBox: true, objectName: "Câu hỏi" });
  const nghiaLa = (s, text, y, nhan = "Nghĩa là: ") => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y, w: 9.0, h: 0.5, rectRadius: 0.06,
      fill: { color: C.background2 }, line: { color: C.background2, width: 0 }, objectName: "nen_nghia_la" });
    s.addText([{ text: nhan, options: { bold: true } }, { text }],
      { x: 0.7, y, w: 8.6, h: 0.5, fontSize: 14, color: C.text1, margin: 0, valign: "middle", isTextBox: true, objectName: "Nghĩa là" });
  };
  const ghiChu = (s, text, y = 4.85) => s.addText(text, { x: 0.5, y, w: 9.0, h: 0.3, fontSize: 10, italic: true,
    color: C.text2, margin: 0, isTextBox: true, objectName: "Ghi chú" });
  const L = D.labels, N = D.n_cases;

  // ---------- Slide 1: câu 1, đặc tả UT thêm được gì ----------
  {
    const s = pres.addSlide({ masterName: "NOI_DUNG", sectionTitle: "Phần Thuỳ Anh" });
    tag(s, "RQ4a · Câu 1/2 · Đặc tả UT thêm được gì so với kịch bản agent đã có?");
    s.addText(`${pct(L.lap_examples, N)} số ca UT chỉ lặp lại kịch bản`, { placeholder: "title" });
    s.addText(`Em xếp ${N} ca UT công cụ BA tạo sinh viết (18 feature, 2 dự án) theo câu hỏi: ca này thêm được gì so với kịch bản?`,
      { x: 0.5, y: 1.3, w: 9.0, h: 0.35, fontSize: 13, color: C.text1, margin: 0, isTextBox: true, objectName: "Text 1" });
    const rows = [
      ["Lặp lại kịch bản", "chỉ viết lại một dòng Examples đã có", L.lap_examples, HEX.accent1],
      ["Không kiểm được", `${D.lech_doi_tuong} ca kiểm nội dung trả về, kịch bản lại kiểm URL`, L.khong_kiem_duoc, HEX.accent2],
      ["Thêm điều mới", "chỉ có ca biên, không có ca lỗi nào", L.ca_bien, HEX.accent3],
    ];
    rows.forEach(([head, sub, n, col], i) => {
      const y = 1.85 + i * 0.75;
      s.addText(head, { x: 0.5, y, w: 3.4, h: 0.32, fontSize: 15, bold: true, color: C.text1, margin: 0, isTextBox: true });
      s.addText(sub, { x: 0.5, y: y + 0.32, w: 3.4, h: 0.28, fontSize: 11, color: C.text2, margin: 0, isTextBox: true });
      const w = Math.max(0.06, 3.9 * n / L.lap_examples);
      s.addShape(pres.shapes.RECTANGLE, { x: 4.0, y: y + 0.08, w, h: 0.45, fill: { color: col }, line: { color: col, width: 0 }, objectName: `cot_${i + 1}` });
      s.addText(`${n} ca · ${pct(n, N)}`, { x: 4.0 + w + 0.12, y: y + 0.08, w: 1.6, h: 0.45, fontSize: 15, bold: true,
        color: C.text1, margin: 0, valign: "middle", isTextBox: true });
    });
    nghiaLa(s, `ngoài kịch bản, đặc tả UT chỉ thêm ${L.ca_bien} ca biên; ${pct(L.khong_kiem_duoc, N)} số ca không kiểm được.`, 4.2);
    ghiChu(s, `Còn ${L.mau_thuan} ca trái kịch bản. Nhãn: AI đề xuất, Thuỳ Anh duyệt; mã hoá lại tay ${D.agree.split("/")[1]} ca: trùng ${D.agree}, κ = ${D.kappa} (vừa phải); ${D.lech_truoc} ca lệch, ${D.lech_sau} sau thống nhất.`);
    s.addNotes(notes(1));
  }

  // ---------- Slide 2: câu 2, A so với A+ ----------
  {
    const s = pres.addSlide({ masterName: "NOI_DUNG", sectionTitle: "Phần Thuỳ Anh" });
    tag(s, "RQ4a · Câu 2/2 · Đưa đặc tả UT cho agent thì test có bắt lỗi tốt hơn không?");
    s.addText("Chưa phát hiện khác biệt giữa A+ và A", { placeholder: "title" });
    const avg = (x) => (100 * x / D.n_inst).toFixed(1).replace(".", ",") + "%";
    const boxes = [
      ["A · agent chỉ có kịch bản", avg(D.kc_avg_A), `Pass ${avg(D.pass_avg_A)}`, HEX.accent5],
      ["A+ · kịch bản + các ca UT", avg(D.kc_avg_P), `Pass ${avg(D.pass_avg_P)}`, HEX.accent6],
    ];
    boxes.forEach(([head, big, sub, col], i) => {
      const x = 0.5 + i * 4.65;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.35, w: 4.35, h: 1.45, rectRadius: 0.08,
        fill: { color: C.background2 }, line: { color: C.background2, width: 0 }, objectName: `hop_${i + 1}` });
      s.addText(head, { x: x + 0.3, y: 1.45, w: 3.8, h: 0.35, fontSize: 15, bold: true, color: col, margin: 0, isTextBox: true, objectName: `Text ${2 + 3 * i}` });
      s.addText(big, { x: x + 0.3, y: 1.8, w: 2.2, h: 0.75, fontSize: 36, bold: true, color: C.text2, margin: 0, valign: "middle", isTextBox: true, objectName: `Text ${3 + 3 * i}` });
      s.addText(sub, { x: x + 2.5, y: 1.8, w: 1.6, h: 0.75, fontSize: 14, color: C.text1, margin: 0, valign: "middle", isTextBox: true });
    });
    s.addText(`46,7% là KillComplete: tỷ lệ instance có test bắt hết lỗi cài thử, trung bình 2 lượt trên ${D.n_inst} instance.`,
      { x: 0.5, y: 2.9, w: 9.0, h: 0.3, fontSize: 12, color: C.text2, margin: 0, isTextBox: true });
    s.addText("Vì sao nói “chưa phát hiện”, không nói “bằng nhau”?",
      { x: 0.5, y: 3.25, w: 9.0, h: 0.3, fontSize: 14, bold: true, color: C.text1, margin: 0, isTextBox: true });
    s.addText(`A+ hơn A 3 instance ở lượt 1, kém A 3 instance ở lượt 2. Chỉ chạy lại cùng một nhánh đã đổi ${D.flip_A} (A) và ${D.flip_P} (A+) instance, nên chênh lệch còn nằm trong mức dao động. Với ${D.n_inst} instance, chỉ phát hiện được chênh lệch từ ${String(D.nguong_diem).replace(".", ",")} điểm (${D.nguong_k} instance cùng chiều) trở lên.`,
      { x: 0.5, y: 3.55, w: 9.0, h: 0.7, fontSize: 13, color: C.text1, margin: 0, valign: "top", isTextBox: true, objectName: "Text 9" });
    nghiaLa(s, "chưa phát hiện tác dụng của đặc tả UT; điều này không có nghĩa là đặc tả UT không giúp gì.", 4.32);
    ghiChu(s, `Mô tả, không kiểm định; cách so với mức dao động chọn sau khi xem số. A và A+ chạy khác máy, khác ngày; ${D.quota_inst}/${D.n_inst} instance của A+ lượt 2 sinh lại vì hết hạn mức.`);
    s.addNotes(notes(2));
  }

  // ---------- Slide 3: luật UTQ-01 ----------
  {
    const s = pres.addSlide({ masterName: "NOI_DUNG", sectionTitle: "Phần Thuỳ Anh" });
    const u4 = D.utq01_415, u5 = D.utq01_50, u9 = D.utq01_109;
    tag(s, "RQ4a · Ca UT kiểm sai đối tượng có tự phát hiện được không?");
    s.addText("Luật UTQ-01 bắt được kiểu kiểm sai đường dẫn URL", { placeholder: "title" });
    s.addText("Cách làm: ca UT không có từ nào chung với bước Then (điều kịch bản yêu cầu kiểm) thì bị báo. Chỉ gợi ý.",
      { x: 0.5, y: 1.3, w: 9.0, h: 0.5, fontSize: 13, color: C.text1, margin: 0, valign: "top", isTextBox: true });
    const H = (x) => ({ text: x, options: { bold: true, color: "FFFFFF", fill: { color: HEX.dk2 } } });
    const rows = [
      [H("Đo trên"), H("Kết quả"), H("Ý nghĩa")],
      [`${N} ca đã gán nhãn`, `bắt ${u4.bat}/${u4.kkd} ca không kiểm được; báo ${u4.bao} ca, đúng ${u4.bat}`, "luật đặt ra sau khi xem nhãn, nên là mức tốt nhất"],
      [`${u5.n} ca mới, 7 feature khác`, `báo ${u5.bao} ca, và là báo nhầm`, "không có ca kiểm sai để bắt, nên chưa đo được"],
      [`${u9.kkd} ca sinh lại, 2 feature kiểm URL`, `bắt ${u9.bat}/${u9.kkd}; chưa đo được báo nhầm vì cả ${u9.kkd} ca không kiểm được`, "vẫn bắt được khi công cụ sinh lại đặc tả"],
    ];
    s.addTable(rows, { x: 0.5, y: 1.9, w: 9.0, colW: [2.6, 3.4, 3.0], rowH: [0.4, 0.55, 0.55, 0.55],
      fontSize: 12, color: HEX.dk1, fontFace: THEME.bodyFontFace, valign: "middle", margin: [0.04, 0.1, 0.04, 0.1],
      border: { type: "solid", pt: 0.75, color: "D5DAE1" }, objectName: "bang_utq01" });
    nghiaLa(s, "luật dùng được để gợi ý; chưa biết có tốt trên feature khác không.", 4.2);
    ghiChu(s, "Nhãn chốt trước khi chạy luật. Hai lần đo sau dùng bản luật nhóm viết lại.");
    s.addNotes(notes(3));
  }

  // ---------- Slide 4: trả lời, công cụ cần gì ----------
  {
    const s = pres.addSlide({ masterName: "NOI_DUNG", sectionTitle: "Phần Thuỳ Anh" });
    tag(s, "RQ4a · Trả lời: đặc tả UT có làm test bắt lỗi tốt hơn không?");
    s.addText("Chưa phát hiện đặc tả UT giúp test bắt lỗi tốt hơn", { placeholder: "title" });
    s.addText("Để đặc tả UT có ích, công cụ cần ba việc:", { x: 0.5, y: 1.3, w: 9.0, h: 0.35, fontSize: 15, bold: true, color: C.text2, margin: 0, isTextBox: true });
    const items = [
      ["Viết ca biên và ca lỗi mới, thay vì lặp lại Examples", `Hiện chỉ ${L.ca_bien}/${N} ca biên mới, ${L.ca_loi} ca lỗi mới.`],
      ["Kiểm đúng đối tượng mà kịch bản yêu cầu", `${D.lech_doi_tuong} ca kiểm nội dung trả về, trong khi kịch bản kiểm đường dẫn URL.`],
      ["Kiểm tra ca UT trước khi dùng", "Ví dụ: luật UTQ-01 vừa trình bày, và bộ kiểm chứng ở phần tiếp theo."],
    ];
    items.forEach(([head, body], i) => {
      const y = 1.75 + i * 0.75;
      s.addShape(pres.shapes.OVAL, { x: 0.55, y: y + 0.08, w: 0.5, h: 0.5, fill: { color: HEX.accent3 }, line: { color: HEX.accent3, width: 0 }, objectName: `so_${i + 1}` });
      s.addText(String(i + 1), { x: 0.55, y: y + 0.08, w: 0.5, h: 0.5, fontSize: 18, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
      s.addText(head, { x: 1.3, y, w: 8.2, h: 0.35, fontSize: 16, bold: true, color: C.text1, margin: 0, isTextBox: true, objectName: `Text ${2 + 3 * i}` });
      s.addText(body, { x: 1.3, y: y + 0.36, w: 8.2, h: 0.3, fontSize: 13, color: C.text2, margin: 0, isTextBox: true, objectName: `Text ${3 + 3 * i}` });
    });
    nghiaLa(s, "RQ4b, thêm kiểm và sửa thì test có tốt hơn không, chính là việc 3 (Việt trình bày).", 4.2, "Tiếp theo: ");
    ghiChu(s, "Phạm vi: 2 dự án mã nguồn mở (python-docx, algorand-sdk); đánh giá công cụ của bộ phận trên benchmark công khai.", 4.82);
    s.addNotes(notes(4));
  }

  const out = path.join(__dirname, "slides.pptx");
  await pres.writeFile({ fileName: out });
  if (APPLY_THEME) await require(APPLY_THEME).applyTheme(out, THEME);
  console.log("Đã ghi", out);
})();
