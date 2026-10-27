---
type: doc
title: "A21-Output-Interfaces-231128"
doc_kind: 명세서
version: ""
doc_date: 2026-08-07
status: 현행
project: ""
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\초음파\\A21-Output-Interfaces-231128.pdf"
sha256: "d4d3b4771958"
size_mb: 7.69
tags: [문서]
conversion: OCR
conversion_tool: "tesseract kor+eng"
converted_chars: 30823
---
# A21-Output-Interfaces-231128

> [!info] 원본 파일
> - 현행: [[03_개발/HW/문서/원본/A21-Output-Interfaces-231128.pdf]]

## 본문

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Output Format

Uart Automatic Output Description

>     Uart Controlled Output Description

Pwm Output Description

>    Description Of Switch Output

RS485 Output Description

oO    Modbus Protocol Description

110 Output Description

「 기

_. CAN Output instructions

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

1. UART automatic output description
(1) Output pin definition

으니 빼 | 빼베 000 | 00

a
Processing value and real-time value
output selection

Remarks: (1) Lead wire, pin function and output mode of product model correspond one-to-one, and

cannot coexist with other output modes.

(2) UART communication description

When the trigger input lead "RX" is suspended or input high level, the module outputs according to the
processed value, the data is more stable, and the response time is 100-500ms;when the input is low
level, the module outputs according to the real-time value, and the response time is 100-170ms(Note:
"RX" level detection is detected only valid within 800ms of power, and no level detection will be done
after)

LED light indicator: ranging 1 time red light flashing 1 time.

(3) UART Output format

Frame header                                         Fixed to OXFF                                              1byte

High 8 bits of distance data                              1616

1 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

(4) UART output example

Note: The checksum only retains the lower 8 bits of the accumulated value;
SUM =(Frame header+ Data_H+ Data_L)&0x00FF

=(OXFF + 0X07 + OXA1)&0x00FF

=0XA7;

Distance value= Data_H*256+ Data_L=0X07A1;

Converted to decimal is equal to 1953;

When the parameter value of modbus register 0x0209 is 0x00, the unit is mm, indicates that the
currently measured distance value is 1953 mm;

When the parameter value of modbus register 0x0209 is 0x01, the unit is us, indicates that the currently
measured distance echo time value is 1953us, divide this value by 5./5 to get a distance value in mm
units =1953/5.75=340mm

2. Description of UART controlled output
(1) Definition of output leads

때

Remarks: (1) Lead wire, pin function and output mode of product model correspond one-to-one, and
cannot coexist with other output modes.

(2) UART communication description

When the trigger input lead "RX" receives a trigger pulse with a falling edge or any serial port data, the
falling edge will trigger the module to work once, and the output lead "TX" will output one measurement
data. The trigger cycle of the module must be greater than 150ms.

When the trigger pulse of the "RX" foot is not received for more than 5 seconds, the module goes
dormant with the lowest power consumption. When the "RX" trigger pulse is received while dormant,
it awakens the work immediately, but the response time increases by 12ms than when not dormant.

2 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

(3) Timing diagram

내4]
|

|
RX

Note: T1 >T2+15ms; T2=8~140ms; measured in

|
|
|
ee ae            non dormant mode.

(4) UART Output format

a | 0 99999 0000 | 1벼.
es 0 0 99990 00000 | 때

(5) UART output example

Note: The checksum only retains the lower 8 bits of the accumulated value;

SUM =(Frame header+ Data_H+ Data_L)&0x00FF

=(OXFF + 0X07 + OXA1)&0x00FF

=0XA7;

Distance value= Data_H*256+ Data_L=0X0/A1;

Converted to decimal is equal to 1953;

When the parameter value of modbus register 0x0209 is Ox0OFY, the unit is mm, indicates that the that
the currently measured distance value is 1953 mm;

3 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

When the parameter value of modbus register 0x0209 is 0x01, the unit is us, indicates that the currently
measured distance echo time value is 1953us, divide this value by 5.75 to get a distance value in mm
units =1953/5.75=340mm

3. PWM output description
(1) Definition of output leads

a

ee

Remarks: (1) Lead wire, pin function and output mode of product model correspond one-to-one, and

cannot coexist with other output modes.

(2) Description of PWM trigger

When the trigger input lead "RX" receives a trigger pulse with a falling edge or any serial port data, the
falling edge will trigger the module to work once, and the output lead "TX" will output one measurement
data. The trigger cycle of the module must be greater than 70175.

When the trigger pulse of the "RX" foot is not received for more than 5 seconds, the module goes
dormant with the lowest power consumption. When the "RX" trigger pulse is received while dormant,
it awakens the work immediately, but the response time increases by 12ms than when not dormant.
LED light indicator: ranging 1 time red light flashing 1 time.

(3) Timing Diagram
RX

|

|

|
TX

Note: T1=5~8ms (measured in non dormant mode) ; T2=0.18~30ms(PWM high-level pulse width
time); a pulse width of 10us was detected for the output of the same frequency interference.

4 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

(4) Calculation method

Formula: S=T*V/2 (S is the distance value, T is the PWM high-level pulse width time, and V is the sound
propagation speed in the air).

Under normal temperature, the sound velocity V is 348M/S, and the formula can be simplified to get
S= T/57.5 (the distance 5 is in centimeters and the time T is in microseconds).

Example: When the PWM high-level pulse width time T3 of the output lead "TX" is 10000us,

S= T/57.5=10000/57.5=173.9(cm), which means that the currently measured distance value is 173.9
cm.

4. Description of switch output
(1) Definition of output leads

Ground

Processing value and real-time value                     1
output selection Communication receiving              (1)

Remarks: (1) Lead wire, pin function and output mode of product model correspond one-to-one, and

cannot coexist with other output modes.

(2) Job description

The module will set a threshold value at the factory, the default is 1.5 meters. The module performs
distance measurement every 130ms(scale grade 5).

To improve stability, when the factory default module RX lead is suspended or the high level is input,
the module outputs according to the processing value, If the target distance is less than the threshold
value for 15 consecutive times, the TX lead output is high level, that is, the response time is about 2S;
If the target distance is less than the threshold value for 25 consecutive times, the TX lead output is
low level, that is, the retention time is about 3.25. When the RX lead is input at low level, the module
outputs it at real-time values, with a response time of about 0.4s and a retention time of about 0.6s.
Both the threshold and the output polarity parameters can be set, if the output polarity is positive
output(0x01),when the detected distance value of the target is less than the set threshold value, the
output is at a high level,when the detected distance value is greater than the set threshold, the output
is at a low level. With a negative output(0x00), the level logic is reserved.(Note:RX lead level detection
is only effective within 800ms of power-up,and no level detection will be done after that. The module
TX lead only outputs high and low level signals and has no driving capability. If there are special
requirements that need to change threshold or other settings, special instructions are required when
purchasing.)

LED light indicator: ranging 1 time red light flashing 1 time.
2 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

(3) Set the threshold value and output polarity

(1) Communication line connection
Connect the RX and TX of the module leads to the TXD and RXD of the host side,serial port
communication is available.

(2) Communication serial port setting

Only set valid during the module power on (within 800ms after the power on), 100 ms interval, the
instructions are repeatedly sent, until the module responds.

(3) Modify the threshold data format
The user machine is the host machine equipment, and this module is the slave equipment.

Host sent:
values               values

values
Fixed to OXFB | Fixed to 0X85   1 byte   success: OX00   1 byte
fail: OXO1

Note: checksum = (frame header + command code + High threshold values + Low threshold values +
Status bit) & OxOOFF

Example 1:

Host : FB 05 03 E8 EB(checksum=(0XFB+0X05+0X03+0XE8)&0X00FF=0XEB)

Slave : FB 85 03 E8 00 6B

Indicates that the setting is successful, set the switch distance to1000mm.

Slave respond:

Threshold setting range: 30~5000mm

(4)Modify the switch volume polarity data format

The user machine is the host machine equipment, and this module is the slave equipment.
Host sent

6 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

0x00: negative output, Output
:                       :                                  low level below threshold;
Fixed to OXFB | Fixed to 0X06               0x01: positive output, Output
high level below threshold
Slave respond:

.          .              High level: 0※×071|6840ㅇ6ㅇ55: OX00
Fixed to OXFB | Fixed to OX86 oe level : OXO0| fail: OX01

Note : checksum = (frame header + command code + output polarity + status bit)&0x00FF

Example 1:

Host : FB 06 00 01 02(checksum=(0XFB+0X06+0X00+0X01)&0X00FF=0X02)

Slave : FB 86 00 01 00 82

Indicate that the setting is successful, when the module is set to detect an object, the"TX" lead output
high level, and the "RX" lead output low level.

Example 2:

Host : FB 06 00 00 01(checksum=(0XFB+0X06+0X00+0X00)&0X00FF=0X01)

Slave : FB 86 00 00 00 81

Indicate that the setting is successful, when the module is set to detect an object, the"TX" lead output
low level, and the "RX" lead output high level.

5. RS485 output description

LED light indicator: ranging 1 time red light flashing 1 time.

(1) RS485 output leads definition

에 | | 0 빼뻐 00 000

poe       485Communication anti-phase terminal         Pa
ㄷㄷ     485 Communication in the same terminal       ㄷㄷ

7 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Remarks: (1) Lead wire, pin function and output mode of product model correspond one-to-one, and
cannot coexist with other output modes.

(2) RS485 interface parameters

(3) RS485 interface protocol

Adopt the Modbus protocol, please refer to the“Modbus protocol specfication’ chapter.

6. Modbus protocol description

UART controlled. PWM controlled, switch output only supports the serial port Modbus protocol
withion 800ms. UART automatic. RS485 output mode does not have this limitation, sustainable
communication after power-up.

(1) The Modbus protocol parameters

(2) The Modbus protocol format

The user machine is the host machine equipment, and this module is the slave equipment.
Host sent(read):

Slave response(Read):

8 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Host sent(write):

Slave response(write):

(3) The Modbus register

Register data for high bytes in front and low bytes in back.
(1) Modbus register table 1

according to range)

After receiving the instruction, the module starts raging
Read-only| 0x0101 | Real-time | Unsigned,| once, and outputs the real-time distance value, unit:
mm, response time is about 15~140ms(difference
according to range)
 Tempera | Unsigned Unit: 0.1°C, Resolution: 0.5°C, response time is
about 5~140ms(difference according to range)

After receiving the instruction, the module starts raging
|       Unsigned   once, and outputs the real-time echo time, unit: us, this
Read-only} Ox010A |Echo time| 7 모교" | value is divided by 5.75 to obtain a distance value in
mm unit, response time is about 5~140ms(difference
according to range)

Note :The response time is measured in 0.5~5 meters, shorter the range and faster the response
time.

Start raging after receiving instruction, output distance
Read-only| 0x0100      ing Unsigned,| value after the algorithm processing unit: mm,
response time is about 190~750ms(difference

9 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

(2) Modbus register table 1

Unsigned, | "ange: 0x01~0xFE(default 0x01), OxFF is the
Read-write| 0x0200  ee   sean   broadcast address

Serial port baud rate(default 115200), unit: bps
, effective immediately after setting, baud rate
Unsigned,      corresponding to register value is as follows:
6689.00106| 0004204 100001000| PPT         0x0002:4800, 0x0003:9600, 0x0004:14400,

0x0005:19200, 0x0006:38400, 0x0007:57600,

0x0008:76800, 0x0009:115200

0x01: positive output, less than the threshold value
and output high(default)

Set the
Read-writel 0x0206 | switch | Unsigned,| Set the switch threshold value,unit: mm, range: 30
threshold] 7 6bit      ~5000mm, only the switch mode is valid
value

The angle level can be set to level 1~4,(default level
4): the larger the level, the greater the detection angle,
the more sensitive the induction, and the smaller the
opposite.
：         |        1-Single angle about 50°, double-angle horizontal
Read-write| 0x0208  나가 제빵 Unsigned,  angle about 50°, Vertical angle about 65°;
2-Single angle about 55°, double-angle horizontal
angle about 55°, Vertical angle about /0°;
3-Single angle about 65°, double-angle horizontal

Set the switch output polarity, only the switch mode is
Switch         valid;
Read-write| 0x0205 | output | Unsigned,| 9,99: negative output, less than the threshold value
polarity       16bit | and output low

angle about 60°, Vertical angle about /5°;
4-Single angle about 70", double-angle horizontal
angle about 65°, Vertical angle about 90°;

Controlled / automatic output protocol distance value
Output    Unsigned,   unit,0x00-mm, 0x01-us(This value is divided by 5.75
Read-write| 0x0209    distance                to obtain a distance value in mm units),

aaa         Effective only for the UART automatic and UART
controlled modes

10 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR
(2) Modbus register table 1

The power noise reduction level is 1 to 5 (the default is
1) to be suitable for different power supply scenarios;
The higher the level, the greater the noise suppression
                      Power | Unsigned,| and the overall angle will also be affected, and the
Read-write) 0021       noise        16bit | higher the level, the more affected.Description of the
reduction
evel                      different levels:
]-Suitable for battery-powered occasions;
2-Suitable for occasions with a certain high-frequency
noise like USB power supply;
3-Suitable for longer distance USB power supply
occasions;
4-Suitable for the occasion of switching power supply;
9-Suitable for switching power supply, environmental
interference complex occasions, generally not
recommended to use;

Distance measurement range level 1~5(the default is 5)

, range scope:

|l-about 50cm, Real-time value response time 15~

80ms, Processing value response time 190~500ms;

2-about 150cm, Real-time value response time 20~

90ms, Processing value response time 230~550ms;
Scale | Unsigned, |3-about 250cm, Real-time value response time 25~

Read-write| 0x021F      grade                 100ms, Processing value response time 250~600ms

4-about 350cm, Real-time value response time 35~
110ms, Processing value response time 280~650ms
about 500cm, Real-time value response time 40~
140ms, Processing value response time 320~/50ms

(4) Modbus communication example

Example 1: read the processing data

Host: 010301000001 85 F6é

Slave: 01 03 02 02 F2 38 Al

instruction: The sensor address is 0x01, The processing distance value is Ox02F2, Convert toa
decimal into 754mm.

11 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Example2: read the real-time data

Host: 010301010001 04 36

Slave : 0103 02 02 EF F8 A8

instruction: The sensor address is 0x01, The real-time distance value is Ox02EF, Convert to a
decimal into 751mm.

Example3: read the temperature data

Host : [가림] 01 24 36

Slave : 01 03 02 01 20 88 09

instruction: The sensor address is 0x01, The real-time temperature value is 0x012C, Converttoa
decimal into 30.0°C.

Example 4: modify the slave address

Host: [가림] 05 48 71

Slave : 010602 00 00 05 48 71

instruction: The sensor address was modified from 0x01 to 0x05.

Example 5: read the baud rate

Host : 0103 02 010001 D472

Slave: 0103 02 00 03 F8 45

instruction: Read the port rate, the read baud rate is: 9600bps

Example 6: set the baud rate

Host : 01 06 02 01 00 03 99 B3

Slave : 010602010003 99 83
instruction: set the baud rate to 9600bps

7. 116 Output Description

(1) Definition of output leads

a | 때때 000 000

es

12 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

(2) IIC module parameters

This module is a slave equipment and supports multiple parallel connections. Communication line SDA
and SCK need the user externally parallels the pull-up resistor, the recommended size range is: 3K~
10K

Communication level: equal to VCC

Communication rate: 10~100kbit/s

Broadcast address : 0x00

Default address : OxES8

The 8-bit slave address described in this paper is obtained from the /-bit address, for example, the
corresponding /-bit address of OxE8 is expressed as 0x/4.

Users can modify the address to any one of the 20 addresses: OxDO, 0xD2, 03104, 0xD6, 0xD8, OxDA,
OxDC, 0xDE, OxE0, OxE2, 0xE4, OxE6, OxE8, OxEA, OxEC, OxEE, OxF8, OxFA, OxFC, OxFE.

LED indication: Range measurement 1 time red light flashing 1 time, 0x04~0x07 register parameters
can be saved by power down after setting, the blue LED will illuminate for a short period of time after a

successful modification.

(3) WC timing diagram

(1) read 1 byte of data
Note :The blue part above the sequence is the signal generated by the slave, and the red part below the

sequence is the signal generated by the host.

SDA
SCk     1  4
START
Thi tie Hh      ey FF ce Hh Hit        Thi ti Hh           EMMF 1
(2) read two bytes of data, high eight in the anterior and lower eight in the posterior
0       0          QO «sa (H)    36k MCHEE (L)
a       ion Vm cm Oc Vo OO       oy  /
START     9 =      ACK START     1 Me      sk      ack STOP
Thit 갖품베바     구간 te Heh      Thi vit He ht         EBLELO     ERLES |

(3) write 1 bvte of data

SDA

epee

SCK        1, fa\-- fs

START
0

Thi t 갓품배바                     가 0 air SLE

13 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Note :When the communication rate exceeds 40 k bit/s, a 20us delay is increased after the descending
edge of the ninth SCK clock (after the ACK position)

(4) IIC register

Register data for high bytes in front and low bytes in back.
(1) 110 register table 1

0x00    0030   Unsigned,| Module software version number identification
Reetsanly  ~0x01 | identification | 16011

Output the real-time distance value, output the
real-time distance value,decide the output unit
according to trigger instruction, the data has mm
Read-only} Ox02    Distance value} Unsigned,| and us unit:
~0x03                                          It is recommended that the distance value be
read above the trigger ranging after delaying the
corresponding time

|      8-bit slave device address, default 0xE8,0x00 is
Read-write| 0x05 |Slave address} Unsigned | broadcast address;
int, 8bit | any one of the 20 set addresses can be written into
: OxDO, OxD2, OxD4, OxD6, OxD8, OxDA, OxDC, OxDE,
OxE0, OxE2, OxE4, OxE6, OxE8, OxEA, OxEC, OxEE,
OxF8, OxFA, OxFC, OxFE

Power noise reduction level (default is 1) is suitable
for different power supply scenarios; the higher the
level, the greater the noise suppression, and the
measured object with a small signal may not be
detected. Different levels indicate:
]-Suitable for battery-powered occasions;
Readaentel - 02006      Power noise    Unsigned  2-Suitable for USB power supply and other

|                        occasions with a certain high-frequency noise;
3-Suitable for longer distance USB power supply
occasions;
4-Suitable for the occasion of switching power
supply;
9-Suitable for switching power supply,
environmental interference complex occasions,
generally not recommended to use

14 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

The angle level can be set to level 1~4,(default level
4); the larger the level, the greater the detection
angle, the more sensitive the induction, and the
smaller the opposite.
1-Single angle about 40°, double-angle horizontal
angle about 45°, Vertical angle about 60°;
gues         2-Single angle about 45°, double-angle horizontal

Reac-write) 0x07     Angle level   riled  angle about 50°, Vertical angle about 65°;

:           3-Single angle about 55°, double-angle horizontal
angle about 55°, Vertical angle about /0°;
4-Single angle about 65°, double-angle horizontal
angle about 65°, Vertical angle about 80°;

Read-only    Ox0A temperature | Signed | Unit : 0.1°C, resolution: 0.5°C, Read after trigger
~0x0B                       int, 16bit | ranging
Write-only| 0x10        instruction           |           Please see table 2 for instructions
control       |

(2) 110 register table 2, control instruction

at] | tt
Specified ranging range is range level 1 (about
Trigger       50cm), returning mm unit distance value;
Write-only; 0x10          OxBD        the range | Measurement takes 15~80ms; please read the
once          distance value after ranging completion, early
reading 0x02 register will answer OxFFFF
Trigger      Specified ranging range is range level 2(about
Write-only| 0x10          OxBC         the range | 150cm), returning mm unit distance value;
once          measurement takes about 20~90 ms
Trigger      Specified ranging range is range level 3(about
Write-only| 0x10          OxB8         the range | 150cm), returning mm unit distance value;
once           measurement takes about 25~100 ms

15 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Trigger      Specified ranging range is range level 4(about
Write-only| 0x10          OxB4        the range | 350cm), returning mm unit distance value;
once            measurement takes about 35~~110ms
Trigger      Specified ranging range is range level 5(about
Write-only| 0x10          0xBO        the range | 500cm), returning mm unit distance value;
once            measurement takes about 40~140ms

Trigger       Specified as scale grade 2(about 150cm),
Write-only| 0x10          Ox0A        the range | returning us unit echo time value; measurement
once          takes about 115 ms
Trigger       Specified as scale grade 3(about 250cm),
Write-only; 0x10          Ox0F         the range | returning us unit echo time value; measurement
once          takes about 20~90ms
Trigger       Specified as scale grade 4(about 350cm),
Write-only| 0x10          OxB2        the range | returning us unit echo time value; measurement
once           takes about 35~110ms
Trigger      Specified as scale grade 5(about 500cm),
Write-only| 0x10          0xB9         the range    returning us unit echo time value; measurement
0          takes about 40~140ms
Restart                                 .         ㅣ                     =
—                                                           The slave restarts immediately after receiving the

(5) Communication example
Example 1: Read the module software version number, the operation step is:

The module is identified by the software version number as 0x0001.

Specified ranging range is range level 1 (about
Trigger       50cm), returning us unit echo time value, divided
Write-only; 0x10                          the range    this value by 5.75 to obtain the mm unit distance
once          value;Measurement takes 15~80ms; please read
the distance value after ranging completion, early
reading 0x02 register will answer OxFFFF

Example 2: The trigger module is ranging at a 5 meter range and reads the real-time distance value,
the operation step is:

() Send the trigger ranging instructions:

16 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Delay wait fos50ms
(2)Read the distance value:

The real-time distance value is OxO4E9, convert to a decimal into 125/mm

Example 3: Host modifies the module IIC address, the operation step is:

Original address 0xE8(write)    | 0s    New address 0xD0

The module is changed from the original address 0xE8 to the new address 0xDO, which is saved and
takes effect, the blue LED will illuminate for a short period of time after the successful setting.

Example 4: Modify the module detection angle, the operation step is:

The module was modified from the detection angle level to level 4.

8. CAN Output instructions
(1) Output pin definition

a

a
CANL                     CAN communication lead L               Poa
CANH                     CAN communication lead H              ㄷㄷ

(2) CAN Communication parameters

Default 250Kbps
standard fame] ata fame      (can be modified        0x0520+slave address, oe
by instruction)             default is 0x0521

This module is a controlled instruction response mode, which supports multiple parallel CAN buses .
working current: =1/mA
Standby current: =14mA

17 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

(3) CAN protocol data zone format

The CAN standard communication data area is up to 8 bytes, which varies according to the number
of different data area bytes of the instruction. The data format is modified according to the modbus
protocol. The user machine is the host machine, and this module is the slave machine controlled device.

     Slave address         Slave address         Slave address        Slave address
ㄷㄷ         FC 0x03                 FC 0x83                 FC 0x06                FC 0x86

Note: The number of registers for reading is fixed 10 0x0001.

(4) CAN Communication register
Register data for high bytes in front and low bytes in back.
(1)Register table 1

Read-only, 0x0000 | Software | Unsigned    Module software version number, hex values
Release |int, 16bit

Start raging after receiving instruction, output

Processin| Unsigned |distance value after the algorithm processing unit:

Read-only) 0x0100  -g value |int, 16bit |mm, response time is about 190~750ms(difference
according to range)

After receiving the instruction, the module starts

Real-time! Unsianed |raging once, and outputs the real-time distance

Read-only) 0x0101       int, pe value, unit: mm, response time is about 15~
140ms(difference according to range)

emperatu Signed int | Unit: 0.1°C, Resolution: 0.5°C, response time is

Read-only; 0x0102                                    about 5~140ms(difference according to range)

18 PAGE

Read-only} Ox010A |Echo time

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

After receiving the instruction, the module starts raging
once, and outputs the real-time echo time, unit: us, this
Unsigned | value is divided by 5.75 to obtain a distance value in

int, 16bit | mm unit, response time is about 5~140ms(difference

according to range)

Note :The response time is measured in 0.5~~5 meters, shorter the range and faster the response

time.

(2)register table 2

Authority
Read-write Ox0200

Read-write O0x0208

Read-write Ox020A

Read-write Ox021A

Function

Slave
address

Detection

CAN
baud rate

Power
noise
reduction
level

Data type

Unsigned
int, 16bit

Unsigned
int, 16bit

Unsigned
int, 16bit

Unsigned
int, 16bit

Instruction

Range: 0x01~0xFE(default 0x01), OxFF is the
broadcast address"0x0520+slave address" gets the
CAN ID, and if the slave address is 0x01, the CAN ID
is 0x0521

The angle level can be set to level 1~4,(default level
4); the larger the level, the greater the detection angle,
the more sensitive the induction, and the smaller the
opposite.

1-Single angle about 40°, double-angle horizontal
angle about 45°, Vertical angle about 60°;

2-Single angle about 45°, double-angle horizontal
angle about 50°, Vertical angle about 65°;

3-Single angle about 55°, double-angle horizontal
angle about 55°, Vertical angle about 70°;

4-Single angle about 65°, double-angle horizontal
angle about 65°, Vertical angle about 80°;

CAN output mode only; default 0x06,250kbps;
0x04-100Kbps, 0x05-125Kbps, 0x06-250Kbps,
Ox07-500Kbps, 0x08-1Mbps

The power noise reduction level is 1 to 5 (the default is
1) to be suitable for different power supply scenarios;
The higher the level, the greater the noise suppression,
and the overall angle will also be affected, and the
higher the level, the more affected.Description of

the different levels:1-Suitable for battery-powered
occasions; 2-Suitable for occasions with a certain
high-frequency noise like USB power supply;3-Suitable
for longer distance USB power supply occasions

; 4-Suitable for the occasion of switching power
supply; 5-Suitable for switching power supply,
environmental interference complex occasions,
generally not recommended to use;

19 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Distance measurement range level 1~5(the default is
5), range scope:

1-about 50cm, Real-time value response time 15~
80ms, Processing value response time 190~500ms

2-about 150cm, Real-time value response time 20~
90ms, Processing value response time 230~550ms

Read-write 0x021F        Scale | Unsigned

d      int, 16bit   3-about 250cm, Real-time value response time 25~
eters! fe    100ms, Processing value response time 250~600ms

4-about 350cm, Real-time value response time 35~
110ms, Processing value response time 280~650ms

about 500cm, Real-time value response time 40~
140ms, Processing value response time 320~750ms

After the success of the parameter settings, blue LED lights up for a short period of time.

(5) CAN communication example

Example 1: Read the processing data

Host sent, CANID: 0x0521, data zone: 010301000001

Slave response, CANID: 0x0521, data zone: 01 83 02 02 F2

Note: The module slave address is 0x01, processing distance value is 0x02F2, Convert to a decimal
into /54mm.

Example2: Read the real-time data

Host sent, CANID: 0x0521, data zone: 010301010001

Slave response, CANID: 0x0521, data zone: 01 83 02 02 EF

Note: The module slave address is 0x01, real-time distance value 15 OxO2EF, Convert to a decimal
into /51mm.

Example3: Read the temperature data

Host sent, CAN ID: 0x0524, data zone: 0403 01 02 00 01

Slave response, CANID: 0x0524, data zone: 04 83 0201 2C

Note: The module slave address is 0x04, the real-time temperature value is 0x012C, converted to
decimal into 30.0°C.

20 PAGE

ULTRASONIC SENSOR ONE-STOP INTEGRATOR

Example 4: Modify the slave address

Host sent, CAN ID: 0x0521, data zone: 010602000005

Slave response, CANID: 0x0521, data zone: 018602000005

Note: The module slave address is modified from 0x01 to 0x05. The new address will be used for the
next communication, with a corresponding CAN ID of 0x0525.

Example 5: Read Angle Level

Host sent, CAN ID: 0x0525, data zone: 05 03 02 08 00 01

Slave response, CANID: 0x0525, data zone: 05 83 02 00 03

Note: The module slave address is 0x05, the read angle level is level 3

Example 6: Set the range level

Host sent, CAN ID: 0x0525, data zone: 050602 1F 00 03

Slave response, CANID: 0x0525, datazone: 05 8602 1F 0003

Note : The module slave address is 0x05, set the range level is level 3, and the range is about 250cm.

21 PAGE
