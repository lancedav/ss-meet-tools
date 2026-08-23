"""Build SportSystems-Meet-Tools-Guide.pdf for the public release."""
from pathlib import Path

from fpdf import FPDF


class Guide(FPDF):
    def footer(self) -> None:
        self.set_y(-15)
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f"SportSystems Meet Tools - page {self.page_no()}", align="C")


def main() -> None:
    pdf = Guide(format="A4")
    pdf.set_margins(20, 20, 20)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    width = pdf.epw

    def line(text: str, size: int = 11, style: str = "", gap: float = 6) -> None:
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Helvetica", style, size)
        pdf.multi_cell(width, gap, text)

    line("SportSystems Meet Tools", 18, "B", 10)
    line("Tester build - quick start for meet organisers", 12, "", 7)
    pdf.ln(4)

    def heading(title: str) -> None:
        pdf.ln(2)
        line(title, 13, "B", 8)

    def para(text: str) -> None:
        line(text, 11, "", 6)
        pdf.ln(1)

    heading("What to download")
    para("On the GitHub release page, download ONLY:")
    para("    V53MeetTools-*.zip  (the version in the release title)")
    para(
        'Ignore "Source code (zip)" and "Source code (tar.gz)". '
        "Those are automatic GitHub archives of this downloads page "
        "(just a short text file). They are not the program."
    )

    heading("Install / run")
    para("1. Unzip V53MeetTools-*.zip")
    para("2. Double-click V53MeetTools.exe (Python is not required)")
    para("3. First launch may take a few seconds. Allow it if Windows or antivirus asks.")
    para("4. The window title shows the version (e.g. v0.38).")

    heading("Tester expiry")
    para(
        "This is a time-limited tester build. It stops on 19 September 2026. "
        "It checks the date over the internet (not the PC clock), "
        "so an internet connection is required to start."
    )

    heading("Typical use - Build v5.3 Meet")
    para("1. On Home, set your shared conditions PDF/Word and output folder.")
    para("2. Open Build v5.3 Meet - the files are imported automatically.")
    para(
        "3. Basic view shows name, venue, pool, lanes, level, and any problems. "
        "Switch View to Advanced for paths and extra options."
    )
    para("4. Fix anything needed, then Build Meet.")
    para("5. Settings (from Home) stores your Conv / Masters / Edit times defaults.")

    heading("Blank meet (no PDF)")
    para(
        'Use "Blank meet (type details)..." on Home or Build when you have no '
        "conditions pack. Fill the pink fields, edit sessions and events "
        "(age From/To, HDW ages, heats/finals), then Build Current Meet."
    )

    heading("Feedback / problems")
    para("Open an issue at:")
    para("    https://github.com/lancedav/ss-meet-tools/issues")
    para(
        "Please include: version from the window title, what you were doing, "
        "and a screenshot of the Review pane if something looks wrong."
    )

    pdf.ln(6)
    line("Thank you - Lance", 11, "I", 6)

    out = Path(__file__).with_name("SportSystems-Meet-Tools-Guide.pdf")
    pdf.output(str(out))
    print(out.resolve(), out.stat().st_size)


if __name__ == "__main__":
    main()
