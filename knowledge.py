"""Knowledge base for the SatOps AI Assistant.

Each entry is a self-contained, professionally written answer to a common
satellite-operations question. The retrieval engine in ``engine.py`` scores
these entries against a user question using weighted keyword overlap.

Fields:
    id       -- stable identifier used by tests and conversation context
    topic    -- short human-readable topic label
    question -- the canonical form of the question this entry answers
    keywords -- high-signal terms and synonyms (weighted most heavily)
    answer   -- the response text shown to the user
"""

ENTRIES = [
    {
        "id": "link-budget-basics",
        "topic": "Link budgets",
        "question": "What is a satellite link budget and what does it include?",
        "keywords": ["link", "budget", "linkbudget", "margin", "eirp", "path", "loss", "fspl", "cnr", "carrier", "noise"],
        "answer": (
            "A link budget is the end-to-end accounting of gains and losses a carrier experiences between "
            "the transmit earth station and the receive earth station. In simplified form: received carrier "
            "power = transmit power + transmit antenna gain - free-space path loss - atmospheric and pointing "
            "losses + receive antenna gain. That carrier power is then compared with the receiver noise to give "
            "C/N or C/No. A complete budget also includes feeder losses, antenna pointing loss, polarisation "
            "loss, rain margin, interference allowances (C/I) and the implementation margin of the modems. "
            "The result is compared against the threshold required by the chosen modulation and FEC: the "
            "difference is your link margin. Budgets are normally calculated for clear-sky conditions and then "
            "checked again with rain fade applied to confirm the service meets its availability target."
        ),
    },
    {
        "id": "eirp",
        "topic": "EIRP",
        "question": "What is EIRP and how is it calculated?",
        "keywords": ["eirp", "effective", "isotropic", "radiated", "power", "antenna", "gain", "saturation", "footprint", "contour"],
        "answer": (
            "EIRP (Effective Isotropic Radiated Power) describes how strongly a transmitter radiates in a given "
            "direction: EIRP (dBW) = transmit power at the antenna flange (dBW) + antenna gain (dBi). For a "
            "satellite, saturated EIRP is quoted per beam contour on the footprint map and falls off toward the "
            "edge of coverage, which is why the same carrier needs more earth-station power at the beam edge. "
            "For an earth station, uplink EIRP = HPA/BUC output power - waveguide/feeder loss + uplink antenna "
            "gain. Operators control uplink EIRP carefully: too little starves the link, too much can drive the "
            "transponder toward compression and raise intermodulation products for every other carrier."
        ),
    },
    {
        "id": "gt-figure-of-merit",
        "topic": "G/T figure of merit",
        "question": "What is G/T and why does it matter for an earth station?",
        "keywords": ["gt", "g/t", "figure", "merit", "antenna", "gain", "system", "noise", "temperature", "receive", "sensitivity"],
        "answer": (
            "G/T is the receive figure of merit of an earth station or satellite: antenna gain (dBi) divided by "
            "the total system noise temperature (K), expressed in dB/K. A higher G/T means a more sensitive "
            "receiving system and therefore a better downlink C/No for the same satellite EIRP. System noise "
            "temperature combines antenna noise (sky, ground spillover, rain), feeder loss and the LNB/LNA noise "
            "contribution. G/T is elevation-angle dependent: at low elevations the antenna sees more warm ground "
            "and a longer atmospheric path, so G/T drops. Link budgets use the G/T at the actual operating "
            "elevation, not the boresight brochure value."
        ),
    },
    {
        "id": "rain-fade",
        "topic": "Rain fade and mitigation",
        "question": "What is rain fade and how is it mitigated?",
        "keywords": ["rain", "fade", "attenuation", "ku", "ka", "weather", "upc", "uplink", "power", "control", "acm", "diversity", "margin"],
        "answer": (
            "Rain fade is the absorption and scattering of the RF signal by rain along the slant path. It is "
            "minor at C-band, significant at Ku-band and severe at Ka-band, and it affects uplink and downlink "
            "simultaneously but not equally (the frequencies differ). Mitigations used in teleport operations: "
            "(1) static rain margin in the link budget, sized from ITU-R rain-rate statistics for the target "
            "availability; (2) Uplink Power Control (UPC), which raises HPA power as the beacon or downlink "
            "level drops; (3) Adaptive Coding and Modulation (ACM), which trades throughput for robustness in "
            "real time; and (4) site diversity for critical Ka-band gateways, switching to a geographically "
            "separated site where the rain cell is unlikely to be present at the same time."
        ),
    },
    {
        "id": "hpa",
        "topic": "High Power Amplifiers (HPA)",
        "question": "What does an HPA do and what should an operator watch?",
        "keywords": ["hpa", "high", "power", "amplifier", "twta", "sspa", "helix", "cathode", "backoff", "saturation", "uplink"],
        "answer": (
            "The HPA is the final transmit amplifier of the earth station. It takes the low-level upconverted "
            "signal and raises it to the power needed at the antenna feed, after waveguide losses, to produce the "
            "required uplink EIRP. The two common technologies are TWTA (travelling-wave tube, high power, needs "
            "high-voltage power supplies and helix/cathode current monitoring) and SSPA (solid-state, graceful "
            "degradation, lower peak power). Operationally you watch output power, reflected power/VSWR, helix "
            "current on TWTAs, temperature and alarms, and you run multi-carrier HPAs backed off from saturation "
            "(output back-off) to keep intermodulation products acceptably low."
        ),
    },
    {
        "id": "buc",
        "topic": "Block Upconverters (BUC)",
        "question": "What is a BUC and how is it different from an HPA chain?",
        "keywords": ["buc", "block", "upconverter", "upconvertor", "lband", "if", "outdoor", "feed", "vsat"],
        "answer": (
            "A BUC (Block Upconverter) combines upconversion and power amplification in one outdoor unit, usually "
            "mounted at or near the antenna feed. It accepts an L-band IF signal (typically 950-1750 MHz) from the "
            "indoor modem, converts it to the transmit band (C, Ku or Ka) and amplifies it to anything from a few "
            "watts (VSAT) to hundreds of watts (gateway class). Compared with a traditional indoor HPA + separate "
            "upconverter chain, a BUC removes long waveguide runs and simplifies installation, at the cost of "
            "servicing an outdoor unit. BUCs need a stable 10 MHz reference and DC power, usually supplied over "
            "the same coaxial cable as the IF. Gain is typically set in 1 dB or 0.25 dB steps via a monitor and "
            "control (M&C) interface."
        ),
    },
    {
        "id": "lnb-lna",
        "topic": "LNB and LNA",
        "question": "What is the difference between an LNB and an LNA?",
        "keywords": ["lnb", "lna", "low", "noise", "amplifier", "block", "downconverter", "figure", "noise", "temperature", "receive"],
        "answer": (
            "An LNA (Low Noise Amplifier) only amplifies the received RF signal with minimal added noise; its "
            "noise figure largely sets the receive system noise temperature, so it is mounted directly at the "
            "feed. An LNB (Low Noise Block downconverter) integrates that LNA with a mixer and local oscillator "
            "that converts the whole received block down to L-band for transport over coax to the indoor receiver. "
            "Large teleports often use separate LNAs plus rack-mounted downconverters for redundancy and "
            "flexibility, while VSAT and DTH terminals almost always use an LNB. Key LNB parameters are noise "
            "figure/temperature, conversion gain, LO stability (critical for narrow carriers and higher-order "
            "modulation) and phase noise."
        ),
    },
    {
        "id": "antenna-tracking",
        "topic": "Antenna tracking",
        "question": "How does antenna tracking work and what is step-track?",
        "keywords": ["antenna", "tracking", "step", "track", "steptrack", "monopulse", "beacon", "pointing", "acu", "azimuth", "elevation"],
        "answer": (
            "A GEO satellite is not perfectly stationary: inclination and station-keeping tolerances make it trace "
            "a small figure-eight (analemma) in the sky, and a large narrow-beam antenna must follow it or accept "
            "pointing loss. The antenna control unit (ACU) offers several modes. In step-track, the ACU makes "
            "small trial movements in azimuth and elevation and keeps the direction that increases the received "
            "beacon level -- simple and common, but it momentarily degrades the signal while sampling. Monopulse "
            "tracking derives an error signal from a special feed on every beacon sample and corrects continuously, "
            "which suits large gateways. Program track (from ephemeris/TLE data) is used for LEO passes and as a "
            "fallback when the beacon is lost. Operators verify tracking by checking beacon level stability and "
            "the recorded AZ/EL movement pattern."
        ),
    },
    {
        "id": "esno-vs-ebno",
        "topic": "Es/No versus Eb/N0",
        "question": "What is the difference between Es/No and Eb/N0?",
        "keywords": ["esno", "es/no", "ebno", "eb/n0", "symbol", "bit", "energy", "spectral", "density", "threshold", "modcod"],
        "answer": (
            "Both ratios describe signal energy relative to noise spectral density, but at different reference "
            "points. Eb/N0 is energy per information bit over noise density -- it is the classic measure for "
            "comparing modulation/coding schemes because it removes the effect of data rate. Es/No is energy per "
            "symbol over noise density, which is what most modems actually measure and display. They are related "
            "by: Es/No = Eb/N0 + 10*log10(bits per symbol x code rate). So a 16APSK 3/4 carrier needs a much "
            "higher Es/No than a QPSK 1/2 carrier even at the same Eb/N0. When reading a modem screen, always "
            "confirm whether the value is Es/No, Eb/N0 or C/N, and over what bandwidth, before comparing it with "
            "the link budget or the MODCOD threshold table."
        ),
    },
    {
        "id": "modulation-fec",
        "topic": "Modulation and FEC",
        "question": "How do modulation and FEC choices trade off power and bandwidth?",
        "keywords": ["modulation", "fec", "forward", "error", "correction", "qpsk", "8psk", "16apsk", "32apsk", "code", "rate", "ldpc", "spectral", "efficiency", "modcod"],
        "answer": (
            "Modulation sets how many bits each symbol carries (QPSK 2, 8PSK 3, 16APSK 4, 32APSK 5), and FEC code "
            "rate sets what fraction of the transmitted bits are information. Higher-order modulation with a high "
            "code rate gives more bits per hertz (better bandwidth efficiency) but needs a much higher Es/No to "
            "decode (worse power efficiency), and it is less tolerant of phase noise and non-linear distortion. "
            "Lower MODCODs are the opposite: robust but spectrally wasteful. Modern standards such as DVB-S2/S2X "
            "use LDPC coding with a menu of MODCODs, and the link budget or ACM controller picks the highest "
            "MODCOD whose threshold sits comfortably below the available Es/No with margin. Rule of thumb: a "
            "power-limited link (small terminal, beam edge) favours low MODCODs; a bandwidth-limited link "
            "(expensive transponder MHz, big gateway) favours high MODCODs."
        ),
    },
    {
        "id": "acm",
        "topic": "Adaptive Coding and Modulation (ACM)",
        "question": "What is ACM and how does it help a satellite link?",
        "keywords": ["acm", "adaptive", "coding", "modulation", "dvbs2", "feedback", "channel", "conditions", "throughput", "fade"],
        "answer": (
            "ACM (Adaptive Coding and Modulation), as defined in DVB-S2/S2X, lets a link change its MODCOD in "
            "near real time to match channel conditions. The receiver measures Es/No and reports it back over a "
            "return channel; the transmitter then selects the most efficient MODCOD that still keeps a small "
            "operating margin. In clear sky the link runs a high MODCOD and maximum throughput; during rain fade "
            "it steps down to more robust MODCODs, sacrificing throughput to keep the link up instead of dropping "
            "it entirely. ACM therefore converts what would have been static rain margin into extra clear-sky "
            "capacity. It requires a two-way link, per-terminal adaptation (point-to-multipoint systems use it "
            "per receiver), and careful margin settings so the MODCOD does not oscillate during fast fades."
        ),
    },
    {
        "id": "teleport-operations",
        "topic": "Teleport operations",
        "question": "What does a teleport do and what happens there day to day?",
        "keywords": ["teleport", "gateway", "earth", "station", "operations", "facility", "services", "hosting", "uplink", "downlink"],
        "answer": (
            "A teleport is a commercial earth-station facility that connects satellites to terrestrial networks. "
            "Day to day it provides uplink and downlink services, RF hosting for customer equipment, antenna "
            "hosting, TT&C support, playout and IP/fibre backhaul. The operations floor monitors every carrier "
            "and subsystem around the clock: antenna controllers, HPAs/BUCs, converters, modems, timing and "
            "reference distribution, power (UPS and generators) and HVAC. Typical routine work includes carrier "
            "line-ups with the satellite operator, scheduled maintenance with redundancy switchover, rain-fade "
            "response, interference investigation, and change-controlled configuration work. A good teleport is "
            "engineered so any single failure -- amplifier, converter, antenna drive, power feed -- can be "
            "isolated without taking the service down."
        ),
    },
    {
        "id": "noc-escalation",
        "topic": "NOC escalation basics",
        "question": "How should a NOC handle and escalate a satellite service incident?",
        "keywords": ["noc", "network", "operations", "center", "escalation", "incident", "ticket", "troubleshooting", "sla", "severity", "outage"],
        "answer": (
            "A disciplined NOC workflow is: detect, validate, characterise, act, escalate, document. First "
            "confirm the alarm is real (check the actual carrier and customer impact, not just the monitoring "
            "flag) and open a ticket with UTC timestamps. Characterise the fault domain: is it one carrier, one "
            "antenna chain, one satellite, or site-wide? Check the obvious layers in order -- RF levels and "
            "spectrum, modem lock and Es/No, baseband/IP, power and environmental alarms. Take the pre-approved "
            "actions first (switch to the redundant chain, re-point or re-acquire, restart per procedure). "
            "Escalate to the next tier or the satellite operator when the fault is outside your control, when the "
            "procedure is exhausted, or when the SLA clock demands it -- with a clean handover: symptoms, timeline, "
            "what was already tried, and current impact. Keep the customer informed at the agreed cadence even if "
            "the update is 'still investigating'."
        ),
    },
    {
        "id": "geo-vs-leo",
        "topic": "GEO versus LEO",
        "question": "What are the main differences between GEO and LEO satellites?",
        "keywords": ["geo", "leo", "geostationary", "low", "earth", "orbit", "altitude", "latency", "coverage", "constellation", "handover", "doppler"],
        "answer": (
            "GEO satellites orbit at about 35,786 km above the equator with a period equal to Earth's rotation, "
            "so they appear fixed in the sky: one satellite covers roughly a third of the planet, antennas point "
            "once and stay, but the round-trip propagation delay is about 500-560 ms and polar coverage is poor. "
            "LEO satellites fly at roughly 300-2,000 km, circle the Earth in about 90-120 minutes and are visible "
            "from a site for only minutes per pass, so service needs a constellation of many satellites with "
            "handovers, tracking antennas or electronically steered arrays, and Doppler compensation. In return "
            "LEO gives low latency (often 20-50 ms), lower path loss (smaller terminals, less power) and true "
            "polar coverage. Operationally: GEO is a fixed-pointing, high-latency, wide-area service; LEO is a "
            "moving, scheduled, network-orchestration problem."
        ),
    },
    {
        "id": "polarisation",
        "topic": "Polarisation and cross-pol",
        "question": "Why does polarisation matter and what is cross-polarisation isolation?",
        "keywords": ["polarisation", "polarization", "linear", "circular", "horizontal", "vertical", "crosspol", "cross", "xpol", "isolation", "axial", "ratio"],
        "answer": (
            "Satellites reuse the same frequencies twice by transmitting two orthogonal polarisations -- "
            "horizontal/vertical for linear systems, or left-hand/right-hand circular. The earth station feed must "
            "match the wanted polarisation and reject the opposite one; that rejection is cross-polarisation "
            "isolation (XPI), typically required to be around 30 dB or better on axis. Poor isolation means your "
            "receiver hears the co-frequency carrier on the opposite polarisation as interference, and your "
            "transmitter pollutes the other user's carrier. During line-up, the operator peaks the feed rotation "
            "(polarisation angle) on the satellite's cross-pol null under the satellite operator's direction. "
            "Rain and ice crystals depolarise signals (ice depolarisation can occur without much attenuation), "
            "which is why cross-pol performance can degrade in weather even when levels look acceptable."
        ),
    },
    {
        "id": "frequency-bands",
        "topic": "Frequency bands (C, Ku, Ka)",
        "question": "What are the differences between C-band, Ku-band and Ka-band?",
        "keywords": ["band", "cb", "cband", "kub", "kuband", "kab", "kaband", "frequency", "ghz", "bands", "comparison"],
        "answer": (
            "The bands trade weather resilience against antenna size and available bandwidth. C-band (downlink "
            "about 3.7-4.2 GHz, uplink 5.925-6.425 GHz) has the best rain resilience and wide continental beams, "
            "but needs large antennas and shares spectrum with terrestrial services in some regions. Ku-band "
            "(downlink 10.7-12.75 GHz, uplink 13.75-14.5 GHz) allows smaller antennas and high-gain spot beams and "
            "is the workhorse for VSAT and DTH, with moderate rain fade. Ka-band (downlink roughly 17.7-21.2 GHz, "
            "uplink 27.5-31 GHz) offers the most bandwidth and very small user terminals in high-throughput "
            "satellite (HTS) multi-spot-beam designs, but rain fade is severe, so gateways use large fade margins, "
            "ACM, uplink power control and often site diversity. Choosing a band is choosing an availability "
            "versus capacity operating point."
        ),
    },
    {
        "id": "intermodulation-backoff",
        "topic": "Intermodulation and back-off",
        "question": "What is intermodulation and why do amplifiers run with back-off?",
        "keywords": ["intermodulation", "intermod", "imd", "backoff", "back", "off", "obo", "saturation", "nonlinear", "compression", "multicarrier", "multi", "carrier"],
        "answer": (
            "When two or more carriers pass through a non-linear amplifier (HPA or satellite transponder), they "
            "mix and create intermodulation products -- spurious signals at sum and difference frequencies that "
            "fall in-band and raise the noise floor for everyone sharing the amplifier. The closer the amplifier "
            "runs to saturation, the worse the products. Operators therefore run multi-carrier amplifiers with "
            "output back-off (OBO): typically a few dB below saturated power, trading raw power for linearity. "
            "The link budget must use the backed-off operating point, not the saturated datasheet power. Symptoms "
            "of insufficient back-off are a rising noise floor and degraded C/N on all carriers in the chain when "
            "total power increases, even though each individual carrier looks correctly set."
        ),
    },
    {
        "id": "carrier-monitoring-spectrum",
        "topic": "Carrier monitoring and spectrum analysis",
        "question": "How is a spectrum analyser used in satellite operations?",
        "keywords": ["spectrum", "analyser", "analyzer", "carrier", "monitoring", "rbw", "vbw", "noise", "floor", "interference", "measurement"],
        "answer": (
            "The spectrum analyser is the NOC's primary RF diagnostic tool: it shows carriers, noise floor, "
            "spurious signals and interference in the frequency domain. Basic discipline matters: set the reference "
            "level so the carrier is below compression, choose span to cover the carrier plus its neighbours, and "
            "set RBW narrow enough to separate adjacent carriers and measure C/N accurately (remembering that "
            "measured noise scales with RBW, so C/N figures must be normalised to the carrier bandwidth). Common "
            "tasks are verifying carrier centre frequency and level against the transmission plan, measuring "
            "occupied bandwidth and shoulder attenuation, checking cross-pol nulls, hunting interference "
            "(comparing the wanted carrier's shape against known interferer signatures), and confirming a carrier "
            "is truly off air before maintenance. Automated carrier monitoring systems extend this with continuous "
            "measurement and alarm thresholds per carrier."
        ),
    },
    {
        "id": "interference",
        "topic": "RF interference handling",
        "question": "What are the common causes of satellite interference and how is it handled?",
        "keywords": ["interference", "rfi", "adjacent", "crosspol", "carrier", "unauthorised", "unauthorized", "geolocation", "mitigation"],
        "answer": (
            "Most interference is accidental and operational, not hostile. The common causes are: mis-pointed or "
            "mis-configured uplinks (wrong frequency, power or polarisation), adjacent-carrier and adjacent-"
            "satellite interference from small antennas with wide sidelobes, cross-pol leakage from a poorly "
            "aligned feed, faulty equipment generating spurious emissions, and occasional unauthorised carriers. "
            "The NOC response is to characterise the interferer (centre frequency, bandwidth, level variation, "
            "modulation if identifiable), confirm it is not generated inside your own station, and report it to "
            "the satellite operator with spectrum plots and UTC times. Operators can identify the source using "
            "carrier ID (DVB-CID) embedded in many uplinks, and persistent cases are located with satellite "
            "geolocation (TDOA/FDOA from two satellites). Never try to 'overpower' interference by raising your "
            "own power without the operator's instruction -- that usually makes the shared resource worse."
        ),
    },
    {
        "id": "redundancy-protection",
        "topic": "Redundancy and protection switching",
        "question": "How does redundancy work in an earth station?",
        "keywords": ["redundancy", "redundant", "protection", "switching", "1:1", "1+1", "failover", "switchover", "standby", "chain"],
        "answer": (
            "Earth stations protect critical chains with redundant equipment in 1:1 (one standby per online unit) "
            "or 1:N configurations. HPAs, BUCs, LNBs, converters and modems are paired through transfer switches "
            "(waveguide or coaxial) under the control of a redundancy controller that watches alarms and output "
            "levels. A good design switches automatically on failure, alarms clearly, and -- just as importantly "
            "-- is tested: standby units that are never exercised have a habit of being faulty when needed, so "
            "teleports schedule periodic redundancy switch tests and pre-maintenance switchovers. Remember that "
            "redundancy only covers the duplicated segment: antennas, power feeds and the common reference "
            "distribution are frequent single points of failure unless specifically engineered otherwise."
        ),
    },
    {
        "id": "beacon-tracking-receiver",
        "topic": "Beacon receivers",
        "question": "What is a satellite beacon and what does a beacon receiver do?",
        "keywords": ["beacon", "receiver", "tracking", "cw", "reference", "level", "agc", "downlink", "monitoring"],
        "answer": (
            "A beacon is an unmodulated (CW) or simply modulated reference carrier transmitted by the satellite at "
            "a published frequency and EIRP. The earth station's beacon receiver locks to it and produces a DC "
            "voltage or digital reading proportional to received level. That single measurement drives several "
            "functions: antenna step-track/monopulse steering (peak the beacon), uplink power control (beacon "
            "drop implies downlink fade, used as a proxy for path conditions), rain-fade logging, and general "
            "downlink health monitoring. Beacon receiver settings -- bandwidth, averaging and alarm thresholds -- "
            "matter: too little averaging makes the antenna hunt in noise, too much makes tracking sluggish and "
            "masks fast fades."
        ),
    },
    {
        "id": "site-diversity",
        "topic": "Site diversity",
        "question": "What is site diversity and when is it used?",
        "keywords": ["site", "diversity", "gateway", "switching", "rain", "cells", "separation", "availability", "ka"],
        "answer": (
            "Site diversity uses two (or more) geographically separated earth stations connected by terrestrial "
            "fibre, so that when rain fade at one site exceeds a threshold, traffic is switched to the other site "
            "where the weather is statistically likely to be clear. Rain cells are localised -- a few kilometres "
            "to a few tens of kilometres -- so separations of roughly 20-50 km give strong diversity gain. It is "
            "mainly used for Ka-band (and Q/V-band) gateway stations whose availability targets cannot be met with "
            "fade margin and ACM alone. The engineering challenges are hitless or fast switching, keeping the two "
            "sites' configurations synchronised, and deciding the switching criteria so the system does not flap "
            "between sites in marginal weather."
        ),
    },
    {
        "id": "doppler-leo",
        "topic": "Doppler in LEO systems",
        "question": "Why is Doppler shift a problem for LEO satellites and how is it handled?",
        "keywords": ["doppler", "leo", "frequency", "shift", "pass", "velocity", "compensation", "tracking", "ephemeris"],
        "answer": (
            "A LEO satellite approaches and recedes from the earth station at up to about 7.5 km/s, so the "
            "received carrier is shifted up in frequency as it approaches and down as it recedes -- at Ku/Ka-band "
            "the total swing across a pass can be hundreds of kilohertz, with the fastest rate of change at "
            "closest approach. Receivers must either track this sweep (wide acquisition range, AFC) or the system "
            "pre-compensates: the satellite's position and velocity from ephemeris data predict the Doppler curve "
            "for each pass, and the modem or converter tunes accordingly. Doppler also affects timing and, in "
            "some systems, ranging. GEO links have negligible Doppler by comparison, which is one reason their "
            "receivers can use much narrower loop bandwidths."
        ),
    },
    {
        "id": "latency",
        "topic": "Latency by orbit",
        "question": "How much latency do GEO, MEO and LEO links have?",
        "keywords": ["latency", "delay", "propagation", "round", "trip", "rtt", "geo", "meo", "leo", "ping", "milliseconds"],
        "answer": (
            "Propagation delay is set by geometry and the speed of light. A GEO hop (earth station up to the "
            "satellite and back down) travels about 72,000 km, giving roughly 240 ms one-way for the space segment "
            "and a typical end-to-end round-trip time of 500-600 ms once processing and terrestrial tails are "
            "included -- noticeable on voice and interactive applications, and the reason TCP acceleration/PEP is "
            "common on GEO VSAT links. MEO systems (around 8,000 km) land near 100-150 ms round trip. LEO systems "
            "(300-2,000 km) achieve roughly 20-50 ms, comparable to terrestrial fibre on long routes. Latency is a "
            "physics constraint, not an equipment quality issue: no amplifier or modem can shorten the path."
        ),
    },
    {
        "id": "transponder-basics",
        "topic": "Transponders and bandwidth",
        "question": "What is a satellite transponder and how is its capacity shared?",
        "keywords": ["transponder", "bandwidth", "mhz", "bent", "pipe", "channel", "twta", "gain", "capacity", "leasing"],
        "answer": (
            "A transponder is the satellite payload channel that receives an uplink band, amplifies it, converts "
            "it to the downlink frequency and retransmits it. A classic bent-pipe transponder is typically 36 MHz "
            "wide (some are 27, 54 or 72 MHz) with its own TWTA, gain steps and telemetry-controlled settings. "
            "Capacity is leased as bandwidth (MHz) and constrained by power: many small carriers share one "
            "transponder under the operator's transmission plan, each with an allocated centre frequency, "
            "bandwidth and maximum EIRP density. Modern digital payloads and HTS spot beams add flexible channel "
            "routing and power pooling, but the operating discipline is the same: stay inside your allocated "
            "bandwidth and power, because exceeding either degrades every other user of the same transponder."
        ),
    },
    {
        "id": "lineup-access",
        "topic": "Carrier line-up and satellite access",
        "question": "What happens during a carrier line-up with a satellite operator?",
        "keywords": ["line", "up", "lineup", "access", "procedure", "carrier", "test", "operator", "authorisation", "authorization", "cw"],
        "answer": (
            "Before a new or changed carrier may transmit, it goes through the satellite operator's access "
            "procedure. In a typical line-up the earth station contacts the operator's access centre, confirms the "
            "booking (satellite, transponder, frequency, bandwidth, polarisation), and brings up a low-power CW "
            "carrier on instruction. The operator verifies centre frequency, measures the cross-pol null while "
            "the station adjusts feed rotation, checks EIRP and spectral shape, then authorises ramping to the "
            "planned modulated carrier parameters. Transmitting without authorisation, on the wrong polarisation "
            "or above the agreed power is a serious operational breach -- it can interfere with other customers "
            "and, in the worst case, with an adjacent satellite. The same discipline applies when ceasing "
            "transmission: inform the operator and confirm the carrier is off."
        ),
    },
]

TOPICS = [entry["topic"] for entry in ENTRIES]
