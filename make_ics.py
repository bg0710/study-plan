from datetime import date, timedelta
import uuid

apt = ["Number system", "Percentages", "Ratios & proportion", "Averages", "Time & work",
       "Time, speed, distance", "Profit & loss", "SI & CI", "Permutations", "Probability",
       "Logical reasoning", "Data interpretation"]
cee = ["Pointers", "Arrays", "Strings", "Bit manipulation", "Structs & unions", "Memory layout",
       "volatile & static", "Linked lists", "Recursion", "Macros & preprocessor"]

week1 = {
    date(2026, 11, 27): ("Collect GATE notes + set subject order", "Getting Started", "Install Icarus Verilog + GTKWave + VS Code; GitHub repo verilog-projects"),
    date(2026, 11, 28): ("Networks: basics, theorems", "Verilog Language: basics, vectors", "First module: half/full adder + testbench"),
    date(2026, 11, 29): ("Networks: transients", "Verilog Language: modules, procedures", None),
    date(2026, 11, 30): ("Networks: AC steady state, resonance", "Combinational circuits", "Mux / decoder / adder modules + testbenches"),
    date(2026, 12, 1):  ("Networks: two-port + PYQs", "Sequential: flip-flops, counters", "Counter + shift register with testbench"),
    date(2026, 12, 2):  ("Signals: LTI systems, convolution", "Sequential: shift registers", "UART TX: spec, FSM diagram, baud generator"),
    date(2026, 12, 3):  ("Signals: Fourier series", "Sequential: more circuits", "UART TX: testbench + GTKWave waveform"),
}
week2_gate = ["Signals: Fourier transform", "Signals: Fourier transform", "Signals: Laplace transform",
              "Signals: Laplace transform", "Signals: Z-transform", "Signals: Z-transform", "Signals: PYQs"]
week2_build = ["UART RX: FSM + RTL", "UART RX: RTL", None, "UART RX: testbench",
               "UART TX->RX loopback test", "Loopback test: debug", "UART README + push to GitHub"]
analog = ["Analog: diodes & rectifiers", "Analog: BJT biasing", "Analog: BJT small-signal",
          "Analog: MOSFET biasing", "Analog: MOSFET small-signal", "Analog: frequency response",
          "Analog: feedback amplifiers", "Analog: op-amps", "Analog: op-amp applications & filters",
          "Analog: PYQs"]
digital = ["Digital: number systems & codes", "Digital: Boolean algebra, K-maps",
           "Digital: combinational (mux, decoder, adders)", "Digital: flip-flops", "Digital: counters",
           "Digital: registers & FSMs", "Digital: ADC / DAC", "Digital: logic families, CMOS",
           "Digital: 8085 basics", "Digital: PYQs", "Digital: PYQs"]
spi = ["SPI master: spec + timing diagram", "SPI master: modes (CPOL/CPHA)", "SPI master: RTL",
       "SPI master: RTL", "SPI master: testbench", "SPI master: testbench + waveforms",
       "SPI master: debug", "SPI master: slave model for loopback", "SPI loopback test",
       "SPI README + push to GitHub", "Clean up GitHub READMEs", "Clean up GitHub READMEs"]

def ev(d, sh, sm, eh, em, title, desc="", tag=""):
    s = d.strftime("%Y%m%d")
    e = (d + timedelta(days=1) if (eh, em) <= (sh, sm) else d).strftime("%Y%m%d")
    return "\r\n".join([
        "BEGIN:VEVENT", f"UID:{s}-{sh:02d}{sm:02d}{tag}@bhargab-studyplan", "DTSTAMP:20261126T000000Z",
        f"DTSTART;TZID=Asia/Kolkata:{s}T{sh:02d}{sm:02d}00",
        f"DTEND;TZID=Asia/Kolkata:{e}T{eh:02d}{em:02d}00",
        f"SUMMARY:{title}", f"DESCRIPTION:{desc}",
        "BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{title}", "TRIGGER:-PT5M", "END:VALARM",
        "END:VEVENT"])

# One-off days that replace the normal routine
custom_days = {
    date(2026, 11, 28): [
        (12, 0, 15, 0, "Power system PYQs"),
        (15, 0, 17, 0, "Bag packing"),
        (18, 0, 21, 0, "Phone + Mac setup"),
        (22, 0, 2, 0, "Verilog installation + get started"),
    ],
}

events = []
d = date(2026, 11, 27)
end = date(2026, 12, 31)
i = 0
build_i = 0
while d <= end:
    sunday = d.weekday() == 6
    if d in week1:
        gate, hdl, build = week1[d]
    elif d <= date(2026, 12, 10):
        k = (d - date(2026, 12, 4)).days
        gate, hdl, build = week2_gate[k], "FSMs", week2_build[k]
    elif d <= date(2026, 12, 20):
        k = (d - date(2026, 12, 11)).days
        gate, hdl = analog[k], "Continue (target 50% by Dec 31)"
        build = None if sunday else spi[min(build_i, len(spi) - 1)]
    else:
        k = (d - date(2026, 12, 21)).days
        gate, hdl = digital[k], "Continue (target 50% by Dec 31)"
        build = None if sunday else spi[min(build_i, len(spi) - 1)]
    if d in custom_days:
        for sh, sm, eh, em, title in custom_days[d]:
            events.append(ev(d, sh, sm, eh, em, title, tag="-c"))
        d += timedelta(days=1)
        continue
    if d == date(2026, 11, 27):
        events.append(ev(d, 8, 45, 8, 55, "Text Sir to ask for a meeting before vacation"))
    events.append(ev(d, 9, 0, 11, 0, f"GATE: {gate}", "Notes first, then PYQs"))
    events.append(ev(d, 11, 30, 13, 0, f"HDLBits: {hdl}"))
    if not sunday:
        if build:
            events.append(ev(d, 15, 0, 17, 0, f"Build: {build}"))
            if d > date(2026, 12, 10):
                build_i += 1
        if d == date(2026, 12, 2):
            events.append(ev(d, 18, 0, 19, 0, "One-page project note for Sir + aptitude"))
        else:
            events.append(ev(d, 18, 0, 19, 0, f"Aptitude: {apt[i % len(apt)]} | C: {cee[i % len(cee)]}"))
            i += 1
        events.append(ev(d, 21, 30, 21, 40, "Daily log + push code to GitHub"))
    d += timedelta(days=1)

cal = "\r\n".join([
    "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Study Plan//EN", "CALSCALE:GREGORIAN",
    "X-WR-CALNAME:Study Plan", "X-WR-TIMEZONE:Asia/Kolkata",
    "BEGIN:VTIMEZONE", "TZID:Asia/Kolkata", "BEGIN:STANDARD", "DTSTART:19700101T000000",
    "TZOFFSETFROM:+0530", "TZOFFSETTO:+0530", "TZNAME:IST", "END:STANDARD", "END:VTIMEZONE",
    *events, "END:VCALENDAR"]) + "\r\n"
open("study-plan.ics", "w").write(cal)
print(len(events), "events")
