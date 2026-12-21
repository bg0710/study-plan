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
end = date(2026, 12, 20)  # vacation plan ends; semester routine below takes over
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

# ---------------- Semester routine (Dec 21 2026 - Apr 30 2027) ----------------
# Generic habit slots; topics live in the Study to-do list doc.

# NITW Spring 2026-27 academic calendar
holidays = {date(2026, 12, 25), date(2027, 1, 14), date(2027, 1, 26), date(2027, 2, 5), date(2027, 3, 5),
            date(2027, 3, 10), date(2027, 3, 23), date(2027, 3, 26), date(2027, 4, 19)}
# compensatory classwork: date -> weekday timetable followed (0=Mon)
comp = {date(2026, 12, 26): 1, date(2027, 1, 2): 2, date(2027, 1, 9): 3, date(2027, 1, 16): 4,
        date(2027, 1, 23): 3, date(2027, 2, 27): 1, date(2027, 3, 1): 4, date(2027, 3, 13): 3,
        date(2027, 3, 20): 2, date(2027, 3, 27): 4}
midsem = (date(2027, 1, 28), date(2027, 2, 4))
endsem = (date(2027, 3, 31), date(2027, 4, 8))
prep_weeks = [(date(2027, 1, 21), date(2027, 1, 27)), (date(2027, 3, 22), date(2027, 3, 30))]
vacation_from = date(2027, 4, 9)

def within(d, r):
    return r[0] <= d <= r[1]

start = date(2026, 12, 21)
d, end = start, date(2027, 4, 30)

TODO = "Next unticked item in the Study to-do list doc: https://claude.ai/artifact/RwA3L7oPynQdMYiU2WjDHA"

def slot(d, sh, sm, eh, em, title):
    events.append(ev(d, sh, sm, eh, em, title, TODO))

def full_day(d, sunday):
    slot(d, 9, 0, 11, 0, "Power electronics")
    slot(d, 11, 30, 13, 0, "Project")
    slot(d, 14, 30, 16, 0, "EE fundamentals")
    if sunday:
        events.append(ev(d, 16, 30, 17, 30, "Mock test"))
        events.append(ev(d, 18, 0, 19, 0, "Push project to GitHub + update portfolio"))
        events.append(ev(d, 19, 0, 19, 20, "Weekly review"))
    else:
        slot(d, 16, 30, 17, 30, "Embedded")
        slot(d, 18, 0, 18, 45, "Digital / Verilog")
        slot(d, 19, 0, 19, 45, "C++ / LeetCode")
        events.append(ev(d, 21, 30, 21, 40, "Daily log + push code to GitHub"))

def class_day(d, tt_wd, prep):
    mwf = tt_wd in (0, 2, 4)
    slot(d, 18, 0, 19, 0, "Power electronics" if mwf else "Embedded")
    slot(d, 19, 15, 20, 0, "Project")
    if prep:
        events.append(ev(d, 20, 30, 21, 30, "Exam revision"))
    elif mwf:
        slot(d, 20, 30, 21, 0, "Digital / Verilog")
        slot(d, 21, 0, 21, 30, "C++ / LeetCode")
    else:
        slot(d, 20, 30, 21, 0, "EE fundamentals")
        slot(d, 21, 0, 21, 30, "Aptitude")
    events.append(ev(d, 21, 30, 21, 40, "Daily log + push code to GitHub"))

def exam_day(d, which):
    events.append(ev(d, 18, 0, 21, 30, f"{which} exam prep"))

while d <= end:
    wd = d.weekday()
    if within(d, midsem):
        exam_day(d, "Mid-sem")
    elif within(d, endsem):
        exam_day(d, "End-sem")
    elif d >= vacation_from:
        full_day(d, wd == 6)
    elif wd == 6:
        full_day(d, True)
    elif d in holidays:
        full_day(d, False)
    elif d in comp:
        class_day(d, comp[d], any(within(d, r) for r in prep_weeks))
    elif wd == 5:
        full_day(d, False)  # Saturday, no classwork
    else:
        class_day(d, wd, any(within(d, r) for r in prep_weeks))
    d += timedelta(days=1)

cal ="\r\n".join([
    "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Study Plan//EN", "CALSCALE:GREGORIAN",
    "X-WR-CALNAME:Study Plan", "X-WR-TIMEZONE:Asia/Kolkata",
    "BEGIN:VTIMEZONE", "TZID:Asia/Kolkata", "BEGIN:STANDARD", "DTSTART:19700101T000000",
    "TZOFFSETFROM:+0530", "TZOFFSETTO:+0530", "TZNAME:IST", "END:STANDARD", "END:VTIMEZONE",
    *events, "END:VCALENDAR"]) + "\r\n"
open("study-plan.ics", "w").write(cal)
print(len(events), "events")
