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
---
# BMS 사양서_SAFYON

> [!info] 원본 파일
> - 현행: [[03_개발/HW/문서/원본/BMS 사양서_SAFYON.pdf]]

## 목차
- 1.收到样机确认OK后请及时回签，7天内没有回签及问题反馈，我司默认客户测试合格；规格书中的图片为通用
- 2.客户批量前，请在规格书中签字回传，并说明详细功能说明，我司才安排批量.Beforethecustomerbatches,please
- 1. 简介 (Introduction)
- 2. 产品概述及特点(ProductOverviewandFeatures)
- 3. 基础规格(Basicspecification)
- 1.5V-4.9V
- 4. 技术参数 (TechnicalParameters)
- 4.1. 充放电及均衡 Charging&DischargingWithPassiveEqualization
- 4.2.单体电压保护Single cell voltage Protection
- 4.15±0.05 3.65±0.05 2.65±0.05
- 4.05±0.05 3.55±0.05 2.55±0.05
- 4.25±0.05 3.75±0.05 2.70±0.05
- 4.30±0.05 3.80±0.05 2.85±0.05
- 4.20±0.05 3.70±0.05 2.80±0.05
- 0.5±0.4s
- 2.80±0.05 2.30±0.05 1.85±0.05
- 2.90±0.05 2.40±0.05 1.95±0.05
- 2.70±0.05 2.20±0.05 1.80±0.05
- 2.60±0.05 2.10±0.05 1.70±0.05
- 2.70±0.05 2.20±0.05 1.75±0.05
- 4.3.
- 4.4.
- 4.5. 放电过流保护 DischargingOver-CurrentProtection
- 4.6.
- 4.7. 外部温度保护 TemperatureProtection
- 4.8. MOS温度保护 MOSTemperatureProtection
- 4.9.
- 0.5±0.4 S
- 4.10.
- 4.11. 热失控 Thermalrunaway
- 4.12.
- 3 SOC计量measurement 采用电流积分usescurrentintegration
- 4 休眠时间 Sleeptime
- 6 WorkingEnvironment
- 7 StorageEnvironment

> [!quote]- 원문 텍스트 (자동 추출, 검색용)
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> 产品规格承认书
> ProductSpecificationApproval
> 智能板4~8兼串80~100A 同口带均衡
> 产品名称（ProductName）：
> SmartBMS4~8S80~100ACommonPortWithBalance
> 产品型号（ProductNumber）： DL-R08AK-TZJ
> 客 户 名（CustomerName）：
> 客户料号（CustomerP/N）：
> 送样日期 版次 文件编号
> SampleDeliveryDate Version DocumentNo.
> A2
> 编制(Prepared by) 核准(Approved) 审核(Audit)
> Liu Wei WH Yang FG Yang
> 客户确认栏 Customer Confirmation Column
> 确认意见 Confirmopinion：
> 客户签章 Customer signature:
> 日期 Date:
> 注意（Notice）：
> 1.收到样机确认OK后请及时回签，7天内没有回签及问题反馈，我司默认客户测试合格；规格书中的图片为通用
> 机型图片，可能与送样样机有差异，此份规格书达锂电子保留最终解释权.AfterreceivingtheprototypetoconfirmOK,
> pleasesignbackinatimelymanner,within7dayswithoutsigningbackandproblemfeedback,ourdefaultcustomertest
> qualified;specificationsinthepictureforthegeneralmodelpicture,maybedifferentfromthedeliveryoftheprototype,
> thisspecificationbytheDongguanDalyElectronicsCo.
> 2.客户批量前，请在规格书中签字回传，并说明详细功能说明，我司才安排批量.Beforethecustomerbatches,please
> signthespecificationandreturnit,andexplainthedetailedfunctiondescription,andourcompanywillarrangethe
> batch.
> 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
> Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
> 第 1 页 共 17 页
> 
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> 目录
> 1. 简介 (Introduction)...........................................................................................................................................................3
> 2. 产品概述及特点(ProductOverviewandFeatures)..........................................................................................................3
> 3. 基础规格(Basicspecification)............................................................................................................................................3
> 4. 技术参数 (TechnicalParameters).....................................................................................................................................4
> 4.1. 充放电及均衡 Charging&DischargingWithPassiveEqualization......................................................................4
> 4.2. 单体电压保护Single cell voltage Protection........................................................................................4
> 4.3. 总压保护TotalVoltageProtection.........................................................................................................................5
> 4.4. 充电过流保护Chargingover-CurrentProtection..................................................................................................6
> 4.5. 放电过流保护 DischargingOver-CurrentProtection...........................................................................................6
> 4.6. 短路保护ShortCircuitProtection..........................................................................................................................7
> 4.7. 外部温度保护 TemperatureProtection................................................................................................................7
> 4.8.MOS温度保护 MOSTemperatureProtection.........................................................................................................8
> 4.9. 压差告警VoltageDifferenceAlarm........................................................................................................................8
> 4.10. 温差告警TemperatureDifferenceAlarm..............................................................................................................9
> 4.11. 热失控 Thermalrunaway.....................................................................................................................................9
> 4.12. 性能参数ReliabilityParameter.............................................................................................................................9
> 5. 通信说明(CommunicationDescription)..........................................................................................................................10
> 5.1.UART通讯..............................................................................................................................................................10
> 5.2.RS485通讯(选配optional)....................................................................................................................................10
> 5.3.CAN通讯(选配optional).......................................................................................................................................11
> 5.4. 蜂鸣器逻辑 Buzzerlogic.....................................................................................................................................11
> 5.5. 指示灯逻辑 Indicatorlightlogic..........................................................................................................................11
> 5.6. 钥匙开关逻辑 Keyswitchlogic............................................................................................................................11
> 6. 辅助参数..........................................................................................................................................................................11
> 7. 上位机说明(PCMasterDescription)...............................................................................................................................12
> 8. 保护板尺寸图(DimensionalDrawingReference)...........................................................................................................12
> 9. 接口定义(InterfaceDefinition)........................................................................................................................................13
> 9.1. 接口引脚说明 Interfacepininstructions...........................................................................................................13
> 9.2. 主要线材说明 Descriptionofmainwires...........................................................................................................14
> 10. 接线使用说明及APP下载 (WiringinstructionsandAPPdownloads)......................................................................15
> 11. 保修(Warranty)..............................................................................................................................................................15
> 12. 注意事项(Precautions)..................................................................................................................................................15
> 13. 特别说明(SpecialNote).................................................................................................................................................16
> 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
> Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
> 第 2 页 共 17 页
> 
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> 1. 简介 (Introduction)
> 随着锂电池在锂电行业的广泛应用，对电池管理系统也提出了高性能、高可靠性及高性价比等要求。本产品
> 是专门针对锂电池设计的 BMS，它能够实时采集、处理和存储电池组在使用过程中的信息数据，保证电池组
> 的安全性、可用性和稳定性。
> With the wide application of lithium batteries in the lithium industry, the battery management system also puts
> forward the requirements of high performance, high reliability and high cost-effective. This product is specially
> designed for lithium battery BMS, it can real-time acquisition, processing and storage of battery pack information
> dataintheprocessofuse,toensurethesafety,availabilityandstabilityofthebatterypack.
> 2. 产品概述及特点(ProductOverviewandFeatures)
>  使用专业大电流走线设计及工艺，能经受超大电流冲击
> Usingprofessionalhigh-currenttracedesignandtechnology,itcanwithstandtheimpactofultra-largecurrent
>  具有防尘、防震、防挤压等防护功能
> dustproof,shockproof,anti-squeezingandotherprotectivefunctions
>  有完整的过充、过放、过流、短路、均衡功能
> Therearecompleteovercharge,over-discharge,over-current,shortcircuit,equalizationfunctions
>  采用集成化的设计，将采集、管理、通信等功能集成于一体
> Theintegrateddesignintegratesacquisition,management,communicationandotherfunctionsintoone
>  具有通讯功能，可通过上位机对过充、过放、过流、充放电过流、均衡、过温、欠温、休眠、容量等参数进
> 行设置
> Withcommunicationfunction,parameterssuchasovercharge,over-discharge,over-current,charge-discharge
> over-current,equalization,over-temperature,under-temperature,sleep,capacityandotherparameterscanbe
> setthroughthehostcomputer
> 3. 基础规格(Basicspecification)
> 指标 参数 备注
> Index Specification Remarks
> 电池组类型 三元、铁锂、钛酸锂
> Batterypacktype NCM、LFP、LTO
> 三元（NCM)：4~7S
> 电池组串数
> 铁锂(LFP)：4~8S
> Numberofbatterystrings
> 钛酸锂(LTO)：6~8S
> 单体采样电压范围
> 1.5V-4.9V
> Cellsamplingvoltagerange
> 工作电压范围
> ＞10V
> Operatingvoltagerange
> 均衡方式 被动均衡
> Balancemethod PassiveBalance
> ≤40mA；
> 工作功耗 注：该电流为常压且无外设配件下 空载状态
> Workingpowerconsumption Note:Regularvoltageandnoperipheralaccessories； IdleState
> <1.5mA；
> 蓝牙常开，平均功耗
> 休眠功耗
> 注：该电流为常压且无外设配件下 Bluetoothalwayson,
> Sleepcurrent
> Note:Regularvoltageandnoperipheralaccessories； averagepowerconsumption
> 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
> Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
> 第 3 页 共 17 页
> 
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> <100uA；
> 空载状态
> 关机模式功耗 注：该电流为常压且无外设配件下
> IdleState
> Note:Regularvoltageandnoperipheralaccessories；
> 产品重量
> 180±10g
> Productweight
> 产品尺寸 长*宽*高 ：125*65*14（mm）
> Productsize Length*Width*Height：125*65*14（mm）
> 预充大小（uF）Prechargesize 4700 10000 22000 33000 并25R电阻
> 并联限流功能 1A 最大电流
> 4. 技术参数 (TechnicalParameters)
> 4.1. 充放电及均衡 Charging&DischargingWithPassiveEqualization
> 默认参数
> 检测内容 Testcontent 单位Unit 备注Remark
> Defaultparameters
> 放电 Discharge 额定放电电流 RatedDischargeCurrent 80/100 A
> 充电 charge 额定充电电流 RatedChargecurrent 80/100 A
> 三元（NCM)：3.9
> 均衡开启电压 可设置
> 铁锂(LFP)：3.4
> V
> BalancedStartVoltage CanBeSet
> 钛酸锂(LTO)：2.4
> 均衡开启压差 可设置
> 被动均衡功能 ≥50 ≥20 mV
> BalancedOpeningVoltageDifference CanBeSet
> Passive
> 均衡电流
> Equalization 100±30 mA
> BalanceCurrent
> 均衡开启条件为同时满足以下两个条件:
> Balancedstartwhenbothofthefollowingconditionsaremet:
> 1、达到设定的均衡开启压差 Reachthesetbalancedstartvoltage
> 2、达到设定的均衡开启电压 Thehighestvoltagereachesthesetbalancedstartvoltagedifference.
> 4.2.单体电压保护Single cell voltage Protection
> 电压保护参数 电池类型Battery Type
> 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
> Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
> 第 4 页 共 17 页
> 
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> Voltage Protection parameters 三元 NCM 铁锂LFP 钛酸锂LTO
> 单体过压一级告警（V）
> 4.15±0.05 3.65±0.05 2.65±0.05
> Single cell over-voltage level 1 alarm (V)
> 单体过压一级告警恢复（V）
> 4.05±0.05 3.55±0.05 2.55±0.05
> Single cell over-voltage level 1 alarm recovery (V)
> 单体过压一级延时
> 1±0.8s
> Single cell over-voltage Level 1 delay
> 单体过压二级保护（V）
> 4.25±0.05 3.75±0.05 2.70±0.05
> Single cell over-voltage level 2 protection (V)
> 单体过压二级保护恢复（V）
> 4.15±0.05 3.65±0.05 2.65±0.05
> Single cell over-voltage level 2 protection recovery (V)
> 单体过压二级保护延时
> 1±0.8s
> Single cell over-voltage Level 2 delay
> 单体过压三级保护（V）
> 4.30±0.05 3.80±0.05 2.85±0.05
> Single cell over-voltage level 3 protection (V)
> 单体过压三级保护恢复（V）
> 4.20±0.05 3.70±0.05 2.80±0.05
> Single cell over-voltage level 3 protection recovery (V)
> 单体过压三级保护延时
> 0.5±0.4s
> Single cell over-voltage Level 3 delay
> 单体欠压一级告警（V）
> 2.80±0.05 2.30±0.05 1.85±0.05
> Single cell under-voltage level 1 alarm (V)
> 单体欠压一级告警恢复（V）
> 2.90±0.05 2.40±0.05 1.95±0.05
> Single cell under-voltage level 1 alarm recovery (V)
> 单体欠压一级延时
> 1±0.8s
> Single cell under-voltage Level 1 delay
> 单体欠压二级保护（V）
> 2.70±0.05 2.20±0.05 1.80±0.05
> Single cell under-voltage level2 protection (V)
> 单体欠压二级保护恢复（V）
> 2.80±0.05 2.30±0.05 1.85±0.05
> Single cell under-voltage level 2 protection recovery (V)
> 单体欠压二级延时
> 5±0.8s
> Single cell under-voltage Level 2 delay
> 单体欠压三级保护（V）
> 2.60±0.05 2.10±0.05 1.70±0.05
> Single cell under-voltage level 3 protection (V)
> 单体欠压三级保护恢复（V）
> 2.70±0.05 2.20±0.05 1.75±0.05
> Single cell under-voltage level 3 protection recovery (V)
> 单体欠压三级延时
> 3±0.8s
> Single cell under-voltage Level 3 delay
> 一级&二级保护延时 Level 1& Level 2 Protection delay 1±0.8s
> 三级保护延时 Level 3 Protection delay 0.5±0.4s
> 注：保护参数可被设置，恢复及延时参数不可设置；
> Note: Protection parameters can be set, recovery and delay parameters cannot be set;
> 4.3.
> 总压保护TotalVoltageProtection
> 总压保护参数 电池类型Battery Type
> Voltage Protection parameters 三元 NCM 铁锂LFP 钛酸锂LTO
> 过充告警电压（一级）Over-ChargingAlarm（FirstLevel） （4.15-0.05）*N （3.65-0.05）*N （2.65-0.05）*N
> 过充告警解除电压（一级）Over-ChargingAlarmRecove（r FirstLevel） （4.05-0.05）*N （3.55-0.05）*N （2.55-0.05）*N
> 过充保护一级延时
> 1±0.8s
> Over-Charging Level1delay
> 过充保护电压（二级）Over-ChargingProtection（SecondLevel） （4.25-0.05）*N （3.75-0.05）*N （2.70-0.05）*N
> 过充保护解除电压（二级）Over-ChargingProtectionRecove（r Second
> （4.1-0.05）*N （3.65-0.05）*N （2.65-0.05）*N
> Level）
> 过充保护二级延时
> 1±0.8s
> Over-ChargingLevel2delay
> 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
> Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
> 第 5 页 共 17 页
> 
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> 过充保护电压（三级）Over-ChargingProtection(Level3) （4.3-0.05）*N （3.8-0.05）*N （2.85-0.05）*N
> 过充保护解除电压（三级）Over-ChargingProtectionRecover(Level3) （4.2-0.05）*N （3.7-0.05）*N （2.80-0.05）*N
> 过充保护三级延时
> 0.5±0.4s
> Over-ChargingLevel2delay
> 过放告警电压（一级）Over-DischargingAlarm（FirstLevel） （2.8+0.05）*N （2.3+0.05）*N （1.85-0.05）*N
> 过放告警解除电压（一级）Over-DischargingAlarmRecover（First
> （2.9+0.05）*N （2.4+0.05）*N （1.95-0.05）*N
> Level）
> 过放保护一级延时
> 1±0.8s
> Over-Discharging Level1 delay
> 过放保护电压（二级）Over-DischargingProtection（SecondLevel） （2.7+0.05）*N （2.2+0.05）*N （1.80-0.05）*N
> 过放保护解除电压（二级）Over-DischargingProtectionRecover
> （2.8+0.05）*N （2.3+0.05）*N （1.85-0.05）*N
> （SecondLevel）
> 过放保护二级延时
> 5±0.8s
> Over-Discharging Level2delay
> 过放保护电压（三级）Over-DischargingProtection(Level3) （2.6+0.05）*N （2.1+0.05）*N （1.70-0.05）*N
> 过放保护解除电压（三级）Over-DischargingProtection
> （2.7+0.05）*N （2.2+0.05）*N （1.75-0.05）*N
> Recover(Level3)
> 过放保护三级延时
> 3±0.8s
> Over-Discharging Level3delay
> 一级&二级保护延时 Level1&Level2Protectiondelay 1±0.8s
> 三级保护延时 Level3Protectiondelay 0.5±0.4s
> 注：1、保护参数可被设置，恢复及延时参数不可设置；2、N为电池串数；
> Note:1、Protectionparameterscanbeset,recoveryanddelayparameterscannotbeset;2、Nisthenumberofbatterystrings;
> 4.4.
> 充电过流保护Chargingover-CurrentProtection
> 持续电流 充电过流告警(一级) 充电过流保护(二级) 充电过流保护(三级)
> ContinuousCurrent Charging Charging Charging
> 充电 Over-CurrentValueAlarm Over-CurrentValueProtection Over-CurrentValueProtection
> Charging (Level1) (Level2) （ThirdLevel）
> 80A 96±3%A@Delay1±0.8s 120±3%A@Delay25±0.8s 240±3%A@Delay0.5±0.8s
> 100A 120±3%A@Delay1±0.8s 150±3%A@Delay25±0.8s 300±3%A@Delay0.5±0.8s
> 1、参数可设置 CanBeSet；
> 备注 Remark
> 2、充电过流保护解除条件：移除充电器ChargingOver-CurrentProtectionRecovercondition：Removethecharger
> 4.5. 放电过流保护 DischargingOver-CurrentProtection
> 持续电流 放电过流告警(一级) 放电过流保护(二级) 放电过流保护(三级)
> ContinuousCurrent Discharging Discharging Discharging
> 放电 Over-CurrentValueAlarm Over-CurrentValueProtection Over-CurrentValueProtection
> Discharging (Level1) (Level2) （ThirdLevel）
> 80A 96±3%A@Delay1±0.8s 120±3%A@Delay25±0.8s 240±3%A@Delay0.5±0.8s
> 100A 120±3%A@Delay1±0.8s 150±3%A@Delay25±0.8s 300±3%A@Delay0.5±0.8s
> 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
> Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
> 第 6 页 共 17 页
> 
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> 保护解除延迟
> 只告警不保护
> ProtectionRelease 30S 30S
> Alarmonly,noprotection
> Delay
> 1、参数可设置 CanBeSet；
> 备注 Remark 2、放电过流保护解除条件：移除负载DischargingOver-CurrentProtectionRecovercondition：Removetheload
> 3、过流保护后Try5次后锁定 Lockafter5attempts
> 4.6.
> 短路保护ShortCircuitProtection
> 检测内容 Testcontent 默认参数 Defaultparameters 单位Unit
> 短路保护条件ShortCircuitProtectionConditions 外部负载短路Externalloadshortcircuit A
> 短路保护延时 ShortCircuitProtectionDelay 10~500 uS
> 短路
> 说明：短路电流小于最小值或高于最大值可能会造成短路保护失效，不保证有短路保护，也不建议做短路保护测试。
> 保护
> 实际以客户寄回电池包到我司测试为准。Note:Short-circuitcurrentlessthantheminimumvalueorhigherthanthe
> Short
> maximum value may cause short-circuit protection failure, does not guarantee short-circuit protection, and is not
> Circuit
> recommendedtodoshort-circuitprotectiontest.Itisnotrecommendedtodotheshort-circuitprotectiontest.Theactual
> Protection
> testissubjecttothecustomersendingbackthebatterypacktoourcompanyfortesting.
> 解除条件ReleaseCondition 移除负载解除/充电解除RemoveLoadRelease/ChargingRelease
> 4.7. 外部温度保护 TemperatureProtection
> 默认参数 单位
> 检测内容 Testcontent
> Defaultparameters Unit
> 充电高温告警温度（一级）ChargingHighTemperatureAlarm(Level1) 60±3 ℃
> 充电高温告警释放温度（一级）ChargingHighTemperatureAlarmRelease(Level1) 55±3 ℃
> 充电高温
> 充电高温保护温度（二级）ChargingHighTemperatureProtection(Level2) 65±3 ℃
> ChargingHigh
> 充电高温保护释放温度（二级）ChargingHighTemperatureProtectionRecover(Level2) 60±3 ℃
> Temperature
> 充电高温保护温度（三级）ChargingHighTemperatureProtection(Level3) 75±3 ℃
> 充电高温保护释放温度（三级）ChargingHighTemperatureProtectionRecover(Level3) 65±3 ℃
> 放电高温告警温度（一级）DischargingHighTemperatureAlarm(Level1) 65±3 ℃
> 放电高温 放电高温告警释放温度（一级）DischargingHighTemperatureAlarmRecover(Level1) 60±3 ℃
> Discharging 放电高温保护温度（二级）DischargingHighTemperatureProtection(Level2) 70±3 ℃
> High 放电高温保护释放温度（二级）DischargingHighTemperatureProtectionRecover(Level2) 65±3 ℃
> Temperature 放电高温保护温度（三级）DischargingHighTemperatureProtection(Level3) 75±3 ℃
> 放电高温保护释放温度（三级）DischargingHighTemperatureProtectionRecover(Level3) 70±3 ℃
> 充电低温告警（一级）ChargingLowTemperatureAlarm(Level1) -30±3 ℃
> 充电低温告警释放温度（一级）ChargingLowTemperatureAlarmRecover(Level1) -25±3 ℃
> 充电低温
> 充电低温保护（二级）ChargingLowTemperatureProtection(Level2) -35±3 ℃
> ChargingLow
> 充电低温保护释放温度（二级）ChargingLowTemperatureProtectionRecover(Level2) -30±3 ℃
> Temperature
> 充电低温二级保护（三级）ChargingLowTemperatureProtection(Level3) -40±3 ℃
> 充电低温保护释放温度（三级）ChargingLowTemperatureProtectionRecover(Level3) -35±3 ℃
> 放电低温 放电低温告警（一级）DischargingLowTemperatureAlarm(Level1) -30±3 ℃
> Discharging 放电低温告警释放温度（一级）DischargingLowTemperatureAlarmRecover(Level1) -25±3 ℃
> 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
> Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
> 第 7 页 共 17 页
> 
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> Low 放电低温保护（二级）DischargingLowTemperatureProtection (Level2) -35±3 ℃
> Temperature 放电低温保护释放温度（二级）DischargingLowTemperatureProtectionRecover(Level2) -30±3 ℃
> 放电低温保护（三级）DischargingLowTemperatureProtection(Level3) -40±3 ℃
> 放电低温保护释放温度（三级）DischargingLowTemperatureProtectionRecover(Level3) -35±3 ℃
> 一级&二级温度告警及保护延时Level1&Leve2TemperatureAlarm&ProtectionDelay 1±0.8 S
> 三级温度告警及保护延时Leve3TemperatureAlarm&ProtectionDelay 0.5±0.4 S
> 说明
> 逻辑说明：达到开启条件时，会触发告警或保护，告警不会关闭充放电MOS，保护时会关闭充放电MOS。
> Description
> Logic description: When the open condition is reached, alarm or protection will be triggered, alarm will not turn off the
> charging/dischargingMOS,andprotectionwillturnoffthecharging/dischargingMOS.
> 注：1、以上参数可设置；Note:1,theaboveparameterscanbeset;
> 4.8. MOS温度保护 MOSTemperatureProtection
> 默认参数 单位
> 检测内容 Testcontent
> Defaultparameters Unit
> 高温告警（一级）HighTemperatureAlarm(Level1) 90±3 ℃
> 高温告警恢复（一级）HighTemperatureAlarmRelease(Level1) 85±3 ℃
> MOS 温度
> 高温保护（二级）HighTemperatureProtection(Level2) 110±3 ℃
> MOS
> 高温一级保护恢复（二级）HighTemperatureProtectionRelease(Level2) 105±3 ℃
> Temperature
> 高温二级保护（三级 HighTemperatureProtection(Level3) 120±3 ℃
> 高温二级保护恢复（三级）HighTemperatureProtectionRelease(Level3) 115±3 ℃
> 一级&二级温度告警及保护延时Level1&Leve2HighTemperatureAlarm&ProtectionDelay 1±0.8 S
> 说明 三级温度告警及保护延时HighTemperatureAlarm&ProtectionDelay 0.5±0.4 S
> Description 逻辑说明：达到开启条件时，会触发告警或保护，告警不会关闭充放电MOS，保护时会关闭充放电MOS。
> Logic description: When the open condition is reached, alarm or protection will be triggered, alarm will not turn off the
> charging/dischargingMOS,andprotectionwillturnoffthecharging/dischargingMOS.
> 注：1、以上参数可设置；Note:1,theaboveparameterscanbeset;
> 4.9.
> 压差告警VoltageDifferenceAlarm
> 默认参数 单位
> 检测内容 Testcontent
> Defaultparameters Unit
> 压差过大一级告警Level1alarmofexcessivedifferentialpressure 0.5 V
> 压差告警 压差过大二级告警ExcessivedifferentialpressureLevel2protection 0.8 V
> Voltage 压差过大三级告警ExcessivedifferentialpressureLevel3protection 1 V
> Difference 压差过大一级告警恢复Level1alarmrecoveryofexcessivedifferentialpressure 0.3 V
> Alarm 压差过大二级告警恢复Excessivedifferentialpressure,level2protectionrecovery 0.5 V
> 压差过大三级告警恢复Excessivedifferentialpressure,level3protectionrecovery 0.8 V
> 一级&二级压差告警及保护延时Level1&level2Excessivedifferentialpressure
> 1±0.8 S
> Alarm&ProtectionDelay
> 延时Delay
> 三级压差告警及保护延时Level3ExcessivedifferentialpressureAlarm&Protection
> 0.5±0.4 S
> Delay
> 地址：东莞市松山湖区工业南路14号天安云谷7号楼21层 电话：0769-82822953
> Address：21/F,building7,Tian'anYungu,No.14,GongyeSouthRoad,SongshanhuDistrict,Dongguan TEL：0769-82822953
> 第 8 页 共 17 页
> 
> 东莞市达锂电子有限公司
> DongguanDalyElectronicsCo.,Ltd
> 注：1、以上参数可设置；Note:1,theaboveparameterscanbeset;
> 4.10.
> 温差告警TemperatureDifferenceAlarm
> 默认参数 单位
> 检测内容 Testcontent
> Defaultparameters Unit
> 温差一级告警FirstLevelTemperatureDifferenceAlarm 10±2 ℃
> 温差告警 温差一级告警恢复FirstLevelTemperatureDifferenceAlarmRecover 5±2 ℃
> Temperature 温差二级告警SecondLevelTemperatureDifferenceAlarm 15±2 ℃
> Difference 温差二级告警恢复SecondLevelTemperatureDifferenceAlarmRecover 10±2 ℃
> Alarm 温差三级告警ThirdLevelTemperatureDifferenceAlarm 20±2 ℃
> 温差三级告警恢复Th
> [이하 생략: 전체 34805자]
