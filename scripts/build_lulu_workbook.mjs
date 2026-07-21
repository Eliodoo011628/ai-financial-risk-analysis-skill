import fs from "node:fs/promises";
import { SpreadsheetFile, Workbook } from "@oai/artifact-tool";

const outputDir = "C:/Users/33813/Documents/Codex/2026-07-18/xxxx/outputs";
const outputPath = `${outputDir}/lululemon_2025年报关键数据_商机风险.xlsx`;
const sourceUrl = "https://www.sec.gov/Archives/edgar/data/1397187/000139718726000020/lulu-20260201.htm";

const wb = Workbook.create();

function styleHeader(range) {
  range.format = {
    fill: "#0B2545",
    font: { bold: true, color: "#FFFFFF" },
    wrapText: true,
    verticalAlignment: "center",
  };
}

function styleSection(range) {
  range.format = {
    fill: "#E8EEF5",
    font: { bold: true, color: "#0B2545" },
    wrapText: true,
  };
}

function styleTable(range) {
  range.format = {
    borders: { preset: "all", style: "thin", color: "#D9D9D9" },
    wrapText: true,
    verticalAlignment: "top",
  };
}

function setWidths(sheet, widths) {
  widths.forEach((w, i) => {
    sheet.getCell(0, i).format.columnWidth = w;
  });
}

const summary = wb.worksheets.add("Executive Summary");
summary.showGridLines = false;
setWidths(summary, [28, 18, 18, 18, 42, 46]);
summary.getRange("A1:F1").merge();
summary.getRange("A1").values = [["lululemon 2025 Annual Report - Key Financial Data and Opportunity/Risk View"]];
summary.getRange("A1").format = { font: { bold: true, color: "#0B2545", size: 16 }, fill: "#F2F4F7" };
summary.getRange("A3:F3").values = [["Metric", "FY2025", "FY2024", "YoY / Change", "Business Meaning", "Opportunity / Risk Reading"]];
styleHeader(summary.getRange("A3:F3"));
summary.getRange("A4:F14").values = [
  ["Net revenue", 11103.1, 10588.1, null, "Revenue still grew, but growth quality varies by region.", "Opportunity: global banking, payments, FX, cash management."],
  ["Gross margin", 0.566, 0.592, null, "Profitability at product level declined.", "Risk: tariffs, discounts and card program economics pressure margin."],
  ["Operating margin", 0.199, 0.237, null, "Operating leverage weakened.", "Risk: SG&A rising faster than revenue."],
  ["Net income", 1579.2, 1814.6, null, "Bottom-line profit declined despite revenue growth.", "Risk: margin compression is already visible."],
  ["Operating cash flow", 1602.5, 2272.7, null, "Cash generation fell from a high base.", "Risk: weaker cash conversion plus continued buybacks."],
  ["Cash and cash equivalents", 1807.2, 1984.3, null, "Still very liquid, not a loan-hungry profile.", "Opportunity: liquidity management and treasury products."],
  ["Inventories", 1700.8, 1442.1, null, "Inventory grew much faster than revenue.", "Risk: markdown and inventory impairment pressure."],
  ["Inventory / revenue", null, null, null, "Inventory intensity increased.", "Risk: watch sell-through, discount rate and markdown reserve."],
  ["Americas revenue growth", -0.01, null, null, "Core region weakened.", "Risk: main market demand has softened."],
  ["China Mainland revenue growth", 0.29, null, null, "High-growth region.", "Opportunity: China treasury, acquiring, store expansion support."],
  ["Rest of World revenue growth", 0.16, null, null, "International growth continues.", "Opportunity: cross-border accounts, FX, local settlement."],
];
summary.getRange("D4:D10").formulas = [
  ["=B4/C4-1"],
  ["=B5-C5"],
  ["=B6-C6"],
  ["=B7/C7-1"],
  ["=B8/C8-1"],
  ["=B9/C9-1"],
  ["=B10/C10-1"],
];
summary.getRange("B11:D11").formulas = [["='Balance Sheet'!B5/'Income Statement'!B4", "='Balance Sheet'!C5/'Income Statement'!C4", "=B11-C11"]];
summary.getRange("D12:D14").values = [["N/A"], ["N/A"], ["N/A"]];
summary.getRange("B4:C10").format.numberFormat = "$#,##0.0";
summary.getRange("B5:D6").format.numberFormat = "0.0%";
summary.getRange("D4:D10").format.numberFormat = "0.0%";
summary.getRange("B11:D14").format.numberFormat = "0.0%";
styleTable(summary.getRange("A3:F14"));
summary.freezePanes.freezeRows(3);

const income = wb.worksheets.add("Income Statement");
income.showGridLines = false;
setWidths(income, [32, 16, 16, 16, 16, 45]);
income.getRange("A1:F1").merge();
income.getRange("A1").values = [["Income Statement - USD millions except per-share data"]];
styleSection(income.getRange("A1:F1"));
income.getRange("A3:F3").values = [["Line Item", "FY2025", "FY2024", "Change", "YoY / Margin Change", "Notes"]];
styleHeader(income.getRange("A3:F3"));
income.getRange("A4:F16").values = [
  ["Net revenue", 11103.1, 10588.1, null, null, "Revenue grew 5% overall."],
  ["Cost of goods sold", 4819.0, 4317.3, null, null, "COGS increased faster than revenue."],
  ["Gross profit", 6284.1, 6270.8, null, null, "Gross profit broadly flat."],
  ["Gross margin", 0.566, 0.592, null, null, "Margin declined 260 bps."],
  ["SG&A expense", 4066.6, 3762.4, null, null, "SG&A up 8.1%, faster than revenue."],
  ["Amortization of intangible assets", 7.0, 2.7, null, null, "Small item, not core driver."],
  ["Operating income", 2210.6, 2505.7, null, null, "Operating margin compressed."],
  ["Operating margin", 0.199, 0.237, null, null, "Down 380 bps."],
  ["Other income, net", 28.4, 70.4, null, null, "Lower other income."],
  ["Income before taxes", 2239.0, 2576.1, null, null, "Pretax income declined."],
  ["Income tax expense", 659.8, 761.5, null, null, "Tax moved with profit."],
  ["Net income", 1579.2, 1814.6, null, null, "Net income declined 13%."],
  ["Diluted EPS ($/share)", 13.26, 14.64, null, null, "Per-share earnings declined."],
];
income.getRange("D4:D16").formulas = Array.from({ length: 13 }, (_, i) => [`=B${i + 4}-C${i + 4}`]);
income.getRange("E4:E16").formulas = Array.from({ length: 13 }, (_, i) => {
  const row = i + 4;
  return row === 7 || row === 11 ? [`=B${row}-C${row}`] : [`=IFERROR(B${row}/C${row}-1,"")`];
});
income.getRange("B4:D15").format.numberFormat = "$#,##0.0";
income.getRange("B7:E7").format.numberFormat = "0.0%";
income.getRange("B11:E11").format.numberFormat = "0.0%";
income.getRange("B16:D16").format.numberFormat = "$0.00";
income.getRange("E4:E16").format.numberFormat = "0.0%";
styleTable(income.getRange("A3:F16"));
income.freezePanes.freezeRows(3);

const bs = wb.worksheets.add("Balance Sheet");
bs.showGridLines = false;
setWidths(bs, [32, 16, 16, 16, 16, 46]);
bs.getRange("A1:F1").merge();
bs.getRange("A1").values = [["Balance Sheet - USD millions"]];
styleSection(bs.getRange("A1:F1"));
bs.getRange("A3:F3").values = [["Line Item", "FY2025", "FY2024", "Change", "YoY", "Opportunity / Risk Signal"]];
styleHeader(bs.getRange("A3:F3"));
bs.getRange("A4:F14").values = [
  ["Cash and cash equivalents", 1807.2, 1984.3, null, null, "Strong liquidity; cash management is more relevant than plain lending."],
  ["Inventories", 1700.8, 1442.1, null, null, "Inventory is the biggest working-capital watch item."],
  ["Other current assets", 754.7, 553.9, null, null, "Working-capital movement to monitor."],
  ["Total current assets", 4262.7, 3980.3, null, null, "Current asset base expanded."],
  ["Property and equipment, net", 2033.7, 1780.6, null, null, "Store, logistics and technology investment remain active."],
  ["Operating lease right-of-use assets", 1630.2, 1416.3, null, null, "Store network and lease portfolio are material."],
  ["Goodwill and intangibles", 191.2, 171.2, null, null, "Small relative to assets; not the key risk."],
  ["Total assets", 8456.7, 7603.3, null, null, "Scale still expanding."],
  ["Accounts payable", 331.4, 271.4, null, null, "Supplier payment programs may have room."],
  ["Total current liabilities", 1887.5, 1839.6, null, null, "No acute current liability pressure."],
  ["Total stockholders' equity", 4961.8, 4324.0, null, null, "Healthy equity base."],
];
bs.getRange("D4:D14").formulas = Array.from({ length: 11 }, (_, i) => [`=B${i + 4}-C${i + 4}`]);
bs.getRange("E4:E14").formulas = Array.from({ length: 11 }, (_, i) => [`=IFERROR(B${i + 4}/C${i + 4}-1,"")`]);
bs.getRange("B4:D14").format.numberFormat = "$#,##0.0";
bs.getRange("E4:E14").format.numberFormat = "0.0%";
styleTable(bs.getRange("A3:F14"));
bs.freezePanes.freezeRows(3);

const cf = wb.worksheets.add("Cash Flow");
cf.showGridLines = false;
setWidths(cf, [35, 16, 16, 16, 16, 50]);
cf.getRange("A1:F1").merge();
cf.getRange("A1").values = [["Cash Flow Statement - USD millions"]];
styleSection(cf.getRange("A1:F1"));
cf.getRange("A3:F3").values = [["Line Item", "FY2025", "FY2024", "Change", "YoY", "Reading"]];
styleHeader(cf.getRange("A3:F3"));
cf.getRange("A4:F12").values = [
  ["Net income", 1579.2, 1814.6, null, null, "Profit declined."],
  ["Net cash from operating activities", 1602.5, 2272.7, null, null, "Core cash generation weakened."],
  ["Net cash used in investing activities", -662.1, -798.2, null, null, "Ongoing investment, mainly store and infrastructure related."],
  ["Net cash used in financing activities", -1208.7, -1652.5, null, null, "Mostly share repurchases."],
  ["Effect of FX on cash", 91.2, -81.7, null, null, "FX is meaningful for treasury planning."],
  ["Net decrease in cash", -177.1, -259.6, null, null, "Cash balance declined again."],
  ["Cash at beginning of year", 1984.3, 2244.0, null, null, "Opening cash base."],
  ["Cash at end of year", 1807.2, 1984.3, null, null, "Still strong liquidity."],
  ["Operating cash flow / revenue", null, null, null, null, "Cash conversion ratio."],
];
cf.getRange("D4:D11").formulas = Array.from({ length: 8 }, (_, i) => [`=B${i + 4}-C${i + 4}`]);
cf.getRange("E4:E11").formulas = Array.from({ length: 8 }, (_, i) => [`=IFERROR(B${i + 4}/C${i + 4}-1,"")`]);
cf.getRange("B12:C12").formulas = [["=B5/'Income Statement'!B4", "=C5/'Income Statement'!C4"]];
cf.getRange("D12").formulas = [["=B12-C12"]];
cf.getRange("E12").values = [["N/A"]];
cf.getRange("B4:D11").format.numberFormat = "$#,##0.0";
cf.getRange("E4:E11").format.numberFormat = "0.0%";
cf.getRange("B12:D12").format.numberFormat = "0.0%";
styleTable(cf.getRange("A3:F12"));
cf.freezePanes.freezeRows(3);

const segments = wb.worksheets.add("Segments Channels");
segments.showGridLines = false;
setWidths(segments, [28, 16, 16, 20, 48]);
segments.getRange("A1:E1").merge();
segments.getRange("A1").values = [["Revenue Growth by Region and Channel"]];
styleSection(segments.getRange("A1:E1"));
segments.getRange("A3:E3").values = [["Area / Channel", "FY2025 Growth", "FY2025 Mix / Value", "Type", "Business Reading"]];
styleHeader(segments.getRange("A3:E3"));
segments.getRange("A4:E12").values = [
  ["Americas", -0.01, 0.707, "Region", "Largest market but revenue declined; core demand risk."],
  ["China Mainland", 0.29, null, "Region", "Fastest growth; supports China treasury, payments and store expansion opportunities."],
  ["Rest of World", 0.16, null, "Region", "International expansion still active."],
  ["International total", 0.22, null, "Region", "Global expansion offsets Americas softness."],
  ["Comparable sales - Americas", -0.03, null, "Comparable Sales", "Same-store trend is weak in core market."],
  ["Comparable sales - China Mainland", 0.20, null, "Comparable Sales", "Strong demand but needs local execution."],
  ["Comparable sales - Rest of World", 0.06, null, "Comparable Sales", "Positive but slower than China."],
  ["Company-operated stores", 0.01, null, "Channel", "Store growth modest; capex and leases still important."],
  ["E-commerce", 0.08, null, "Channel", "Payments, acquiring and digital operations remain relevant."],
];
segments.getRange("B4:C12").format.numberFormat = "0.0%";
styleTable(segments.getRange("A3:E12"));
segments.freezePanes.freezeRows(3);

const matrix = wb.worksheets.add("Opportunity Risk Matrix");
matrix.showGridLines = false;
setWidths(matrix, [24, 32, 38, 18, 18, 48]);
matrix.getRange("A1:F1").merge();
matrix.getRange("A1").values = [["Opportunity and Risk Matrix"]];
styleSection(matrix.getRange("A1:F1"));
matrix.getRange("A3:F3").values = [["Theme", "Financial Trigger", "Opportunity", "Priority", "Risk Level", "Suggested Follow-up"]];
styleHeader(matrix.getRange("A3:F3"));
matrix.getRange("A4:F13").values = [
  ["FX management", "International growth and FX cash impact", "Forwards, options, cross-currency cash pooling", "High", "Medium", "Ask for currency exposure by revenue, COGS, lease and tax payments."],
  ["Cash management", "Cash balance of $1.8bn; no acute debt need", "Liquidity management, deposits, treasury dashboards", "High", "Low", "Map global bank account structure and cash concentration cadence."],
  ["Supply chain finance", "Supplier concentration and Asia sourcing", "Supplier financing, LC, guarantees, AP optimization", "High", "Medium", "Identify top suppliers and payment terms by country."],
  ["Payment acquiring", "Large e-commerce and card-related margin impact", "Acquiring, reconciliation, co-brand card economics", "Medium", "Medium", "Review payment cost by market and channel."],
  ["Capex support", "Ongoing store, logistics and technology investment", "Lease financing, project payment management", "Medium", "Medium", "Track 2026 capex plan and store opening geography."],
  ["Inventory risk", "Inventory growth around 18% vs revenue growth 5%", "Inventory analytics and working-capital monitoring", "High", "High", "Watch markdowns, days inventory and write-down reserves."],
  ["Americas demand risk", "Americas revenue down 1%; comparable sales down 3%", "Selective, not loan-first", "High", "High", "Separate Americas trend from global growth narrative."],
  ["Margin risk", "Gross margin down 260 bps; operating margin down 380 bps", "Cost-control and treasury support", "High", "High", "Monitor tariffs, discounts, freight and card program economics."],
  ["Buyback cash use", "Financing cash outflow and share repurchases", "Treasury planning", "Medium", "Medium", "Compare buyback pace with OCF and capex."],
  ["Supply concentration", "Key production and fabric suppliers concentrated", "Supplier risk monitoring", "Medium", "High", "Stress-test tariff/logistics/geopolitical disruptions."],
];
styleTable(matrix.getRange("A3:F13"));
matrix.getRange("D4:E13").dataValidation = { rule: { type: "list", values: ["High", "Medium", "Low"] } };
matrix.freezePanes.freezeRows(3);

const sources = wb.worksheets.add("Sources");
sources.showGridLines = false;
setWidths(sources, [28, 90]);
sources.getRange("A1:B1").merge();
sources.getRange("A1").values = [["Sources and Notes"]];
styleSection(sources.getRange("A1:B1"));
sources.getRange("A3:B6").values = [
  ["Primary annual report", "lululemon 2025 Annual Report / Form 10-K, fiscal year ended February 1, 2026."],
  ["SEC URL", sourceUrl],
  ["User reference", "财报分析训练素材 整理版.docx, used only for analysis structure and business/risk lens."],
  ["Units", "USD millions unless otherwise noted. Percentages are stored as typed percentages."],
];
styleTable(sources.getRange("A3:B6"));

for (const sheet of wb.worksheets.items) {
  const used = sheet.getUsedRange();
  used.format.autofitRows();
}

const check = await wb.inspect({
  kind: "table",
  range: "Executive Summary!A3:F14",
  include: "values,formulas",
  tableMaxRows: 12,
  tableMaxCols: 6,
});
console.log(check.ndjson);
const errors = await wb.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A",
  options: { useRegex: true, maxResults: 100 },
  summary: "formula error scan",
});
console.log(errors.ndjson);

await fs.mkdir(outputDir, { recursive: true });
for (const sheetName of ["Executive Summary", "Income Statement", "Balance Sheet", "Cash Flow", "Segments Channels", "Opportunity Risk Matrix", "Sources"]) {
  const preview = await wb.render({ sheetName, autoCrop: "all", scale: 1, format: "png" });
  await fs.writeFile(`C:/Users/33813/Documents/Codex/2026-07-18/xxxx/work/lulu_analysis/preview_${sheetName.replaceAll(" ", "_")}.png`, new Uint8Array(await preview.arrayBuffer()));
}

const xlsx = await SpreadsheetFile.exportXlsx(wb);
await xlsx.save(outputPath);
console.log(outputPath);
