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
# Mon-Sat: classes till ~6 PM, study 6-10 PM. Sundays + holidays: full study day.
pe = ["Devices: power diode, MOSFET, IGBT", "Devices: SiC & GaN, gate drivers", "Buck: steady state, CCM",
      "Buck: DCM, ripple, L & C design", "Boost converter", "Buck-boost & Cuk", "Flyback converter",
      "Forward & push-pull", "Full-bridge isolated DC-DC", "Dual active bridge (DAB)", "DAB: phase-shift control",
      "LLC resonant converter", "1-ph inverter + sinusoidal PWM", "3-ph inverter + SPWM", "Space vector PWM",
      "1-ph PFC boost rectifier", "3-ph active front end", "Averaged switch modelling", "State-space averaging",
      "Small-signal transfer functions", "Voltage-mode control", "Peak/avg current-mode control",
      "PI/Type-II/III compensator design (Bode)", "Digital control: discretization", "Sampling & PWM delay effects",
      "dq / Clarke-Park transforms", "SRF-PLL", "Grid-tied inverter current control", "LCL filter design",
      "Magnetics design basics", "Losses & thermal design", "EV charging standards (CCS, Bharat DC-001, IEC 61851)",
      "V2G & bidirectional chargers", "BESS converters", "GFM vs GFL inverters (revise term paper)",
      "Interview Qs: converters", "Interview Qs: control & PWM"]
emb = ["Embedded C: pointers & arrays recap", "Embedded C: bit manipulation for registers", "volatile, const, static",
       "Structs, unions, bitfields", "Memory layout: stack, heap, .data, .bss", "Fixed-point math (Q format)",
       "MCU architecture basics", "TI C2000 overview + CCS setup", "C2000: GPIO", "C2000: clocks & PLL",
       "C2000: timers", "Interrupts & ISRs (PIE)", "ePWM basics", "ePWM: dead-band", "ePWM: sync & phase shift",
       "ADC basics", "ADC SOC triggered by ePWM", "UART (SCI)", "SPI", "I2C", "CAN basics", "DMA", "Watchdog",
       "State machines in C", "PI controller in C (ISR)", "Measuring ISR timing", "RTOS: tasks & scheduling",
       "RTOS: queues & semaphores", "Interview Qs: embedded C", "Interview Qs: MCU peripherals"]
project = ["Charger architectures survey; agree topology with Sir", "Write specs: power, voltages, battery model",
           "Simulink: PFC boost open loop", "Simulink: PFC current + voltage loops",
           "Simulink: DC-DC stage (DAB) open loop", "Simulink: DAB phase-shift closed loop",
           "Simulink: CC-CV charging control", "Simulink: integrate PFC + DC-DC", "Simulink: V2G / reverse power mode",
           "Discretize controllers + fixed-point sim", "C2000: PWM generation on LaunchPad",
           "C2000: ADC synced to ePWM", "C2000: PI loop in ISR (low-voltage test)",
           "Low-voltage prototype: build + bring-up", "Low-voltage prototype: closed loop",
           "Debug + collect results", "Debug + collect results", "Write-up, GitHub README, portfolio update",
           "Report + slides"]
hdl = ["HDLBits: FSMs", "HDLBits: FSMs", "HDLBits: FSMs", "HDLBits: building larger circuits",
       "HDLBits: building larger circuits", "HDLBits: reading simulations", "HDLBits: writing testbenches",
       "HDLBits: CS450", "HDLBits: finish remaining", "FIFO: spec + RTL", "FIFO: testbench", "FIFO: README + push",
       "Digital design: setup/hold, metastability", "Digital design: CDC basics"]
gate = ["Digital: combinational", "Digital: sequential & FSMs", "Digital: ADC/DAC, logic families",
        "Control: block diagrams, signal flow", "Control: time response", "Control: stability, Routh",
        "Control: root locus", "Control: Bode & Nyquist", "Control: compensators", "Control: state space",
        "Machines: transformers", "Machines: DC machines", "Machines: induction motor", "Machines: synchronous machines",
        "Power systems: line parameters", "Power systems: load flow", "Power systems: faults",
        "Power systems: stability", "Power systems: protection", "Measurements: bridges & instruments",
        "Networks: quick revision", "Signals: quick revision", "Analog: op-amps revision", "EM: basics"]
cpp = ["learncpp: C++ vs C, references", "learncpp: classes & OOP", "learncpp: constructors, RAII",
       "learncpp: STL vector, string", "learncpp: STL map, set, unordered_map", "learncpp: templates basics"]
lc = ["arrays", "arrays", "two pointers", "sliding window", "hashing", "strings", "stack", "linked list",
      "binary search", "recursion", "trees", "trees", "BFS/DFS", "heaps", "DP basics", "DP basics", "bit manipulation"]
mocks = ["Aptitude", "Technical (EE core)"]

def nxt(lst, k, rev="Revise"):
    return lst[k] if k < len(lst) else f"{rev}: {lst[k % len(lst)]}"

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
c = dict(pe=0, emb=0, hdl=0, gate=0, cpp=0, lc=0, apt=0, mock=0, proj=0)

def proj_title():
    t = project[min(c["proj"] // 7, len(project) - 1)]
    c["proj"] += 1
    return f"Project: {t}"

def full_day(d, sunday):
    events.append(ev(d, 9, 0, 11, 0, f"Power electronics: {nxt(pe, c['pe'])}", "Theory + worked problems; one-page note"))
    c["pe"] += 1
    events.append(ev(d, 11, 30, 13, 0, proj_title()))
    events.append(ev(d, 14, 30, 16, 0, f"EE fundamentals: {nxt(gate, c['gate'])}", "GATE notes + PYQs"))
    c["gate"] += 1
    if sunday:
        events.append(ev(d, 16, 30, 17, 30, f"Mock test: {mocks[c['mock'] % 2]}"))
        c["mock"] += 1
        events.append(ev(d, 18, 0, 19, 0, "Push project to GitHub + update portfolio"))
        events.append(ev(d, 19, 0, 19, 20, "Weekly review: what's done, what slipped"))
    else:
        events.append(ev(d, 16, 30, 17, 30, f"Embedded: {nxt(emb, c['emb'])}"))
        c["emb"] += 1
        events.append(ev(d, 18, 0, 18, 45, nxt(hdl, c["hdl"], "Digital revision")))
        c["hdl"] += 1
        events.append(ev(d, 19, 0, 19, 45, f"LeetCode: {lc[c['lc'] % len(lc)]} (1-2 problems)"))
        c["lc"] += 1
        events.append(ev(d, 21, 30, 21, 40, "Daily log + push code to GitHub"))

def class_day(d, tt_wd, prep):
    mwf = tt_wd in (0, 2, 4)
    if mwf:
        events.append(ev(d, 18, 0, 19, 0, f"Power electronics: {nxt(pe, c['pe'])}"))
        c["pe"] += 1
    else:
        events.append(ev(d, 18, 0, 19, 0, f"Embedded: {nxt(emb, c['emb'])}"))
        c["emb"] += 1
    events.append(ev(d, 19, 15, 20, 0, proj_title()))
    if prep:
        events.append(ev(d, 20, 30, 21, 30, "Exam revision: semester courses", "Lecture notes + previous papers"))
    elif mwf:
        events.append(ev(d, 20, 30, 21, 0, nxt(hdl, c["hdl"], "Digital revision")))
        c["hdl"] += 1
        if c["cpp"] < len(cpp):
            events.append(ev(d, 21, 0, 21, 30, cpp[c["cpp"]]))
            c["cpp"] += 1
        else:
            events.append(ev(d, 21, 0, 21, 30, f"LeetCode: {lc[c['lc'] % len(lc)]} (1-2 problems)"))
            c["lc"] += 1
    else:
        events.append(ev(d, 20, 30, 21, 0, f"EE fundamentals: {nxt(gate, c['gate'])}"))
        c["gate"] += 1
        events.append(ev(d, 21, 0, 21, 30, f"Aptitude: {apt[c['apt'] % len(apt)]}"))
        c["apt"] += 1
    events.append(ev(d, 21, 30, 21, 40, "Daily log + push code to GitHub"))

def exam_day(d, which):
    events.append(ev(d, 18, 0, 21, 30, f"{which} exam prep: next paper", "Revise notes, solve previous papers, sleep on time"))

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
