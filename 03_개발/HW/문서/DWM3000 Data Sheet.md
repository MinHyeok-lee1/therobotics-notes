---
type: doc
title: "DWM3000 Data Sheet"
doc_kind: 데이터시트
version: ""
doc_date: 2026-08-07
status: 현행
project: ""
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\UWB\\DWM3000 Data Sheet.pdf"
sha256: "6e3b299b9d4e"
size_mb: 1.02
tags: [문서]
---
# DWM3000 Data Sheet

> [!info] 원본 파일
> - 현행: [[03_개발/HW/문서/원본/DWM3000 Data Sheet.pdf]]

## 목차
- 1 of 27 www.qorvo.com
- 6.8 Mbps.
- 1 2 1 3
- 24 Pin 23 x 13 mm side castellated package
- 2 of 27 www.qorvo.com
- 1 Overview ..............................................................3
- 4.1 Nominal Operating Conditions ..........................................13
- 1.1 DWM3000 Functional Description ..................................... 3
- 4.2 DC Characteristics ...........................................................13
- 1.2 DWM3000 Power Up ........................................................ 3
- 4.3 Receiver AC Characteristics.............................................14
- 1.3 SPI Host Interface............................................................. 5
- 4.4 Reference Clock AC Characteristics .................................14
- 1.3.1 SPI Timing Parameters .............................................. 5
- 4.4.1 Reference Frequency ............................................... 14
- 1.3.2 SPI Operating Modes ................................................. 6
- 4.5 Transmitter AC Characteristics .........................................14
- 1.3.3 SPI Transaction Formatting ........................................ 7
- 4.6 Absolute Maximum Ratings ..............................................15
- 1.5 Always-On (AON) Memory ................................................ 8
- 6 Application Information ...................................... 19
- 1.6 One-Time Programmable (OTP) Memory .......................... 8
- 6.1 Application Board Layout Guidelines ................................19
- 1.7 Interrupts and Device Status ............................................. 8
- 6.2 Application Circuit Diagram ..............................................20
- 6.3 GPIO and SPI I/O Internal Pull Up / Down ........................20
- 2 DWM3000 Calibration ...........................................9
- 7 Package Information .......................................... 21
- 2.1 Crystal Oscillator Trim ....................................................... 9
- 7.1 Module Drawings .............................................................21
- 2.2 Transmitter Calibration ...................................................... 9
- 7.2 Module Land Pattern ........................................................22
- 2.3 Antenna Delay Calibration ................................................. 9
- 7.3 Module Marking Information .............................................22
- 3.2 Pin Descriptions ...............................................................11

> [!quote]- 원문 텍스트 (자동 추출, 검색용)
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 1 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> Product Overview
> The Qorvo® DWM3000 is a fully integrated Ultra-Wideband
> (UWB) transceiver module based on the Qorvo® DW3110 IC.
> It integrates antenna, all RF circuitry, power management and
> clock circuitry in one module simplifying integration. It can be
> used in 2-way ranging or TDoA location systems to locate assets
> to a precision of 10 cm and supports data rates of up to
> 6.8 Mbps.
> The DWM3000 is designed to be compliant to the FiRa™ PHY
> and MAC specifications enabling interoperability with other
> FiRa™ compliant devices.
> Functional Block Diagram
> W
> V
> V
> E X T O N
> A K E U P
> R ST n
> G P IO 7
> V D D 1
> D D 3 V 3
> D D 3 V 3
> V S S
> 1
> 2
> 3
> 4
> 5
> 6
> 7
> 8
> 9
> 6OIPG
> D C -D
> 1 0
> 5OIPG
> C
> V D
> V D
> V D
> 1 1
> 4OIPG
> D
> D
> D
> 1
> 2
> 3
> C e ra m ic
> U W B
> a n te n n a
> R
> D W 3 1 1 0
> E X T O N
> 1 2 1 3
> 3 2
> O O
> I I P P
> G G
> 1
> 1OIPG
> 4
> xta
> 1 5
> 0OIPG
> l
> 1
> SSV
> 6
> 2
> 2
> 2
> 2
> 2
> 1
> 1
> 1
> 4
> 3
> 2
> 1
> 0
> 9
> 8
> 7
> V S S
> V S S
> IR Q
> V S S
> S P IC
> S P IM
> S P IM
> S P IC
> LK
> IS O
> O SI
> Sn
> 24 Pin 23 x 13 mm side castellated package
> Key Features
> • IEEE 802.15.4-2015 and IEEE 802.15.4z BPRF compliant
> • Fully aligned with FiRa™ PHY, MAC and certification
> development
> • Supports UWB Channels 5 (6.5 GHz) and 9 (8 GHz)
> • Programmable transmitter output power
> • Fully coherent receiver for maximum range and accuracy
> • Designed to comply with FCC & ETSI UWB spectral masks
> • Supply voltage VDD3V3: 2.5 V – 3.6 V
> VDD1: 1.62 V – 3.6 V
> • Low power consumption
> • Data rates of 850 kbps, 6.8 Mbps
> • Maximum packet length of 1023 bytes for high data
> throughput applications
> • Integrated MAC support features
> • SPI interface to host processor
> • Pin and pitch compatible with the DWM1000
> Applications
> • Precision real time location systems (RTLS) using two-way
> ranging or TDoA schemes in a variety of markets.
> • Location aware wireless sensor networks (WSNs)
> Ordering Information
> PART NUMBER DESCRIPTION
> DWM3000SB 5 pcs bag
> Top View
> DWM3000SQ 25 pcs bag
> DWM3000SR 100 pcs on a 7’’ reel
> DWM3000TR13 500 pcs on a 13’’ reel
> DWM3000EVB Evaluation board
> 
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 2 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> Table of Contents
> 1 Overview ..............................................................3
> 4.1 Nominal Operating Conditions ..........................................13
> 1.1 DWM3000 Functional Description ..................................... 3
> 4.2 DC Characteristics ...........................................................13
> 1.2 DWM3000 Power Up ........................................................ 3
> 4.3 Receiver AC Characteristics.............................................14
> 1.3 SPI Host Interface............................................................. 5
> 4.4 Reference Clock AC Characteristics .................................14
> 1.3.1 SPI Timing Parameters .............................................. 5
> 4.4.1 Reference Frequency ............................................... 14
> 1.3.2 SPI Operating Modes ................................................. 6
> 4.5 Transmitter AC Characteristics .........................................14
> 1.3.3 SPI Transaction Formatting ........................................ 7
> 4.6 Absolute Maximum Ratings ..............................................15
> 1.4 General Purpose Input Output (GPIO) ............................... 8 5 Antenna Performance ......................................... 16
> 1.5 Always-On (AON) Memory ................................................ 8
> 6 Application Information ...................................... 19
> 1.6 One-Time Programmable (OTP) Memory .......................... 8
> 6.1 Application Board Layout Guidelines ................................19
> 1.7 Interrupts and Device Status ............................................. 8
> 6.2 Application Circuit Diagram ..............................................20
> 1.8 MAC ................................................................................. 8
> 6.3 GPIO and SPI I/O Internal Pull Up / Down ........................20
> 2 DWM3000 Calibration ...........................................9
> 7 Package Information .......................................... 21
> 2.1 Crystal Oscillator Trim ....................................................... 9
> 7.1 Module Drawings .............................................................21
> 2.2 Transmitter Calibration ...................................................... 9
> 7.2 Module Land Pattern ........................................................22
> 2.3 Antenna Delay Calibration ................................................. 9
> 7.3 Module Marking Information .............................................22
> 3 DWM3000 Pin Connections................................. 10 7.4 Module Solder Profile .......................................................23
> 3.1 Pin Numbering .................................................................10 7.5 Tape and Reel Information ...............................................24
> 3.2 Pin Descriptions ...............................................................11
> 8 Glossary ............................................................. 25
> 4 Electrical Specifications ..................................... 13
> 9 Revision History ................................................. 26
> 10 Further Information ............................................ 26
> List of Figures
> Figure 1: Timing diagram for cold start POR ................4 Figure 10: Application Board Keep-Out Areas ........... 19
> Figure 2: Timing diagram for warm start ......................4 Figure 11: Example DWM3000 Application Circuit ..... 20
> Figure 3: SPI Timing Diagram.......................................5 Figure 12: SPI and GPIO Pull Up / Down .................... 20
> Figure 4: SPI Detailed Timing Diagram.........................5 Figure 13: Module Package Size (mm) ....................... 21
> Figure 5: DW3000 SPIPHA=0 Transfer Protocol ...........6 Figure 14: Module Land Pattern (units: mm) .............. 22
> Figure 6: DW3000 SPIPHA=1 Transfer Protocol ...........7 Figure 15: Module Marking Information...................... 22
> Figure 7: SPI Command Formatting .............................7 Figure 16: DWM3000 Module Solder Profile ............... 23
> Figure 8: DWM3000 Pin Diagram ................................ 10 Figure 17: Module Carrier Dimension (mm) ................ 24
> Figure 9: Carrier Board Dimensions and Radiation Figure 18: Module Tape Carrier Dimension (mm) ....... 24
> Pattern Planes .............................................. 16
> List of Tables
> Table 1: SPI Timing Parameters ...................................6 Table 8: DWM3000 Transmitter AC Characteristics .... 14
> Table 2: DWM3000 Pin Functions ............................... 11 Table 9: DWM3000 Absolute Maximum Ratings ......... 15
> Table 3: Explanation of Abbreviations ....................... 12 Table 10 Antenna Radiation Patterns - Channel 5 ...... 17
> Table 4: DWM3000 Operating Conditions ................... 13 Table 11 Antenna Radiation Patterns - Channel 9 ...... 18
> Table 5: DWM3000 DC Characteristics ....................... 13 Table 12: Glossary of Terms ...................................... 25
> Table 6: DWM3000 Receiver AC Characteristics ........ 14
> Table 7: Reference Clock AC Characteristics ............. 14
> 
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 3 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> 1 Overview
> The DWM3000 module is an IEEE 802.15.4-2011 and IEEE 802.15.4z (BPRF mode) UWB implementation. RF components, Qorvo
> DW3110 UWB transceiver, and other components reside on-module. DWM3000 enables cost effective and reduced complexity
> integration of UWB communications and ranging features, greatly accelerating design implementation.
> 1.1 DWM3000 Functional Description
> The DW3110 on-board the DWM3000 is a fully integrated low-power, single chip CMOS RF transceiver IC. The DWM3000 module
> requires no RF design as the antenna and associated analog and RF components are on the module.
> The module contains an on-board 38.4 MHz reference crystal. The crystal has been trimmed in production to reduce the initial
> frequency error to approximately 2 ppm, using the DW3110 IC’s internal on-chip crystal trimming circuit, see section 2.1.
> Always-On (AON) memory can be used to retain DWM3000 configuration data during the lowest power operational states when the on-chip
> voltage regulators are disabled. This data is uploaded and downloaded automatically. Use of DWM3000 AON memory is configurable.
> The on-chip voltage and temperature monitors allow the host to read the voltage on the VDD1 pin and the internal die temperature
> information from the DW3110.
> See the DW3000 datasheet for more detailed information on device functionality, electrical specifications, and typical performance.
> 1.2 DWM3000 Power Up
> DWM3000 is designed such that it can be powered in a number of different configurations depending on the application. These options
> are described below. Figure 1 shows the power up sequence when external power sources are applied. The power supply design
> should ensure that VDD2a/b and VDD3 are stable less than 10 ms after VDD1 (3.3 V) comes up, otherwise a device reset is required.
> When the external power source is applied to the DWM3000 for the first time (cold power up), the internal Power On Reset (POR)
> circuit compares the externally applied supply voltage (VDD1) to an internal power-on threshold (approximately 1.5 V), and once this
> threshold is passed, the AON block is released from reset and the external device enable pin EXTON is asserted.
> Then the VDD2a/b and VDD3 supplies are monitored and once they are above the required voltage as specified in the datasheet (2.2 V
> and 1.4 V respectively), the fast RC oscillator (FAST_RC) and crystal (XTAL Oscillator) will come on within 500 µs and 1 ms respectively.
> The DWM3000 digital core will be held in reset until the crystal oscillator is stable. Once the digital reset is de-asserted the digital core
> wakes up and enters the INIT_RC state, (see Figure 1 and Figure 2). Then once the configurations stored in AON and OTP have been
> restored (into the configuration registers) the device will enter IDLE_RC. Then the host can set the AINIT2IDLE configuration bit in
> SEQ_CTRL and the IC will enable the CLKPLL and wait for it to lock before entering the IDLE_PLL state.
> 
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 4 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> Figure 1: Timing diagram for cold start POR
> VDD1
> R O PORn/RSTn
> P
> EXTON
> s
> y
> lp
> ro
> ta
> r
> VDD2/VDD3
> pa
> u S p m VDD2/VDD3 OK
> o
> C
> sro
> ta
> Fast Oscillator
> llic
> s
> XTAL Oscillator
> <1 ms
> O
> e DIG State OFF WAKEUP INIT_RC IDLE_RC IDLE_PLL
> ro
> C la
> tig
> iD HOST IRQ
> S
> S
> a
> P
> m
> I m
> p
> o
> le
> d
> G
> e
> PIOs 5&6 to set
> O
> ~
> T
> 7
> P
> 0
> b
> µ
> o
> s
> o t H
> al
> o
> lo
> s
> w
> t i
> e
> n
> d
> te
> @
> rr u
> 3
> p
> 8
> t
> M
> (S
> H
> PI
> z )
> comms
> ACTIVE States
> AON Power up
> (INIT_RC, IDLE_RC, IDLE_PLL, TX, RX)
> Figure 2: Timing diagram for warm start
> 
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 5 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> 1.3 SPI Host Interface
> The host interface to DWM3000 is a 4-wire SPI-compatible slave. The assertion of SPICSn low by the SPI master indicates the
> beginning of a transaction.
> The SPI interface is used to read and write registers in the DW3110 device. All data and address transfers on the SPI are most
> significant bit first. All address bytes are transmitted with MSB first, and all data is transmitted commencing with lowest addressed byte.
> • Assertion low of SPICSn initializes transaction.
> • De-assertion high of SPICSn ends the SPI transaction.
> • The device supports direct and per-byte sub-addressing access to the full register space.
> • Efficient block data reading / writing is allowed. Continuous, long transactions can be carried out while the addressed location
> is auto incremented on the DW3110 side.
> The SPIMISO I/O is required to go open-drain when SPICSn is de-asserted, to allow interoperation with other slaves on the SPI bus. SPI
> daisy chaining is not supported. This is the mode where the MISO, MOSI lines are passed through a device when it is not chip selected.
> 1.3.1 SPI Timing Parameters
> The SPI slave complies with the Motorola SPI protocol within the constraints of the timing parameters listed in Table 1 and illustrated in
> Figure 3 and Figure 4.
> S
> S
> S
> S
> P
> P
> P IC S n
> P IC LK
> IM IS O
> IM O S I
> t7
> B it 7
> 7
> B it 6
> 6
> B it 5
> 5
> B it 4
> 4
> B it 3
> 3
> B it 2
> 2
> B it 1
> 1
> B it 0
> 0
> t5
> B it 7
> 7
> B it 6
> 6
> B it 5
> 5
> B it 4
> 4
> B it 3
> 3
> B it 2
> 2
> B it 1
> 1
> B it 0
> 0
> t8
> t6
> t9
> B it 7
> 7
> B it 6
> 6
> B it 5
> 5
> Figure 3: SPI Timing Diagram
> SPICSn
> SPICLK
> SPIMISO Bit 7 Bit 6 Bit 5
> SPIMOSI 7 6 5
> t3 t4
> t1 t2
> Figure 4: SPI Detailed Timing Diagram
> 
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 6 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> Table 1: SPI Timing Parameters
> Parameter Min. Typ. Max. Unit Description
> t1 3 ns SPI select asserted low to valid slave output data.
> t2 3 ns SPICLK low to valid slave output data.
> t3 14 ns Master data setup time.
> t4 2 ns Master data hold time.
> t5 27 ns LSB last byte to MSB next byte.
> t6 3 ns SPICSn de-asserted high to MISO tristate.
> t7 14 ns Start time; time from select asserted to first SPICLK.
> t8 24 ns Last SPICLK to SPICSn de-asserted.
> t9 24 ns Idle time between consecutive accesses.
> t10 38 MHz SPI CLK Fmax @1.8 V VDD1, 25C, SPI mode 0.
> 1.3.2 SPI Operating Modes
> Both clock polarities (SPIPOL=0/1) and phases (SPIPHA=0/1) are supported, as defined in the Motorola SPI protocol. The DW3110
> transfer protocols for each SPIPOL and SPIPHA setting are given in Figure 5 and Figure 6.
> C N y u c m le b er, # 1 2 3 4 5 6 7 8 9 8*N b u y m te b s er of
> SPIPOL=0, SPIPHA=0
> SPICLK
> SPIPOL=1, SPIPHA=0
> SPICLK
> SPICSn
> SPIMISO z MSB 6 5 4 3 2 1 LSB MSB LSB X Z
> SPIMOSI z MSB 6 5 4 3 2 1 LSB MSB LSB X Z
> Figure 5: DW3000 SPIPHA=0 Transfer Protocol
> 
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 7 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> Figure 6: DW3000 SPIPHA=1 Transfer Protocol
> 1.3.3 SPI Transaction Formatting
> The SPI command structure allows for 4 different types of SPI command:
> 1. Fast, single byte commands. Up to 32 unique commands such as “TX now”, “TX/RX Off”.
> 2. Fast addressed mode. Allowing for read and write addressing to 32 master addresses. This command structure is padded by a
> trailing bit to allow the SPI address decoder time to fetch any read data. The length of the read is determined by the length of
> the SPI transaction.
> 3. Full addressed mode. Allowing for read and write addressing to 32 master addresses and up to 128-byte offset addressing.
> This command structure is padded by a trailing bit to allow the SPI address decoder time to fetch any read data. The length of
> the read or write is determined by the length of the SPI transaction.
> 4. Masked write transaction. These are intended to simplify read-modify-write operations by allowing the host to write to an
> address and apply a set, clear or toggle mask to 1, 2, or 4 bytes. The SPI command decoder then carries out the required
> read-modify-write instructions internally.
> Bit count
> 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23
> MSB byte0 LSB MSB byte1 LSB
> R / D 1 8 6 / Mode bits (M1, M0):
> WR ADD
> 01= W
> 0
> R
> 0
> :
> =
> A N
> RD
> D
> /
> /
> W
> OR
> R
> 8-bit
> Fast 10 = WR: AND/OR 16-bit
> command 1 0 Fast Command 1 11 = WR: AND/OR 32-bit
> transaction
> Short addressed 1/ 0 byte0[5:1] 0 X octet data
> transaction 0 5-bit base address
> byte0[0]
> sub-address [6] M1 M0
> Full
> addressed 1/ byte0[5:1] byte1[7:2]
> transaction 0 1 5-bit base address sub-address [5:0] 0 0 X octet data
> 1 1
> byte0[5:1] byte1[7:2]
> 0 1 1 octet AND mask 1 octet OR mask
> 5-bit base address sub-address [5:0]
> Masked write byte0[5:1] byte1[7:2]
> 1 1 1 0 2 octet AND mask 2 octet OR mask
> transaction 5-bit base address sub-address [5:0]
> 1 1
> byte0[5:1] byte1[6:0]
> 1 1 4 octet AND mask 4 octet OR mask
> 5-bit base address 7-bit sub-address
> Figure 7: SPI Command Formatting
> CN
> S
> S
> S
> S
> S
> S
> S
> ycle um ber, #
> P IP O L=0, S
> P IC LK
> P IP O L=1, S
> P IC LK
> P IC S n
> P IM IS O
> P IM O S I
> P
> P
> IP H
> IP H
> z
> z
> A
> A
> =1
> =1
> X
> X
> 1
> M
> M
> SB
> SB
> 2
> 6
> 6
> 3
> 5
> 5
> 4
> 4
> 4
> 5
> 3
> 3
> 6
> 2
> 2
> 7
> 1
> 1
> 8
> LSB
> LSB
> 9
> M
> M
> SB
> SB
> 8*N um ber of bytes
> LSB
> LSB
> Z
> Z
> 
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 8 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> 1.4 General Purpose Input Output (GPIO)
> The DWM3000 provides 8 configurable pins.
> On reset, all GPIO pins default to input. GPIO inputs, when appropriately configured, are capable of generating interrupts to the host
> processor via the IRQ signal.
> See DW3000 datasheet and DW3000 user manual for full details of the configuration and use of the GPIO lines.
> 1.5 Always-On (AON) Memory
> Configuration retention in lowest power states is enabled in DWM3000 by provision of an Always-On (AON) memory array with a
> separate power supply, VDD1. The DWM3000 may be configured to upload its configuration to AON before entering a low-power state
> and to download the configuration when waking up from the low–power state.
> 1.6 One-Time Programmable (OTP) Memory
> The DWM3000 contains a 128x32-bit user programmable OTP memory that is used to store per chip calibration information.
> 1.7 Interrupts and Device Status
> DWM3000 has a number of interrupt events that can be configured to drive the IRQ output pin. The default IRQ pin polarity is active
> high. A number of status registers are provided in the system to monitor and report data of interest. See DW3000 user manual for a full
> description of system interrupts and their configuration and of status registers.
> 1.8 MAC
> A number of MAC features are implemented including CRC generation, CRC checking and receive frame filtering. See the DW3000
> datasheet and DW3000 user manual for full details.
> 
> DWM3000
> IEEE 802.15.4-z UWB Transceiver Module
> DWM3000 Data Sheet Rev B, May 2021
> 9 of 27 www.qorvo.com
> Subject to change without notice | All rights reserved
> ®
> 2 DWM3000 Calibration
> Depending on the end-use applications and the system design, DWM3000 settings may need to be tuned. To help with this tuning a
> number of built-in functions such as continuous wave TX and continuous frame transmission can be enabled. See the DW3000 user
> manual for further details.
> The DWM3000 has crystal oscillator trimmed during module production but no transmit power or antenna delay calibration.
> 2.1 Crystal Oscillator Trim
> DWM3000 modules are calibrated at production at room temperature to minimise initial frequency error to reduce carrier frequency
> offset between modules and thus improve receiver sensitivity. The calibration carried out at module production will trim the initial
> frequency offset to less than 2 ppm, typically.
> 2.2 Transmitter Calibration
> In order to maximize range, DWM3000 transmit power spectral density (PSD) should be set to the maximum allowable for the
> geographic region in which it will be used. For most regions this is -41.3 dBm/ MHz.
> As the module contains an integrated antenna, the transmit power can only be measured over the air. The Effective Isotropic Radiated
> Power (EIRP) must be measured, and the power level adjusted to ensure compliance with applicable regulations.
> The DWM3000 provides the facility to adjust the transmit power in coarse and fine steps; 2 dB and 0.5 dB nominally. It also provides
> the ability to adjust the spectral bandwidth. These adjustments can be used to maximize transmit power whilst meeting regulatory
> spectral mask.
> If required, transmit calibration should be carried out on a per DWM3000 module basis, see DW3000 user manual for full details.
> 2.3 Antenna Delay Calibration
> In order to measure rang
> [이하 생략: 전체 44083자]
