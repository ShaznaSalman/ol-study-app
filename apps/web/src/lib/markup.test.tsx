import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import { formatScience, renderInline } from "./markup";

const html = (text: string, chem = true) => renderToStaticMarkup(<>{renderInline(text, { chem })}</>);
const sci = (text: string, chem = true) => renderToStaticMarkup(<>{formatScience(text, chem)}</>);

describe("renderInline", () => {
  it("turns bold and highlight into strong and mark", () => {
    expect(html("**Xylem** carries [[water]]")).toBe("<strong>Xylem</strong> carries <mark>water</mark>");
  });
  it("handles a highlight inside bold", () => {
    expect(html("**[[Algorithm]]**: steps")).toBe("<strong><mark>Algorithm</mark></strong>: steps");
  });
  it("escapes HTML in the text instead of injecting it", () => {
    expect(html("**<script>x</script>**")).toBe("<strong>&lt;script&gt;x&lt;/script&gt;</strong>");
  });
  it("leaves URLs exactly as written", () => {
    expect(html("See http://www.nie.lk/pages/syllabus2.asp and **this**"))
      .toBe("See http://www.nie.lk/pages/syllabus2.asp and <strong>this</strong>");
  });
});

describe("chemistry and scripts", () => {
  it("subscripts real formulae", () => {
    expect(html("CO2")).toBe("CO<sub>2</sub>");
    expect(html("C6H12O6 + 6O2")).toBe("C<sub>6</sub>H<sub>12</sub>O<sub>6</sub> + 6O<sub>2</sub>");
    expect(html("Ca(OH)2 and H2O")).toBe("Ca(OH)<sub>2</sub> and H<sub>2</sub>O");
  });
  it("leaves numbers that are not formulae alone", () => {
    expect(html("Grade 10")).toBe("Grade 10");
    expect(html("2^10")).toBe("2^10");
    expect(html("vitamin B12 and cell C3")).toBe("vitamin B12 and cell C3");
    expect(html("diode 1N-4001 and G11")).toBe("diode 1N-4001 and G11");
  });
  it("can switch chemistry off (ICT spreadsheet cells such as B2, C13)", () => {
    expect(html("=SUM(B2:B13) on H2O", false)).toBe("=SUM(B2:B13) on H2O");
  });
  it("renders the authoring superscripts and subscripts", () => {
    expect(sci("m s^{-1} and Zn^{2+} and C_{n}H_{2n+2}"))
      .toBe("m s<sup>-1</sup> and Zn<sup>2+</sup> and C<sub>n</sub>H<sub>2n+2</sub>");
  });
  it("leaves asterisks in equations untouched", () => {
    expect(sci("sum = sum + count*count")).toBe("sum = sum + count*count");
  });
});
