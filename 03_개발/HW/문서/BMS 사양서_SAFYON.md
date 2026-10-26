---
type: doc
title: "BMS 사양서_SAFYON"
doc_kind: 사양서
version: ""
doc_date: 2026-10-20
status: 현행
project: ""
original_path: "C:\\Users\\ryan\\Downloads\\BMS 사양서_SAFYON.pdf"
sha256: "f4bf4152c7ec"
size_mb: 1.25
tags: [문서]
conversion: 완전
conversion_tool: "markitdown"
converted_chars: 54124
---
# BMS 사양서_SAFYON

> [!info] 원본 파일
> - 현행: [[03_개발/HW/문서/원본/BMS 사양서_SAFYON.pdf]]

## 본문

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
产品规格承认书
ProductSpecificationApproval
|     |     | 智能板4~8兼串80~100A |     |     | 同口带均衡 |     |     |
| --- | --- | --------------- | --- | --- | ----- | --- | --- |
产品名称（ProductName）：
SmartBMS4~8S80~100ACommonPortWithBalance
产品型号（ProductNumber）：
DL-R08AK-TZJ
客 户 名（CustomerName）：
客户料号（CustomerP/N）：
|                    | 送样日期 |     |     | 版次      |     |     | 文件编号        |
| ------------------ | ---- | --- | --- | ------- | --- | --- | ----------- |
| SampleDeliveryDate |      |     |     | Version |     |     | DocumentNo. |
A2
| 编制(Prepared |     |     | 核准(Approved) |     |     |     | 审核(Audit) |
| ----------- | --- | --- | ------------ | --- | --- | --- | --------- |
by)
|      | Liu Wei         |       |          | WH   | Yang         |            | FG Yang |
| ---- | --------------- | ----- | -------- | ---- | ------------ | ---------- | ------- |
|      |                 | 客户确认栏 | Customer |      | Confirmation | Column     |         |
| 确认意见 | Confirmopinion： |       |          |      |              |            |         |
|      |                 |       |          | 客户签章 | Customer     | signature: |         |
日期
Date:
注意（Notice）：
1.收到样机确认OK后请及时回签，7天内没有回签及问题反馈，我司默认客户测试合格；规格书中的图片为通用
机型图片，可能与送样样机有差异，此份规格书达锂电子保留最终解释权.AfterreceivingtheprototypetoconfirmOK,
pleasesignbackinatimelymanner,within7dayswithoutsigningbackandproblemfeedback,ourdefaultcustomertest
qualified;specificationsinthepictureforthegeneralmodelpicture,maybedifferentfromthedeliveryoftheprototype,
thisspecificationbytheDongguanDalyElectronicsCo.
2.客户批量前，请在规格书中签字回传，并说明详细功能说明，我司才安排批量.Beforethecustomerbatches,please
signthespecificationandreturnit,andexplainthedetailedfunctiondescription,andourcompanywillarrangethe
batch.
| 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 |     |     |     |     | 电话：0769-82822953 |     |     |
| --------------------------- | --- | --- | --- | --- | ---------------- | --- | --- |
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
|     |     |     |     | 第 1 页 | 共 17 页 |     |     |
| --- | --- | --- | --- | ----- | ------ | --- | --- |

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
目录
1. 简介 (Introduction)...........................................................................................................................................................3
2. 产品概述及特点(ProductOverviewandFeatures)..........................................................................................................3
3. 基础规格(Basicspecification)............................................................................................................................................3
4. 技术参数 (TechnicalParameters).....................................................................................................................................4
4.1. 充放电及均衡 Charging&DischargingWithPassiveEqualization......................................................................4
4.2. 单体电压保护Single cell voltage Protection........................................................................................4
4.3. 总压保护TotalVoltageProtection.........................................................................................................................5
4.4. 充电过流保护Chargingover-CurrentProtection..................................................................................................6
4.5. 放电过流保护 DischargingOver-CurrentProtection...........................................................................................6
4.6. 短路保护ShortCircuitProtection..........................................................................................................................7
4.7. 外部温度保护 TemperatureProtection................................................................................................................7
4.8.MOS温度保护 MOSTemperatureProtection.........................................................................................................8
4.9. 压差告警VoltageDifferenceAlarm........................................................................................................................8
4.10. 温差告警TemperatureDifferenceAlarm..............................................................................................................9
4.11. 热失控 Thermalrunaway.....................................................................................................................................9
4.12. 性能参数ReliabilityParameter.............................................................................................................................9
5. 通信说明(CommunicationDescription)..........................................................................................................................10
5.1.UART通讯..............................................................................................................................................................10
5.2.RS485通讯(选配optional)....................................................................................................................................10
5.3.CAN通讯(选配optional).......................................................................................................................................11
5.4. 蜂鸣器逻辑 Buzzerlogic.....................................................................................................................................11
5.5. 指示灯逻辑 Indicatorlightlogic..........................................................................................................................11
5.6. 钥匙开关逻辑 Keyswitchlogic............................................................................................................................11
6. 辅助参数..........................................................................................................................................................................11
7. 上位机说明(PCMasterDescription)...............................................................................................................................12
8. 保护板尺寸图(DimensionalDrawingReference)...........................................................................................................12
9. 接口定义(InterfaceDefinition)........................................................................................................................................13
9.1. 接口引脚说明 Interfacepininstructions...........................................................................................................13
9.2. 主要线材说明 Descriptionofmainwires...........................................................................................................14
10. 接线使用说明及APP下载 (WiringinstructionsandAPPdownloads)......................................................................15
11. 保修(Warranty)..............................................................................................................................................................15
12. 注意事项(Precautions)..................................................................................................................................................15
13. 特别说明(SpecialNote).................................................................................................................................................16
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 2 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
1. 简介 (Introduction)
随着锂电池在锂电行业的广泛应用，对电池管理系统也提出了高性能、高可靠性及高性价比等要求。本产品
是专门针对锂电池设计的 BMS，它能够实时采集、处理和存储电池组在使用过程中的信息数据，保证电池组
的安全性、可用性和稳定性。
With the wide application of lithium batteries in the lithium industry, the battery management system also puts
forward the requirements of high performance, high reliability and high cost-effective. This product is specially
designed for lithium battery BMS, it can real-time acquisition, processing and storage of battery pack information
dataintheprocessofuse,toensurethesafety,availabilityandstabilityofthebatterypack.
2. 产品概述及特点(ProductOverviewandFeatures)
 使用专业大电流走线设计及工艺，能经受超大电流冲击
Usingprofessionalhigh-currenttracedesignandtechnology,itcanwithstandtheimpactofultra-largecurrent
 具有防尘、防震、防挤压等防护功能
dustproof,shockproof,anti-squeezingandotherprotectivefunctions
 有完整的过充、过放、过流、短路、均衡功能
Therearecompleteovercharge,over-discharge,over-current,shortcircuit,equalizationfunctions
 采用集成化的设计，将采集、管理、通信等功能集成于一体
Theintegrateddesignintegratesacquisition,management,communicationandotherfunctionsintoone
 具有通讯功能，可通过上位机对过充、过放、过流、充放电过流、均衡、过温、欠温、休眠、容量等参数进
行设置
Withcommunicationfunction,parameterssuchasovercharge,over-discharge,over-current,charge-discharge
over-current,equalization,over-temperature,under-temperature,sleep,capacityandotherparameterscanbe
setthroughthehostcomputer
3. 基础规格(Basicspecification)
指标 参数 备注
Index Specification Remarks
电池组类型 三元、铁锂、钛酸锂
Batterypacktype NCM、LFP、LTO
三元（NCM)：4~7S
电池组串数
铁锂(LFP)：4~8S
Numberofbatterystrings
钛酸锂(LTO)：6~8S
单体采样电压范围
1.5V-4.9V
Cellsamplingvoltagerange
工作电压范围
＞10V
Operatingvoltagerange
均衡方式 被动均衡
Balancemethod PassiveBalance
≤40mA；
工作功耗 注：该电流为常压且无外设配件下 空载状态
Workingpowerconsumption Note:Regularvoltageandnoperipheralaccessories； IdleState
<1.5mA；
蓝牙常开，平均功耗
休眠功耗
注：该电流为常压且无外设配件下 Bluetoothalwayson,
Sleepcurrent
Note:Regularvoltageandnoperipheralaccessories； averagepowerconsumption
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 3 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
<100uA；
空载状态
|     |     | 关机模式功耗 | 注：该电流为常压且无外设配件下 |     |     |     |     |     |     |
| --- | --- | ------ | --------------- | --- | --- | --- | --- | --- | --- |
IdleState
Note:Regularvoltageandnoperipheralaccessories；
产品重量
180±10g
Productweight
|     |     |     |     | 长*宽*高 | ：125*65*14（mm） |     |     |     |     |
| --- | --- | --- | --- | ----- | -------------- | --- | --- | --- | --- |
产品尺寸
|     |                       | Productsize | Length*Width*Height：125*65*14（mm） |       |        |        |        |     |        |
| --- | --------------------- | ----------- | --------------------------------- | ----- | ------ | ------ | ------ | --- | ------ |
|     | 预充大小（uF）Prechargesize |             |                                   | 4700 | 10000 | 22000 | 33000 |     | 并25R电阻 |
|     |                       | 并联限流功能      |                                   |       |        |        |        |     | 最大电流   |
1A
| 4.  | 技术参数 | (TechnicalParameters) |     |     |     |     |     |     |     |
| --- | ---- | --------------------- | --- | --- | --- | --- | --- | --- | --- |
充放电及均衡
|     |     | 4.1. | Charging&DischargingWithPassiveEqualization |     |     |     |     |     |     |
| --- | --- | ---- | ------------------------------------------- | --- | --- | --- | --- | --- | --- |
默认参数
|     |     | 检测内容 |     |     |     |     |     | 单位Unit | 备注Remark |
| --- | --- | ---- | --- | --- | --- | --- | --- | ------ | -------- |
Testcontent
Defaultparameters
| 放电  | Discharge | 额定放电电流 | RatedDischargeCurrent |     |     |     | 80/100 | A   |     |
| --- | --------- | ------ | --------------------- | --- | --- | --- | ------ | --- | --- |
| 充电  |           | 额定充电电流 |                       |     |     |     |        |     |     |
|     | charge    |        | RatedChargecurrent    |     |     |     | 80/100 | A   |     |
三元（NCM)：3.9
|     |     | 均衡开启电压               |     |     |     |     |             |     | 可设置      |
| --- | --- | -------------------- | --- | --- | --- | --- | ----------- | --- | -------- |
|     |     |                      |     |     |     |     | 铁锂(LFP)：3.4 | V   |          |
|     |     | BalancedStartVoltage |     |     |     |     |             |     | CanBeSet |
钛酸锂(LTO)：2.4
|        |     | 均衡开启压差                           |     |     |     |     |         |     | 可设置      |
| ------ | --- | -------------------------------- | --- | --- | --- | --- | ------- | --- | -------- |
| 被动均衡功能 |     |                                  |     |     |     |     | ≥50 ≥20 | mV  |          |
|        |     | BalancedOpeningVoltageDifference |     |     |     |     |         |     | CanBeSet |
Passive
均衡电流
| Equalization |     |     |     |     |     |     | 100±30 | mA  |     |
| ------------ | --- | --- | --- | --- | --- | --- | ------ | --- | --- |
BalanceCurrent
均衡开启条件为同时满足以下两个条件:
Balancedstartwhenbothofthefollowingconditionsaremet:
|     |     | 1、达到设定的均衡开启压差 |     | Reachthesetbalancedstartvoltage |     |     |     |     |     |
| --- | --- | ------------- | --- | ------------------------------- | --- | --- | --- | --- | --- |
2、达到设定的均衡开启电压 Thehighestvoltagereachesthesetbalancedstartvoltagedifference.
|                             |     |        | 4.2.单体电压保护Single |     | cell             | voltage | Protection  |      |     |
| --------------------------- | --- | ------ | ---------------- | --- | ---------------- | ------- | ----------- | ---- | --- |
|                             |     | 电压保护参数 |                  |     |                  |         | 电池类型Battery | Type |     |
| 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 |     |        |                  |     | 电话：0769-82822953 |         |             |      |     |
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
|     |     |     |     | 第 4 | 页 共 17 | 页   |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
|     | Voltage | Protection |     | parameters |     |        |     |       |     |        |
| --- | ------- | ---------- | --- | ---------- | --- | ------ | --- | ----- | --- | ------ |
|     |         |            |     |            |     | 三元 NCM |     | 铁锂LFP |     | 钛酸锂LTO |
单体过压一级告警（V）
|     |             |              |     |         |           | 4.15±0.05 | 3.65±0.05 |     |     | 2.65±0.05 |
| --- | ----------- | ------------ | --- | ------- | --------- | --------- | --------- | --- | --- | --------- |
|     | Single cell | over-voltage |     | level 1 | alarm (V) |           |           |     |     |           |
单体过压一级告警恢复（V）
|     |                          |     |       |         |              | 4.05±0.05 | 3.55±0.05 |     |     | 2.55±0.05 |
| --- | ------------------------ | --- | ----- | ------- | ------------ | --------- | --------- | --- | --- | --------- |
|     | Single cell over-voltage |     | level | 1 alarm | recovery (V) |           |           |     |     |           |
单体过压一级延时
1±0.8s
|     | Single cell | over-voltage |     | Level | 1 delay |     |     |     |     |     |
| --- | ----------- | ------------ | --- | ----- | ------- | --- | --- | --- | --- | --- |
单体过压二级保护（V）
|     |             |              |       |              |     | 4.25±0.05 | 3.75±0.05 |     |     | 2.70±0.05 |
| --- | ----------- | ------------ | ----- | ------------ | --- | --------- | --------- | --- | --- | --------- |
|     | Single cell | over-voltage | level | 2 protection | (V) |           |           |     |     |           |
单体过压二级保护恢复（V）
|        |                   |     |         |            |              | 4.15±0.05 | 3.65±0.05 |     |     | 2.65±0.05 |
| ------ | ----------------- | --- | ------- | ---------- | ------------ | --------- | --------- | --- | --- | --------- |
| Single | cell over-voltage |     | level 2 | protection | recovery (V) |           |           |     |     |           |
单体过压二级保护延时
1±0.8s
|     | Single cell | over-voltage |     | Level | 2 delay |     |     |     |     |     |
| --- | ----------- | ------------ | --- | ----- | ------- | --- | --- | --- | --- | --- |
单体过压三级保护（V）
|     |             |              |       |              |     | 4.30±0.05 | 3.80±0.05 |     |     | 2.85±0.05 |
| --- | ----------- | ------------ | ----- | ------------ | --- | --------- | --------- | --- | --- | --------- |
|     | Single cell | over-voltage | level | 3 protection | (V) |           |           |     |     |           |
单体过压三级保护恢复（V）
|        |                   |     |         |            |              | 4.20±0.05 | 3.70±0.05 |     |     | 2.80±0.05 |
| ------ | ----------------- | --- | ------- | ---------- | ------------ | --------- | --------- | --- | --- | --------- |
| Single | cell over-voltage |     | level 3 | protection | recovery (V) |           |           |     |     |           |
单体过压三级保护延时
0.5±0.4s
|     | Single cell | over-voltage |     | Level | 3 delay |     |     |     |     |     |
| --- | ----------- | ------------ | --- | ----- | ------- | --- | --- | --- | --- | --- |
单体欠压一级告警（V）
|     |             |               |     |         |           | 2.80±0.05 | 2.30±0.05 |     |     | 1.85±0.05 |
| --- | ----------- | ------------- | --- | ------- | --------- | --------- | --------- | --- | --- | --------- |
|     | Single cell | under-voltage |     | level 1 | alarm (V) |           |           |     |     |           |
单体欠压一级告警恢复（V）
|     |                           |     |       |         |              | 2.90±0.05 | 2.40±0.05 |     |     | 1.95±0.05 |
| --- | ------------------------- | --- | ----- | ------- | ------------ | --------- | --------- | --- | --- | --------- |
|     | Single cell under-voltage |     | level | 1 alarm | recovery (V) |           |           |     |     |           |
单体欠压一级延时
1±0.8s
|     | Single cell | under-voltage |     | Level | 1 delay |     |     |     |     |     |
| --- | ----------- | ------------- | --- | ----- | ------- | --- | --- | --- | --- | --- |
单体欠压二级保护（V）
|     |             |               |        |            |     | 2.70±0.05 | 2.20±0.05 |     |     | 1.80±0.05 |
| --- | ----------- | ------------- | ------ | ---------- | --- | --------- | --------- | --- | --- | --------- |
|     | Single cell | under-voltage | level2 | protection | (V) |           |           |     |     |           |
单体欠压二级保护恢复（V）
|        |                    |     |       |              |              | 2.80±0.05 | 2.30±0.05 |     |     | 1.85±0.05 |
| ------ | ------------------ | --- | ----- | ------------ | ------------ | --------- | --------- | --- | --- | --------- |
| Single | cell under-voltage |     | level | 2 protection | recovery (V) |           |           |     |     |           |
单体欠压二级延时
5±0.8s
|     | Single cell | under-voltage |     | Level | 2 delay |     |     |     |     |     |
| --- | ----------- | ------------- | --- | ----- | ------- | --- | --- | --- | --- | --- |
单体欠压三级保护（V）
|     |                           |     |       |              |     | 2.60±0.05 | 2.10±0.05 |     |     | 1.70±0.05 |
| --- | ------------------------- | --- | ----- | ------------ | --- | --------- | --------- | --- | --- | --------- |
|     | Single cell under-voltage |     | level | 3 protection | (V) |           |           |     |     |           |
单体欠压三级保护恢复（V）
|        |                    |     |       |              |              | 2.70±0.05 | 2.20±0.05 |     |     | 1.75±0.05 |
| ------ | ------------------ | --- | ----- | ------------ | ------------ | --------- | --------- | --- | --- | --------- |
| Single | cell under-voltage |     | level | 3 protection | recovery (V) |           |           |     |     |           |
单体欠压三级延时
3±0.8s
|     | Single cell | under-voltage |                    | Level        | 3 delay |     |     |          |     |     |
| --- | ----------- | ------------- | ------------------ | ------------ | ------- | --- | --- | -------- | --- | --- |
|     | 一级&二级保护延时   | Level         | 1& Level           | 2 Protection | delay   |     |     | 1±0.8s   |     |     |
|     | 三级保护延时      |               | Level 3 Protection |              | delay   |     |     | 0.5±0.4s |     |     |
注：保护参数可被设置，恢复及延时参数不可设置；
Note: Protection parameters can be set, recovery and delay parameters cannot be set;
|     |         |            |     |            | 4.3. 总压保护TotalVoltageProtection |        |             |       |      |        |
| --- | ------- | ---------- | --- | ---------- | ------------------------------- | ------ | ----------- | ----- | ---- | ------ |
|     |         | 总压保护参数     |     |            |                                 |        | 电池类型Battery |       | Type |        |
|     | Voltage | Protection |     | parameters |                                 |        |             |       |      |        |
|     |         |            |     |            |                                 | 三元 NCM |             | 铁锂LFP |      | 钛酸锂LTO |
过充告警电压（一级）Over-ChargingAlarm（FirstLevel） （4.15-0.05）*N （3.65-0.05）*N （2.65-0.05）*N
|                                        |     |     |     |     |             | （4.05-0.05）*N |     | （3.55-0.05）*N |     | （2.55-0.05）*N |
| -------------------------------------- | --- | --- | --- | --- | ----------- | ------------- | --- | ------------- | --- | ------------- |
| 过充告警解除电压（一级）Over-ChargingAlarmRecove（r |     |     |     |     | FirstLevel） |               |     |               |     |               |
过充保护一级延时
1±0.8s
Level1delay
Over-Charging
过充保护电压（二级）Over-ChargingProtection（SecondLevel） （4.25-0.05）*N （3.75-0.05）*N （2.70-0.05）*N
过充保护解除电压（二级）Over-ChargingProtectionRecove（r
Second
|     |     |     |     |     |     | （4.1-0.05）*N |     | （3.65-0.05）*N |     | （2.65-0.05）*N |
| --- | --- | --- | --- | --- | --- | ------------ | --- | ------------- | --- | ------------- |
Level）
过充保护二级延时
1±0.8s
Over-ChargingLevel2delay
| 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 |     |     |     |     |     | 电话：0769-82822953 |     |     |     |     |
| --------------------------- | --- | --- | --- | --- | --- | ---------------- | --- | --- | --- | --- |
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 5 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
过充保护电压（三级）Over-ChargingProtection(Level3) （4.3-0.05）*N （3.8-0.05）*N （2.85-0.05）*N
过充保护解除电压（三级）Over-ChargingProtectionRecover(Level3) （4.2-0.05）*N （3.7-0.05）*N （2.80-0.05）*N
过充保护三级延时
0.5±0.4s
Over-ChargingLevel2delay
过放告警电压（一级）Over-DischargingAlarm（FirstLevel） （2.8+0.05）*N （2.3+0.05）*N （1.85-0.05）*N
过放告警解除电压（一级）Over-DischargingAlarmRecover（First
|     |     |     | （2.9+0.05）*N |     | （2.4+0.05）*N |     | （1.95-0.05）*N |
| --- | --- | --- | ------------ | --- | ------------ | --- | ------------- |
Level）
过放保护一级延时
1±0.8s
|     | Over-Discharging | Level1 delay |     |     |     |     |     |
| --- | ---------------- | ------------ | --- | --- | --- | --- | --- |
过放保护电压（二级）Over-DischargingProtection（SecondLevel） （2.7+0.05）*N （2.2+0.05）*N （1.80-0.05）*N
过放保护解除电压（二级）Over-DischargingProtectionRecover
|     |     |     | （2.8+0.05）*N |     | （2.3+0.05）*N |     | （1.85-0.05）*N |
| --- | --- | --- | ------------ | --- | ------------ | --- | ------------- |
（SecondLevel）
过放保护二级延时
5±0.8s
|     | Over-Discharging | Level2delay |              |     |              |     |               |
| --- | ---------------- | ----------- | ------------ | --- | ------------ | --- | ------------- |
|     |                  |             | （2.6+0.05）*N |     | （2.1+0.05）*N |     | （1.70-0.05）*N |
过放保护电压（三级）Over-DischargingProtection(Level3)
过放保护解除电压（三级）Over-DischargingProtection
|     |     |     | （2.7+0.05）*N |     | （2.2+0.05）*N |     | （1.75-0.05）*N |
| --- | --- | --- | ------------ | --- | ------------ | --- | ------------- |
Recover(Level3)
过放保护三级延时
3±0.8s
|           | Over-Discharging | Level3delay |     |     |        |     |     |
| --------- | ---------------- | ----------- | --- | --- | ------ | --- | --- |
| 一级&二级保护延时 |                  |             |     |     | 1±0.8s |     |     |
Level1&Level2Protectiondelay
| 三级保护延时 | Level3Protectiondelay |     |     |     | 0.5±0.4s |     |     |
| ------ | --------------------- | --- | --- | --- | -------- | --- | --- |
注：1、保护参数可被设置，恢复及延时参数不可设置；2、N为电池串数；
Note:1、Protectionparameterscanbeset,recoveryanddelayparameterscannotbeset;2、Nisthenumberofbatterystrings;
4.4. 充电过流保护Chargingover-CurrentProtection
| 持续电流              |     | 充电过流告警(一级) | 充电过流保护(二级) |          |     | 充电过流保护(三级) |          |
| ----------------- | --- | ---------- | ---------- | -------- | --- | ---------- | -------- |
| ContinuousCurrent |     | Charging   |            | Charging |     |            | Charging |
充电 Over-CurrentValueAlarm Over-CurrentValueProtection Over-CurrentValueProtection
（ThirdLevel）
| Charging |     | (Level1) |     | (Level2) |     |     |     |
| -------- | --- | -------- | --- | -------- | --- | --- | --- |
96±3%A@Delay1±0.8s 120±3%A@Delay25±0.8s 240±3%A@Delay0.5±0.8s
80A
100A 120±3%A@Delay1±0.8s 150±3%A@Delay25±0.8s 300±3%A@Delay0.5±0.8s
1、参数可设置 CanBeSet；
备注
Remark
2、充电过流保护解除条件：移除充电器ChargingOver-CurrentProtectionRecovercondition：Removethecharger
|                   |     | 4.5. 放电过流保护 DischargingOver-CurrentProtection |            |             |     |            |             |
| ----------------- | --- | --------------------------------------------- | ---------- | ----------- | --- | ---------- | ----------- |
| 持续电流              |     | 放电过流告警(一级)                                    | 放电过流保护(二级) |             |     | 放电过流保护(三级) |             |
| ContinuousCurrent |     | Discharging                                   |            | Discharging |     |            | Discharging |
放电 Over-CurrentValueAlarm Over-CurrentValueProtection Over-CurrentValueProtection
（ThirdLevel）
| Discharging |     | (Level1) |     | (Level2) |     |     |     |
| ----------- | --- | -------- | --- | -------- | --- | --- | --- |
96±3%A@Delay1±0.8s 120±3%A@Delay25±0.8s 240±3%A@Delay0.5±0.8s
80A
100A 120±3%A@Delay1±0.8s 150±3%A@Delay25±0.8s 300±3%A@Delay0.5±0.8s
| 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 |     |     | 电话：0769-82822953 |     |     |     |     |
| --------------------------- | --- | --- | ---------------- | --- | --- | --- | --- |
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 6 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
保护解除延迟
只告警不保护
ProtectionRelease 30S 30S
Alarmonly,noprotection
Delay
1、参数可设置 CanBeSet；
备注 Remark 2、放电过流保护解除条件：移除负载DischargingOver-CurrentProtectionRecovercondition：Removetheload
3、过流保护后Try5次后锁定 Lockafter5attempts
4.6.
短路保护ShortCircuitProtection
检测内容 Testcontent 默认参数 Defaultparameters 单位Unit
短路保护条件ShortCircuitProtectionConditions 外部负载短路Externalloadshortcircuit A
短路保护延时 ShortCircuitProtectionDelay 10~500 uS
短路
说明：短路电流小于最小值或高于最大值可能会造成短路保护失效，不保证有短路保护，也不建议做短路保护测试。
保护
实际以客户寄回电池包到我司测试为准。Note:Short-circuitcurrentlessthantheminimumvalueorhigherthanthe
Short
maximum value may cause short-circuit protection failure, does not guarantee short-circuit protection, and is not
Circuit
recommendedtodoshort-circuitprotectiontest.Itisnotrecommendedtodotheshort-circuitprotectiontest.Theactual
Protection
testissubjecttothecustomersendingbackthebatterypacktoourcompanyfortesting.
解除条件ReleaseCondition 移除负载解除/充电解除RemoveLoadRelease/ChargingRelease
4.7. 外部温度保护 TemperatureProtection
默认参数 单位
检测内容 Testcontent
Defaultparameters Unit
充电高温告警温度（一级）ChargingHighTemperatureAlarm(Level1) 60±3 ℃
充电高温告警释放温度（一级）ChargingHighTemperatureAlarmRelease(Level1) 55±3 ℃
充电高温
充电高温保护温度（二级）ChargingHighTemperatureProtection(Level2) 65±3 ℃
ChargingHigh
充电高温保护释放温度（二级）ChargingHighTemperatureProtectionRecover(Level2) 60±3 ℃
Temperature
充电高温保护温度（三级）ChargingHighTemperatureProtection(Level3) 75±3 ℃
充电高温保护释放温度（三级）ChargingHighTemperatureProtectionRecover(Level3) 65±3 ℃
放电高温告警温度（一级）DischargingHighTemperatureAlarm(Level1) 65±3 ℃
放电高温 放电高温告警释放温度（一级）DischargingHighTemperatureAlarmRecover(Level1) 60±3 ℃
Discharging 放电高温保护温度（二级）DischargingHighTemperatureProtection(Level2) 70±3 ℃
High 放电高温保护释放温度（二级）DischargingHighTemperatureProtectionRecover(Level2) 65±3 ℃
Temperature 放电高温保护温度（三级）DischargingHighTemperatureProtection(Level3) 75±3 ℃
放电高温保护释放温度（三级）DischargingHighTemperatureProtectionRecover(Level3) 70±3 ℃
充电低温告警（一级）ChargingLowTemperatureAlarm(Level1) -30±3 ℃
充电低温告警释放温度（一级）ChargingLowTemperatureAlarmRecover(Level1) -25±3 ℃
充电低温
充电低温保护（二级）ChargingLowTemperatureProtection(Level2) -35±3 ℃
ChargingLow
充电低温保护释放温度（二级）ChargingLowTemperatureProtectionRecover(Level2) -30±3 ℃
Temperature
充电低温二级保护（三级）ChargingLowTemperatureProtection(Level3) -40±3 ℃
充电低温保护释放温度（三级）ChargingLowTemperatureProtectionRecover(Level3) -35±3 ℃
放电低温 放电低温告警（一级）DischargingLowTemperatureAlarm(Level1) -30±3 ℃
Discharging 放电低温告警释放温度（一级）DischargingLowTemperatureAlarmRecover(Level1) -25±3 ℃
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 7 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
Low 放电低温保护（二级）DischargingLowTemperatureProtection (Level2) -35±3 ℃
Temperature 放电低温保护释放温度（二级）DischargingLowTemperatureProtectionRecover(Level2) -30±3 ℃
放电低温保护（三级）DischargingLowTemperatureProtection(Level3) -40±3 ℃
放电低温保护释放温度（三级）DischargingLowTemperatureProtectionRecover(Level3) -35±3 ℃
一级&二级温度告警及保护延时Level1&Leve2TemperatureAlarm&ProtectionDelay 1±0.8 S
|     | 三级温度告警及保护延时Leve3TemperatureAlarm&ProtectionDelay |     | 0.5±0.4 | S   |
| --- | ------------------------------------------------ | --- | ------- | --- |
说明
逻辑说明：达到开启条件时，会触发告警或保护，告警不会关闭充放电MOS，保护时会关闭充放电MOS。
Description
Logic description: When the open condition is reached, alarm or protection will be triggered, alarm will not turn off the
charging/dischargingMOS,andprotectionwillturnoffthecharging/dischargingMOS.
注：1、以上参数可设置；Note:1,theaboveparameterscanbeset;
MOS温度保护
4.8. MOSTemperatureProtection
|     |     |     | 默认参数 | 单位  |
| --- | --- | --- | ---- | --- |
检测内容
Testcontent
|     |                                               | Defaultparameters |      | Unit |
| --- | --------------------------------------------- | ----------------- | ---- | ---- |
|     | 高温告警（一级）HighTemperatureAlarm(Level1)          |                   | 90±3 | ℃    |
|     | 高温告警恢复（一级）HighTemperatureAlarmRelease(Level1) |                   | 85±3 | ℃    |
温度
MOS
|     | 高温保护（二级）HighTemperatureProtection(Level2) |     | 110±3 | ℃   |
| --- | ----------------------------------------- | --- | ----- | --- |
MOS
|     | 高温一级保护恢复（二级）HighTemperatureProtectionRelease(Level2) |     | 105±3 | ℃   |
| --- | ---------------------------------------------------- | --- | ----- | --- |
Temperature
|     | 高温二级保护（三级                                            | HighTemperatureProtection(Level3) | 120±3 | ℃   |
| --- | ---------------------------------------------------- | --------------------------------- | ----- | --- |
|     | 高温二级保护恢复（三级）HighTemperatureProtectionRelease(Level3) |                                   | 115±3 | ℃   |
一级&二级温度告警及保护延时Level1&Leve2HighTemperatureAlarm&ProtectionDelay 1±0.8 S
| 说明          | 三级温度告警及保护延时HighTemperatureAlarm&ProtectionDelay  |     | 0.5±0.4 | S   |
| ----------- | ------------------------------------------------ | --- | ------- | --- |
| Description | 逻辑说明：达到开启条件时，会触发告警或保护，告警不会关闭充放电MOS，保护时会关闭充放电MOS。 |     |         |     |
Logic description: When the open condition is reached, alarm or protection will be triggered, alarm will not turn off the
charging/dischargingMOS,andprotectionwillturnoffthecharging/dischargingMOS.
注：1、以上参数可设置；Note:1,theaboveparameterscanbeset;
4.9. 压差告警VoltageDifferenceAlarm
|     |     |     | 默认参数 | 单位  |
| --- | --- | --- | ---- | --- |
检测内容 Testcontent
|     |                                                    |     | Defaultparameters | Unit |
| --- | -------------------------------------------------- | --- | ----------------- | ---- |
|     | 压差过大一级告警Level1alarmofexcessivedifferentialpressure |     | 0.5               | V    |
压差告警 压差过大二级告警ExcessivedifferentialpressureLevel2protection 0.8 V
Voltage 压差过大三级告警ExcessivedifferentialpressureLevel3protection 1 V
Difference 压差过大一级告警恢复Level1alarmrecoveryofexcessivedifferentialpressure 0.3 V
Alarm 压差过大二级告警恢复Excessivedifferentialpressure,level2protectionrecovery 0.5 V
压差过大三级告警恢复Excessivedifferentialpressure,level3protectionrecovery 0.8 V
一级&二级压差告警及保护延时Level1&level2Excessivedifferentialpressure
|     |     |     | 1±0.8 | S   |
| --- | --- | --- | ----- | --- |
Alarm&ProtectionDelay
延时Delay
三级压差告警及保护延时Level3ExcessivedifferentialpressureAlarm&Protection
0.5±0.4
S
Delay
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 8 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
注：1、以上参数可设置；Note:1,theaboveparameterscanbeset;
4.10. 温差告警TemperatureDifferenceAlarm
|     |     |     | 默认参数 | 单位  |
| --- | --- | --- | ---- | --- |
检测内容 Testcontent
|     |                                            | Defaultparameters |      | Unit |
| --- | ------------------------------------------ | ----------------- | ---- | ---- |
|     | 温差一级告警FirstLevelTemperatureDifferenceAlarm |                   | 10±2 | ℃    |
温差告警 温差一级告警恢复FirstLevelTemperatureDifferenceAlarmRecover 5±2 ℃
Temperature 温差二级告警SecondLevelTemperatureDifferenceAlarm 15±2 ℃
Difference 温差二级告警恢复SecondLevelTemperatureDifferenceAlarmRecover 10±2 ℃
| Alarm | 温差三级告警ThirdLevelTemperatureDifferenceAlarm          |     | 20±2 | ℃   |
| ----- | --------------------------------------------------- | --- | ---- | --- |
|       | 温差三级告警恢复ThirdLevelTemperatureDifferenceAlarmRecover |     | 15±2 | ℃   |
一级&二级温差告警延时Level1&level2TemperatureDifferenceAlarmDelay 1±0.8 S
延时Delay
|     | 三级温差告警延时Level3TemperatureDifferenceAlarmDelay |     | 0.5±0.4 |     |
| --- | --------------------------------------------- | --- | ------- | --- |
S
注：1、以上参数可设置；Note:1,theaboveparameterscanbeset;
热失控 Thermalrunaway
4.11.
热失控Thermalrunaway
|     |     | 检测内容 Testcontent | 动作Action |     |
| --- | --- | ---------------- | -------- | --- |
单体电压持续下降(每秒下降≥0.1V判断，持续检测三秒)，且瞬时温升过大(参考阈值温
开启条件一
度每2秒上升5℃以上判断)
Opening
Thevoltageofthesingleunitdropscontinuously(≥0.1Vpersecondjudgement,continuous
关断充放电MOS管，且
conditionI
detectionforthreeseconds)，Andtheinstantaneoustemperatureriseistoolarge(reference
蜂鸣器(DO1输出高电
thresholdtemperaturerisesmorethan5℃every2secondstojudge)
平)持续响；上位机报热
单体电压持续下降(参考阈值为：每秒下降≥0.2V以上为判断，持续检测三秒)且瞬时温
失控故障；
升过大(参考阈值：温度以每2秒上升10℃以上为判断)
| 开启条件二 |     |     | Turnoffthecharging |     |
| ----- | --- | --- | ------------------ | --- |
Thevoltageofthesingleunitcontinuestodrop(referencethreshold:adropof≥0.2Vper
| Opening |     |     | anddischargingMOS |     |
| ------- | --- | --- | ----------------- | --- |
secondormoreisjudged,andcontinuousdetectionforthreeseconds)andthe
| conditionII |     |     | tubes,andthebuzzer |     |
| ----------- | --- | --- | ------------------ | --- |
instantaneoustemperatureriseistoolarge(referencethreshold:thetemperaturerisesby
(DO1outputhighlevel)
morethan10℃every2secondsasajudgement)
continuestosound;the
电池温度上升(超过最大工作温度70℃)且瞬时温升过大(参考阈值：温度以每2秒上升
hostcomputerreports
| 开启条件三 | 10℃以上为判断 | )   |     |     |
| ----- | -------- | --- | --- | --- |
thermalrunawayfault;
Opening Battery temperature rises (above the maximum operating temperature of 70°C) and the
conditionIII instantaneoustemperatureriseistoolarge(referencethreshold:thetemperatureisjudged
torisebymorethan10°Cevery2seconds)
解除热失控故障
| 关闭  | 重启BMS |     |     |     |
| --- | ----- | --- | --- | --- |
DeactivatingThermal
| Turnoff | RebootBMS |     |     |     |
| ------- | --------- | --- | --- | --- |
RunawayFailure
性能参数ReliabilityParameter
4.12.
| 序号  | 项 目 | 条 件 |     |     |
| --- | --- | --- | --- | --- |
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 9 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
电流检测精度：≤3%FSR（常温下）
CurrentDetectionAccuracy: ≤3%FSR(normaltemperature)
检测精度 电压检测精度：≤10mV（常温下）
1
DetectionAccuracy VoltageDetectionAccuracy: ≤10mV(normaltemperature)
温度检测精度：≤2℃（常温下）
Temperaturedetectionaccuracy: ≤2℃ (normaltemperature)
最大存储400 条（可配置512KbEEPROM）履历信息，含保护时间，当前总电压、电流、
信息存储 温度、SOC等
2
Informationstorage Stores up to 400 (Standard configuration 512Kb EEPROM) message of history information,
includingprotectiontimes,currenttotalvoltage,current,temperature,SOC,etc.
3 SOC计量measurement 采用电流积分usescurrentintegration
3600s
4 休眠时间 Sleeptime
注：可设置永不休眠 Note:Canbesettoneversleep
电池包短路电流超过系统参数的短路电流，使用空气开关短路5次，且能正常恢复。短
路回路线长不超过1.2m，回路内阻低于20mΩ
短路 Theshort-circuit currentofthe battery packexceeds theshort-circuit currentofthesystem
5
Shortcircuit parameters.Useanairswitchtoshort-circuit5timesandrecovernormally.Thelengthofthe
short-circuitloopshouldnotexceed1.2m,andtheinternalresistanceoftheloopshouldbe
lowerthan20mΩ.
工作温度:-30℃～70℃
工作环境条件
OperatingTemperature:-30℃ ~70℃
6 WorkingEnvironment
相对湿度:5%～90%RH
Condition
RelativeHumidity:5%~90%RH
存储温度:-40℃～85℃
存储环境条件
StorageTemperature:-40℃ ~85℃
7 StorageEnvironment
相对湿度:5%～75%RH
Condition
RelativeHumidity:5%~90%RH
主回路导通内阻
8 Themaincircuitconductsthe <20mΩ
internalresistance
5. 通信说明(CommunicationDescription)
5.1. UART通讯
默认为达锂UART通讯协议，可直接与达锂蓝牙、显示屏、上位机等进行通讯使用，也可定制客户通讯协议；Thedefault
communicationprotocolisUART,whichcanbeusedtocommunicatedirectlywithBluetooth,display,andhostcomputer,etc.,andcan
alsobecustomisedtomeetthecustomer'scommunicationprotocol;
5.2. RS485通讯(选配optional)
默认达锂RS485通讯协议，通过专用通讯盒与指定上位机进行通讯，波特率默认为9600bps。从而在上位机端察看电池的各种信
息，包括电池电压、电流、温度、状态、SOC、及电池生产信息等，可授权登陆后进行参数设置及相应控制操作，支持程序升级
功能。（本上位机适用于Windows系列平台的PC机）。ThedefaultisuptotheDalyRS485communicationprotocol,whichcommunicates
withthedesignatedhostcomputerthroughaspecialcommunicationbox,andthedefaultbaudrateis9600bps.Therefore,various
informationofthebatterycanbeviewedonthehostcomputer,includingbatteryvoltage,current,temperature,state,SOC,andbattery
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 10 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
productioninformation,etc.,parametersettingsandcorrespondingcontroloperationscanbeperformedafterlogin,andtheprogram
upgradefunctioncanbesupported.(ThishostcomputerissuitableforPCsofWindowsseriesplatforms).
5.3. CAN通讯(选配optional)
默认达锂CAN 协议，通信速率为250KB/S。ThedefaultisDalyCANprotocol,andthecommunicationrateis250kb/s.
5.4. 蜂鸣器逻辑 Buzzerlogic
上位机可以配置蜂鸣器功能，且蜂鸣器需接在DO1口；默认逻辑为当充放电温度到达60℃时，响1秒停1秒，如此持续进行蜂
鸣报警，直到温度小于60℃。其他逻辑可联系我司业务进行软件定制；ConfigureabuzzertoenableonthePCMaster,andThe
PCMastercanbeconfiguredwithbuzzerfunction,andthebuzzershouldbeconnectedtoDO1port;thedefaultlogicisthatwhen
thecharginganddischargingtemperaturereaches60℃,itwillringfor1secondandstopfor1second,andsooncontinuouslybeeping
thealarmuntilthetemperatureislessthan60℃.Otherlogicscanbecustomizedbycontactingourbusinessforsoftware;
5.5. 指示灯逻辑 Indicatorlightlogic
本产品有一颗绿色LED指示灯灯，对灯语状态如下表。
ThisproducthasagreenLEDlight,andthestatusofthelightisshowninthetablebelow：
关机、断电、休眠
1 灯灭 lightoff
Shutdown,poweroutage,hibernation
灯闪，0.5s亮，2.5s灭，3s为一个周期
工作中，放电状态
2 Thelightflashes,turnsonfor0.5seconds,turnsofffor2.5seconds,and
Duringoperation,dischargestatus
takes3secondsasacycle
灯闪，0.5s亮，0.5s灭，1s为一个周期
工作中，充电状态
3 Thelightflashes,turnsonfor0.5seconds,turnsofffor0.5seconds,and
Chargingstateduringoperation
takes1secondasacycle
灯闪，0.5s亮，9.5s灭，10s为一个周期
工作中，无充放电
4 Thelightflashes,turnsonfor0.5seconds,turnsofffor9.5seconds,and
Nochargingordischargingduringoperation
takes10secondsasacycle
5.6. 钥匙开关逻辑 Keyswitchlogic
支持钥匙开关控制MOS跟休眠，默认为失能，有以下两种可选逻辑通过上位机或出厂配置：
逻辑一：钥匙控制放电MOS管；
逻辑二：钥匙控制放电MOS管与休眠；
钥匙开关的控制逻辑为正逻辑，也就是开关闭合时才做控制。
其他逻辑可联系我司业务进行软件定制，例如5V/12V/24外部电源唤醒，同时控充放电MOS等。
SupportkeyswitchcontrolMOStofollowthesleep,thedefaultisdisable,therearethefollowingtwooptionallogicthroughthehost
computerorfactoryconfiguration:
Logicone:keycontroldischargeMOStube;
Logictwo:keycontroldischargeMOStubewithhibernation;
Thecontrollogicofthekeyswitchispositivelogic,thatis,thecontrolisdonewhentheswitchisclosed.
Other logic can contact our business for software customisation, such as 5V/12V/24 external power supply wake-up, simultaneous
controlofcharginganddischargingMOSandsoon.
6. 辅助参数
序号 名称 电流 是/否标配 备注
NO Name Current Yes/Nostandard Remark
为了并联不损坏，内置恒功率3W，最大电流1A；
For parallel connection without damage，Built in
并联模块 1A集成 constantpower3W,maximumcurrent1A
1 是yes
Parallelmodule Builtin 内置限流：压差越大，电流越小
Built-in current limiting: the larger the dropout
voltage,thesmallerthecurrent
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 11 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
5A外挂 如需大电流限流，需选择外挂并联模块；
否no
externalmodule Ifyouneedhighcurrentlimiting,youneedtochoose
anexternalmodule.
15A外挂
否no
externalmodule
7. 上位机说明(PCMasterDescription)
PC上位机 (DALYBMSTool)功能默认显示数据监控界面，登陆界面输入密码并连接上位机通讯后，显示数据监控，参数读写，生
产制造，更多等界面。手机APP设置保护(二级)参数。
1、解析各模块发送的数据信息，然后将电压、温度、配置值等显示出来；
2、通过上位机向各模块配置信息；
3、生产参数校准,BMS 升级。
TheDALYBMSfunctionofthePCsoftwaredisplaysthedatamonitoringinterfacebydefault.Afterenteringapasswordandconnecting
totheuppercomputerforcommunication,thedatamonitoring,parameterreadingandwriting,productionmanufacturing,andmore
interfacesaredisplayed.
Themobileappsetsprotectionparametersandsynchronizessecondaryandtertiaryprotection.
1.Analyzethedatainformationsentbyeachmodule,andthendisplaythevoltage,temperature,configurationvalue,etc.;
2.Configureinformationtoeachmodulethroughthehostcomputer;
3.Calibrationofproductionparameters,BMSupgrade.
8. 保护板尺寸图(DimensionalDrawingReference)
80/100结构尺寸（不含配件） 长*宽*高 ：125*65*14（mm）
Length*Width*Height：125*65*14（mm）
Dimensionsofmainframestructure(withoutaccessories)
注：示意图为最大串数全功能版本，以实物的配置为准
Note:The schematic is for the maximum number of strings full-featured version, the configuration of the physical object
shallprevail
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 12 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
9. 接口定义(InterfaceDefinition)
| 9.1. 接口引脚说明 | Interfacepininstructions |     |     |      |     |     |
| ----------- | ------------------------ | --- | --- | ---- | --- | --- |
| 接口名称        |                          |     |     | 定义说明 |     |     |
Pin脚 标号Label
| Interfacename |      |            |     | Definitiondescription |     |     |
| ------------- | ---- | ---------- | --- | --------------------- | --- | --- |
| B-接口          | / B- | 电池总负，接电池总负 |     |                       |     |     |
Batterynegative,connecttobatterynegative
B-interface
保护板充放电负极，接充放电负端
| P-接口 | / P- |            |               |                   |                   |          |
| ---- | ---- | ---------- | ------------- | ----------------- | ----------------- | -------- |
|      |      | The charge | and discharge | negative terminal | of the protection | board is |
P-interface
connectedtothenegativeterminalofthechargeanddischarge
|     | 1 B0 | 接第1节电池负级Connecttothenegativeterminalofthefirstbattery |     |     |     |     |
| --- | ---- | ----------------------------------------------------- | --- | --- | --- | --- |
采样接口
接第1节电池正级Connecttothepositiveterminalofthefirstbattery
2 B1+
Samplinginterface
接第2节电池正级Connecttothepositiveterminalofthesecondbattery
3 B2+
PHB2.0 带扣
| 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 |     |     | 电话：0769-82822953 |     |     |     |
| --------------------------- | --- | --- | ---------------- | --- | --- | --- |
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
|     |     | 第   | 13 页 共 17 页 |     |     |     |
| --- | --- | --- | ----------- | --- | --- | --- |

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
|     | ...    | ... 接最后1节电池正级Connectthepositiveterminalofthelastbattery |     |
| --- | ------ | ------------------------------------------------------- | --- |
| B+  | 接入电池总正 | Connecttothemainpositiveterminalofthebattery            |     |
1#温度线1#Temperatureline
|     | 1 NTC-1 |     |     |
| --- | ------- | --- | --- |
NTC-A接口
地GND
|     | 2 GND |     |     |
| --- | ----- | --- | --- |
NTC-Ainterface
|     | 3 GND | 地GND |     |
| --- | ----- | ---- | --- |
DL1.254Pin
|     | 4 NTC-2 | 2#温度线2#Temperatureline |     |
| --- | ------- | ---------------------- | --- |
|     | 1 GND   | 地GND                   |     |
供电电源3.3VPowersupplyis3.3V
|     | 2 3.3V |     |     |
| --- | ------ | --- | --- |
Uart1接口
|     | 3   | 12V 供电电源8-12VPowersupplyis8-12V |     |
| --- | --- | ------------------------------- | --- |
Uart1Interface
|     | 4   | S1 激活按键Activatebutton（短按1s左右Pressabout1second） |     |
| --- | --- | ---------------------------------------------- | --- |
DL1.256Pin
|     | 5   | TX 通讯发送端Communicationsendingend   |     |
| --- | --- | --------------------------------- | --- |
|     | 6   | RX 通讯接收端Communicationreceivingend |     |
地GND
|     | 1 GND  |                           |     |
| --- | ------ | ------------------------- | --- |
|     | 2 3.3V | 供电电源3.3VPowersupplyis3.3V |     |
Uart2接口
|     | 3   | 12V 供电电源8-12VPowersupplyis8-12V |     |
| --- | --- | ------------------------------- | --- |
Uart2Interface
|     | 4   | S1 激活按键Activatebutton（短按1s左右Pressabout1second） |     |
| --- | --- | ---------------------------------------------- | --- |
DL1.256Pin
通讯发送端Communicationsendingend
|     | 5   | TX  |     |
| --- | --- | --- | --- |
通讯接收端Communicationreceivingend
|                    | 6         | RX                               |     |
| ------------------ | --------- | -------------------------------- | --- |
| RS485/CAN接口        | 1 485_B   | 485通讯接收端485communicationreceiver |     |
| （选配）               | 2 485_A   | 485通讯发送端485communicationsender   |     |
| RS485/CANinterface | 3 ISO_GND | 隔离地IsolationgroundGND            |     |
| （Optional）         |           | CAN通讯高CANcommunicationhigh       |     |
4 CAN_H
| DL1.25 5Pin    | 5 CAN_L | CAN通讯低CANcommunicationlow |     |
| -------------- | ------- | ------------------------- | --- |
| NTC-B接口        | 1 NTC-3 | 3#温度线3#Temperatureline    |     |
| （选配）           | 2 GND   | 地GND                      |     |
| NTC-Binterface |         | 地GND                      |     |
|                | 3 GND   |                           |     |
| （Optional）     |         | 4#温度线4#Temperatureline    |     |
|                | 4 NTC-4 |                           |     |
DL1.254Pin
| KEY接口 | 1   | 钥匙开关正 | Keyswitchpositive |
| ----- | --- | ----- | ----------------- |
KEY+
（选配）
|     | 2   | 供电电源8-12VPowersupplyis12V |     |
| --- | --- | ------------------------- | --- |
12V
KEYinterface
3
| （Optional）                  | GND                    | 地GND         |                   |
| --------------------------- | ---------------------- | ------------ | ----------------- |
| DL1.254Pin                  |                        | 钥匙开关负        |                   |
|                             | 4                      | KEY-         | Keyswitchnegative |
|                             | 1 DO1                  | 12V≤500mADO  |                   |
| DIO接口                       |                        | 地GND         |                   |
|                             | 2 GND                  |              |                   |
| DIOparallelinterface        | 3                      | DI 预留 TBD    |                   |
| DL1.25 5Pin                 |                        | 地GND         |                   |
|                             | 4 GND                  |              |                   |
|                             | 5 DO2                  | 3.3V≤200mADO |                   |
| 9.2. 主要线材说明                 | Descriptionofmainwires |              |                   |
| 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 |                        |              | 电话：0769-82822953  |
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 14 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
线材名称Linename 默认规格Defaultspecification 选配规格Optionalspecifications
|     | NTC线 NTCline    |     | 28AWGL=250mmDL1.25 |     |     | L=500mm、L=700mm、L=900mm |     |     |
| --- | --------------- | --- | ------------------ | --- | --- | ----------------------- | --- | --- |
|     | 采样线Samplingline |     |                    |     |     | L=450mm、L=600mm、L=800mm |     |     |
24AWGL=550mmPHB2.0
|     | CAN/485线CAN/485line |     |            | 无   |     | 26AWGL=300mmDL1.25 |     |     |
| --- | ------------------- | --- | ---------- | --- | --- | ------------------ | --- | --- |
|     | B- P-线              |     | M6螺母端子，不带线 |     |     |                    |     |     |
M6_SC16-5_3512L=100mm
|     | C- P-line |     | M6NutTerminal,Noline. |     |     |     |     |     |
| --- | --------- | --- | --------------------- | --- | --- | --- | --- | --- |
|     | B+        |     | 18AWGL=450mmPHB2.0    |     |     |     | /   |     |
Key(选配)
|     |     |     |     | /   |     | 26AWGL=450mmDL1.25 |     |     |
| --- | --- | --- | --- | --- | --- | ------------------ | --- | --- |
Keyoptional
|     | 接线使用说明及 | APP下载 |                                     |     |     |     |     |     |
| --- | ------- | ----- | ----------------------------------- | --- | --- | --- | --- | --- |
| 10. |         |       | (WiringinstructionsandAPPdownloads) |     |     |     |     |     |
扫码查看说明书及下载APP，或使用电脑浏览器登录：https://www.dalyelec.com/service.html
ScantheQRcodeusingthebrowsertoviewtheusermanualanddownloadAPP，oruseacomputerbrowsertoaccess
thiswebsite:https://www.dalyelec.com/service.html
| 注意：采样线接线（关键步骤）：采样线用于检测每串电芯电压，顺序绝对不能错。以常见的 |     |       |         |                             |                 |     | 4-24 串通用排  |      |
| ----------------------------------------- | --- | ----- | ------- | --------------------------- | --------------- | --- | ---------- | ---- |
| 线为例，从右边第一根黑色排线接电池组总负极（对应                  |     |       |         |                             | B0），靠近黑色的第一根红线接 |     | B1+，第二根红线接 | B2+， |
| 依此类推。若为16                                 |     | 串电池，第 | 16 根红线接 | B16+；多余排线可不接，直接剪断，注意做好端口防护。 |                 |     |            |      |
Note: Sampling Line Wiring (Key Step): The sampling line is used to detect the voltage of each battery cell, and the
sequence must not be wrong. Taking the common 4-24 series universal ribbon cable as an example, connect the first
blackwireontherighttothetotalnegativeterminalofthebatterypack(correspondingtoB0),thefirstredwirenextto
theblackonetoB1,thesecondredwiretoB2,andsoon.Fora16-seriesbattery,the16thredwireisconnectedtoB16;
anyextrawirescanbeleftunconnectedandcutoffdirectly,makingsuretoproperlyprotecttheterminals.
11. 保修(Warranty)
本公司生产的所有锂电池保护板，质保一年；人为因素导致损坏的，有偿维修。
AlllithiumbatteryBMSproducedbyourcompanyhasone-yearwarranty;ifthedamagecausedbyhumanfactors,paid
maintenanc
注意事项(Precautions)
12.
12.1.不同电压平台的电池使用前需对BMS进行电池类型的设置，一般情况出厂默认为铁锂参数；Batteriesof
differentvoltageplatformsneedtobesetfortheBMSbeforeuseofthebatterytype,thegeneralsituationofthe
factorydefaultlithiumironparameters;
| 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 |     |     |     |     | 电话：0769-82822953 |     |     |     |
| --------------------------- | --- | --- | --- | --- | ---------------- | --- | --- | --- |
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
|     |     |     |     | 第   | 15 页 共 17 页 |     |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | --- | --- |

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
12.2.产品出厂时默认为最大串数，初次上电使用时会自动识别串数，如识别失败，可用APP或者上位机进行设
置；Theproductdefaultstothemaximumnumberofstringswhentheproductisshippedfromthefactory,and
thenumberofstringswillberecognizedautomaticallywhentheproductisfirstpoweredupandused,ifthe
recognitionfails,itcanbesetbyAPPorthehostcomputer;
12.3.焊接采样排线：从细黑线连接电池B-(总负极)开始，第2根线连接第1串电池正极， 后面依次连接每一串
电池的正极；最后将B+线也焊接在最后一串(总正极)上。Weldingsamplingcable:Startwiththethinblackwire
connectingbatteryB-(totalnegativeelectrode),thesecondwireconnectsthepositiveelectrodeofthefirststring
ofbatteries,andthenconnectsthepositiveelectrodeofeachstringofbatteriesinturn;finally,weldtheB+wireon
thelast string(totalpositivepole)
12.4.不同厂家的排线不通用，请确保使用我们公司配套排线；Thecablesofdifferentmanufacturersarenotuniversal,
pleasemakesuretouseourcompany'smatchingcables
12.5.在测试、安装、接触和使用保护板时，要做好防静电措施；Takemeasurestodischargestaticelectricitywhen
testing,installing,touchingandusingtheBMS
12.6.不要使保护板的散热面直接接触电芯，否则热量会传送到电芯，影响电池的安全；Donotlettheheat
dissipationsurfaceoftheBMSdirectlycontactthebatterycells,otherwisetheheatwillbetransferredtothe
batterycellsandaffectthesafetyofthebattery
12.7.不可自行拆卸、更改保护板元器件；DonotdisassembleorchangeBMScomponentsbyyourself
12.8.组装作业中避免散热片与电芯、镍带接触；Avoidcontactbetweentheheatsinkandthebatterycoreandnickel
stripduringassemblyoperations.
12.9.如果保护板出现异常，请停止使用，等问题解决了再使用；IftheBMSisabnormal,pleasestopusingitanduse
itaftertheproblemissolved
12.10. 插拔针座连接线，注意按压卡扣位拔插，否则可能造成线材损坏；Plugandunplugtheconnectorcable,pay
attentiontopressthebucklepositiontounplugandunplug,otherwisethewiremaybedamaged.
12.11. accessory.Forseriesconnection,itneedstobecustomizedseparately.
13. 特别说明(SpecialNote)
我司产品进行严格的出厂检验测试，但是因为客户使用的环境不同（特别是在高温、超低温、太阳下等），难免
会出现保护板故障，所以客户在选择和使用保护板时，需要在友好的环境下使用及选择一定冗余量的保护板。
Our products undergo strict factory inspection and testing, but due to the different environments used by customers
(especially in high temperature, ultra-low temperature, under the sun, etc.), it is inevitable that the protection board
willfail.Therefore,whencustomerschooseanduseBMS,theyneedtobeinafriendlyenvironment,andselectaBMS
withacertainredundancycapability.
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 16 页 共 17 页

东莞市达锂电子有限公司
DongguanDalyElectronicsCo.,Ltd
产品更改说明
Product change Instructions
| 版本        | 更改内容            | 更改人      | 更改日期         |
| --------- | --------------- | -------- | ------------ |
| （Version） | （Changecontent） | （Editor） | （Changedate） |
初版
| A0  |     | 赵希豪 | 2026/1/19 |
| --- | --- | --- | --------- |
Firstedition
| A1  | 修改工作功耗 | LiuWei | 2026/6/21 |
| --- | ------ | ------ | --------- |
增加钛酸锂电芯串数范围
| A2  |     | LiuWei | 2026/8/17 |
| --- | --- | ------ | --------- |
地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
第 17 页 共 17 页
