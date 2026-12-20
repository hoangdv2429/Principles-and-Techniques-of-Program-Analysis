// Slide bảo vệ phần Thuỳ Anh (BG-19). Số lấy từ data.json (sinh bởi make_data.py).
// Chạy: node make_slides.js  (trong thư mục bao_ve/) → slides.pptx
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const { FaPlusCircle, FaBullseye, FaShieldAlt } = require("react-icons/fa");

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
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9.0, h: 0.75,
        fontFace: THEME.headFontFace, fontSize: 26, bold: true, color: C.text2, valign: "middle", margin: 0 }, text: "" } },
      { text: { text: "Nhóm M3 · đề tài 1TT · phần Thuỳ Anh (RQ1 phần A+, RQ4 phần đặc tả UT)",
        options: { x: 0.5, y: 5.2, w: 7.5, h: 0.3, fontSize: 10, color: C.accent1, margin: 0 } } },
    ],
    slideNumber: { x: 9.1, y: 5.2, w: 0.4, h: 0.3, fontSize: 10, color: C.accent1, align: "right" },
  });
  pres.addSection({ title: "Phần Thuỳ Anh" });

  // ---------- Slide 1: 415 chấm ----------
  {
    const s = pres.addSlide({ masterName: "NOI_DUNG", sectionTitle: "Phần Thuỳ Anh" });
    s.addText(`${pct(D.labels.lap_examples, D.n_cases)} ca UT chỉ chép lại ví dụ có sẵn`, { placeholder: "title" });
    s.addText(`Mỗi ô là một ca UT công cụ BA tạo sinh viết (${D.n_cases} ca, 18 feature, 2 dự án)`,
      { x: 0.5, y: 1.1, w: 5.2, h: 0.3, fontSize: 12, color: C.text2, italic: true, margin: 0, isTextBox: true });
    const order = [["mau_thuan", C.accent4], ["ca_bien", C.accent3], ["khong_kiem_duoc", C.accent2], ["lap_examples", C.accent1]];
    const cells = [];
    for (const [k, col] of order) for (let i = 0; i < D.labels[k]; i++) cells.push(col);
    const cols = 30, sz = 0.145, gap = 0.03, x0 = 0.5, y0 = 1.55;
    cells.forEach((col, i) => {
      const r = Math.floor(i / cols), c = i % cols;
      s.addShape(pres.shapes.RECTANGLE, { x: x0 + c * (sz + gap), y: y0 + r * (sz + gap), w: sz, h: sz,
        fill: { color: col }, line: { color: col, width: 0 }, objectName: `o_${i + 1}` });
    });
    const legend = [
      [C.accent1, `${D.labels.lap_examples}`, pct(D.labels.lap_examples, D.n_cases), "chép lại ví dụ của kịch bản"],
      [C.accent2, `${D.labels.khong_kiem_duoc}`, pct(D.labels.khong_kiem_duoc, D.n_cases), `không kiểm được (${D.lech_doi_tuong} ca kiểm lệch đối tượng)`],
      [C.accent3, `${D.labels.ca_bien}`, pct(D.labels.ca_bien, D.n_cases), "ca biên thật sự mới"],
      [C.accent4, `${D.labels.mau_thuan}`, "", "ca trái với kịch bản"],
    ];
    legend.forEach(([col, num, p, label], i) => {
      const y = 1.45 + i * 0.78;
      s.addShape(pres.shapes.RECTANGLE, { x: 6.0, y: y + 0.12, w: 0.22, h: 0.22, fill: { color: col }, line: { color: col, width: 0 } });
      s.addText([{ text: num, options: { fontSize: 26, bold: true, color: C.text1 } },
                 { text: p ? `  ${p}` : "", options: { fontSize: 14, color: C.text2 } }],
        { x: 6.35, y: y - 0.05, w: 3.2, h: 0.45, margin: 0, isTextBox: true, valign: "middle" });
      s.addText(label, { x: 6.35, y: y + 0.38, w: 3.2, h: 0.3, fontSize: 12, color: C.text2, margin: 0, isTextBox: true });
    });
    s.addText(`0 ca lỗi mới · chấm lại tay 51 ca: trùng ${D.agree}, κ = ${D.kappa} (vừa phải); ${D.lech_truoc} ca lệch trước thống nhất, ${D.lech_sau} sau thống nhất`,
      { x: 0.5, y: 4.75, w: 9.0, h: 0.3, fontSize: 11, color: C.text2, margin: 0, isTextBox: true });
    s.addNotes(notes(1));
  }

  // ---------- Slide 2: A so với A+ ----------
  {
    const s = pres.addSlide({ masterName: "NOI_DUNG", sectionTitle: "Phần Thuỳ Anh" });
    s.addText("Chưa phát hiện A+ khác A vượt mức dao động", { placeholder: "title" });
    const v = (k) => +(100 * D.kc[k] / D.n_inst).toFixed(1);
    s.addChart(pres.charts.BAR, [
      { name: "A (chỉ kịch bản)", labels: ["Lượt 1", "Lượt 2"], values: [v("A1"), v("A2")] },
      { name: "A+ (thêm đặc tả UT)", labels: ["Lượt 1", "Lượt 2"], values: [v("P1"), v("P2")] },
    ], {
      x: 0.5, y: 1.15, w: 5.3, h: 3.5, barDir: "col", barGrouping: "clustered",
      chartColors: [HEX.accent5, HEX.accent6],
      showTitle: true, title: `Tỉ lệ test bắt hết lỗi cài thử (KillComplete, ${D.n_inst} instance)`,
      titleFontSize: 12, titleColor: HEX.dk2, titleFontFace: "+mn-lt",
      showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0", dataLabelFontSize: 11, dataLabelColor: HEX.dk1,
      dataLabelFontFace: "+mn-lt",
      valAxisMinVal: 0, valAxisMaxVal: 70, valAxisLabelFontSize: 10, valAxisLabelColor: HEX.dk2, valAxisLabelFontFace: "+mn-lt",
      catAxisLabelFontSize: 11, catAxisLabelColor: HEX.dk2, catAxisLabelFontFace: "+mn-lt",
      valGridLine: { color: "E3E6EB", size: 0.5 }, catGridLine: { style: "none" },
      showLegend: true, legendPos: "b", legendFontSize: 11, legendColor: HEX.dk2, legendFontFace: "+mn-lt",
      objectName: "kc_chart",
    });
    const avg = (x) => (100 * x / D.n_inst).toFixed(1).replace(".", ",") + "%";
    const cards = [
      [`${avg(D.kc_avg_A)} = ${avg(D.kc_avg_P)}`, `KC trung bình 2 lượt bằng nhau; Pass: A ${avg(D.pass_avg_A)}, A+ ${avg(D.pass_avg_P)}`],
      [`${D.flip_A} và ${D.flip_P}`, "số instance đổi kết quả khi chỉ chạy lại A, A+: chênh A+ so với A nằm trong mức này"],
      [`${D.aplus_fail_noi}/${D.aplus_fail}`, `lượt A+ trượt đã phân loại đều hỏng ở khâu nối (${D.aplus_fail_r2_chua_pl} lượt trượt ở lượt 2 chưa phân loại)`],
    ];
    cards.forEach(([big, small], i) => {
      const y = 1.2 + i * 1.2;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.1, y, w: 3.4, h: 1.05, rectRadius: 0.08,
        fill: { color: C.background2 }, line: { color: C.background2, width: 0 }, objectName: `card_${i + 1}` });
      s.addText(big, { x: 6.3, y: y + 0.08, w: 3.0, h: 0.45, fontSize: 22, bold: true, color: C.text2, margin: 0, isTextBox: true });
      s.addText(small, { x: 6.3, y: y + 0.52, w: 3.0, h: 0.48, fontSize: 11, color: C.text1, margin: 0, isTextBox: true, valign: "top" });
    });
    s.addText(`Mô tả, không kiểm định: A và A+ chạy khác máy, tài khoản, ngày; ${D.quota_inst}/${D.n_inst} instance của A+ lượt 2 bị chặn hạn mức rồi sinh lại.`,
      { x: 0.5, y: 4.8, w: 9.0, h: 0.3, fontSize: 10, italic: true, color: C.text2, margin: 0, isTextBox: true });
    s.addNotes(notes(2));
  }

  // ---------- Slide 3: công cụ cần gì ----------
  {
    const s = pres.addSlide({ masterName: "NOI_DUNG", sectionTitle: "Phần Thuỳ Anh" });
    s.addText("Để đặc tả UT có ích, công cụ cần làm thêm ba việc", { placeholder: "title" });
    const items = [
      [FaPlusCircle, HEX.accent3, "Viết ca biên, ca lỗi mới", `Chỉ ${D.labels.ca_bien}/${D.n_cases} ca biên mới, ${D.labels.ca_loi} ca lỗi mới; ${D.n_cases - D.labels.ca_bien} ca còn lại: ${D.labels.lap_examples} chép ví dụ, ${D.labels.khong_kiem_duoc} không kiểm được, ${D.labels.mau_thuan} trái kịch bản.`],
      [FaBullseye, HEX.accent2, "Kiểm đúng đối tượng", `${D.lech_doi_tuong} ca kiểm nội dung trả về trong khi kịch bản kiểm đường dẫn URL.`],
      [FaShieldAlt, HEX.dk2, "Kiểm tra trước khi dùng", "Cho test qua bộ kiểm chứng (chạy thử, chấm bằng mutant) trước khi tin."],
    ];
    for (let i = 0; i < items.length; i++) {
      const [Comp, col, head, body] = items[i];
      const x = 0.5 + i * 3.1;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.35, w: 2.8, h: 2.9, rectRadius: 0.1,
        fill: { color: C.background2 }, line: { color: C.background2, width: 0 }, objectName: `card_${i + 1}` });
      s.addImage({ data: await icon(Comp, col), x: x + 0.3, y: 1.6, w: 0.6, h: 0.6, altText: head });
      s.addText(head, { x: x + 0.3, y: 2.35, w: 2.3, h: 0.5, fontSize: 16, bold: true, color: C.text2, margin: 0, isTextBox: true });
      s.addText(body, { x: x + 0.3, y: 2.9, w: 2.3, h: 1.2, fontSize: 13, color: C.text1, margin: 0, isTextBox: true, valign: "top" });
    }
    s.addText("Phạm vi: 2 dự án mã nguồn mở (python-docx, algorand-sdk); đánh giá công cụ của bộ phận trên benchmark công khai.",
      { x: 0.5, y: 4.5, w: 9.0, h: 0.45, fontSize: 11, italic: true, color: C.text2, margin: 0, isTextBox: true });
    s.addNotes(notes(3));
  }

  const out = path.join(__dirname, "slides.pptx");
  await pres.writeFile({ fileName: out });
  if (APPLY_THEME) await require(APPLY_THEME).applyTheme(out, THEME);
  console.log("Đã ghi", out);
})();
