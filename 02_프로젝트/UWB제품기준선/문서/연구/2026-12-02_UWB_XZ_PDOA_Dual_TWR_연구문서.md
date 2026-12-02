---
title: "UWB XZ PDoA + Dual-TWR 연구 문서 5종 요약"
date: 2026-12-02
tags:
  - UWB
  - 연구
  - PDoA
status: 연구·미채택
related:
  - "[[UWB제품기준선_허브]]"
  - "[[2026-12-02]]"
---

# UWB XZ PDoA + Dual-TWR 연구 문서 5종 요약 (2026-12-02)

> MD가 원본 5종을 읽기 전용으로 요약했다. 출하 기준선·25 Hz 보류는 해제하지 않으며, 연구 브랜치 문서는 채택이 아니다. 확인된 사실과 [추정]/[미확인]/REPORTED를 구분한다. 비밀값은 적지 않았다.

## 위치 선택 근거
- 볼트 `03_개발/_README.md`는 한시적 프로젝트 문서를 `02_프로젝트`에 두라고 한다. `03_개발/기술의사결정`·`SW`는 비어 있고(`.gitkeep`), 범용 ADR 자리이다.
- `02_프로젝트/UWB모듈화/문서`는 모듈 인터페이스 명세·견적·구조도 자리라 이 연구 설계 패키지와 맞지 않는다.
- `02_프로젝트/UWB제품기준선/문서`에 기존 UWB 기술 노트(핸드오버·조사·가이드)가 있다. 출하 문서와 섞이지 않게 **신규 하위 폴더 `문서/연구/`**에 이 요약만 추가했다. 기존 파일은 덮어쓰지 않았다.

## 원본 근거 (읽기 전용, 미이동·미수정)
- 경로: `C:\HIL\MULTI_ANCHOR_20261201\anchor\docs\research\`
- 브랜치 `codex/multi-anchor-integration`, HEAD `20e99df64d12d65d312a6a596ea2a6a00a3992b0` (2026-12-02 17:38:49 KST). 5종 모두 untracked(미커밋). 원본 저장소는 수정하지 않았다.
- 작업 기록: `WORK-20261202-1750-UWB-XZ-PDOA-DOCS`(767 B, sha256 `9E03FF15739FBDA79D4F4A65A7DD35C6FC6DDE6D4BCCE94B88AFF72068350C35`).

| 파일 | 크기(B) | mtime (PC 로컬) | sha256 |
|---|---:|---|---|
| `UWB_XZ_PDOA_DUAL_TWR_ARCHITECTURE.md` | 16,062 | 2026-12-02 17:45:51 | `3575FFC3EA82079F577F2F56D553F8F026B2BDAFD3E59F8AFC8C381479F6E2CC` |
| `UWB_XZ_PDOA_DUAL_TWR_OBSERVATION_MODEL.md` | 25,075 | 2026-12-02 17:45:52 | `9AEF5D378456EBF9B4ACA209D2CC1C23D91084D56DFFE951EEE9BA0F69DD3F08` |
| `UWB_ROBOT_REFERENCE_AUTO_ALIGNMENT.md` | 16,262 | 2026-12-02 17:45:53 | `F15ACA7CE5F5C0AACC10CA9C9CC24CE50217F512FAD2198525E79F02B2426C95` |
| `UWB_MULTI_SENSOR_FUSION_RESEARCH_PLAN.md` | 18,437 | 2026-12-02 17:45:55 | `8A5B2A55D00955F22A3C5EBB4A4A30ED7704726440C1898B1374969C939D3B2B` |
| `UWB_XZ_PDOA_DESIGN_DECISIONS.md` | 15,416 | 2026-12-02 17:45:55 | `3E86A5DC56AF48CF918314A80F5715018036A2D353EDA4426B6507B9A6405125` |

원본 근거 표기: 아키텍처는 「본부장 지시 전달(Ibo, 2026-12-02 17:15 KST)」, 결정 항목은 「[사용자 확정]」. 볼트에서는 **본부장 결정(Ibo 전달)**로 출처를 남긴다.

## 확정 구조 (본부장 결정, Ibo 전달)
- 좌우 분리 장착. A1(COM5·0x2001) PDoA = X축 전후, A2(COM6·0x2002) PDoA = Z축 상하, Y축 좌우 = Dual-TWR(D1·D2)+설치 기하. 최종 조합 X=A1 PDoA, Y=Dual-TWR, Z=A2 PDoA. (ARCHITECTURE §2, DESIGN_DECISIONS D1)
- **XY 직교 배열이 아니며, 상하 적층도 아니다.** (ARCHITECTURE §2.1, DESIGN_DECISIONS §3)
- MCU 물리 센터 보정과 로봇 기준 자동 정렬(호스트 층)은 별개. (DESIGN_DECISIONS D5, AUTO_ALIGNMENT §1)
- 실장 HUB 외부 출력 0x244는 **현재 A1 기반**. 원본은 HUB 연구 트리 `C:\HIL\HUB_DUAL_IF0_20261202`의 주석과 일치한다고 적었고, **HUB 실장 이미지는 미확인**이라고 명시. MD는 해당 cpp를 이번에 열지 않음 → 출력 실체는 [미확인], 문서 기재만 확인(VERIFIED 문서 문장). 제품 경로 변경은 Shadow 이후 별도 승인(D10, 제안).
- 임시 명칭 "XZ PDoA + Dual-TWR Spatial Fusion"은 제품명·확정 알고리즘이 아님(D2).
- 정확도·안정성은 실측 전까지 보장하지 않음(원본).

## 기존 NO-GO — 해제되지 않음 (DESIGN_DECISIONS §4~5 기준)
| 규칙 | 현재 상태(원본 §5.3) |
|---|---|
| Rear/Front Differentiation | **NOT SUPPORTED 유지**, 재검증 대상 |
| Standalone Absolute L/C/R | **NO-GO 유지**(PDoA 좌우 판정). Dual-TWR Y는 미검증 신규 주장 |
| PDoA ≠ 물리 AoA | **NOT ESTABLISHED 유지**. 통과 전 "물리 방향"이라 쓰지 않음 |
| PDoA 단독 조향 권한 | **NO-GO 유지** |

원본 결론: 모델(합성 계산)에서는 전후 거울 모호성이 사라질 수 있으나, 실제 신호 증거는 없고 어떤 NO-GO도 이 문서군이 해제하지 않는다. 재검증 요청 조건(설치 확정, 오너 별도 범위 승인, GT 데이터, 사전 합격 기준, 반복 재현)을 모두 충족하기 전에는 올리지 않는다(§5.4).

합성 계산 수치(예: 단일 앵커 LR에서 앞/뒤 위상 31.56° 동일, A1 X축이면 ±159.69°로 갈림, §5.2)는 **저장소 모델 코드 계산이며 실제 RF 실측이 아니다.**

## 보정값 충돌 (확정값으로 단정하지 않음)
원본 D4/[사용자 확정]은 A1 +118519 mdeg, A2 +174204 mdeg, valid=1, generation=1을 읽기 전용 입력으로 두고 변경·재캡처·삭제하지 말라고 한다. 동시에 K3·AUTO_ALIGNMENT §2.2는 **저장소에서 이 숫자를 찾지 못했다**고 한다. MD도 `docs` 아래에서 해당 숫자는 이 5종 안의 인용뿐이었다(저장 위치 TBD).

확인된 다른 기록(직접 대조):
- `docs/research/UWB_IDE_V2_MCU_SHADOW.md:45`(VERIFIED): 「현재 보정은 센터 17.379°, 세대 25, dirty=0」. `PDOA_RESP_MARGIN_RESEARCH.md:21`에도 같은 센터·세대 문구가 있다.
- `C:\HIL\MULTI_ANCHOR_20261201\state\trackA_com5\gw_cycle.json`(UTF-16, sha256 `5B2FFC6815DFADF33C3ED02D64CB58781F7E1E2F32488C86E48DA6AD8E7F3D26`, 52,186 B, VERIFIED 파일 내용): `calibration_center_mdeg`/`poll_mdeg` **−558**, `mcu_generation`/`calibration_generation` **25**.
- **인용 불일치(VERIFIED)**: DESIGN_DECISIONS K3과 AUTO_ALIGNMENT는 17.379°·세대 25의 근거를 `PDOA_DIRECTION_RESEARCH_CLOSEOUT.md:52`로 적는다. 실제 `:52`는 2026-11-24 복원·Flash SHA `95158767…`·UID 문단이며 **17.379°·세대 25 문구가 없다.**

따라서 +118519/+174204 gen=1, 17.379° gen25, −558 mdeg gen25는 **서로 다른 기록이며 확정 단일 값이 아니다.** 충돌로만 적는다.

## 충돌 문서 (본문 미수정, 볼트 사본 없음)
볼트(`TheRobotics`)에는 아래 파일의 사본이 없다. 원본만 가리킨다.

1. `C:\HIL\MULTI_ANCHOR_20261201\anchor\docs\contracts\uwb_heading_interface_and_go_no_go_v2.md` (17,312 B, sha256 `180D6A49D22095CD7A3A51711B373363C8C2324189216424251EE00F934B0F4F`, mtime 2026-12-01 15:41:38). §0.1(22–23, 34–38행, VERIFIED): 상부층 X(앞뒤) 페어 + 하부층 Y(좌우) 페어, 2층 적층, **90° 직교**, Z로만 분리. 이번 확정 구조(좌우 분리, Y=Dual-TWR)와 충돌(K1). 채택 상태는 원본도 저장소에서 확인되지 않음 [추정: 이전 설계안]. 같은 파일 46–47행은 REP-103(+X 전방, +Y 좌).
   - 본트리에도 동명 파일이 있음: `C:\Users\ryan\dev\embedded\UWB_STM32\02_stm32-dw3000-g474re\docs\contracts\uwb_heading_interface_and_go_no_go_v2.md` (17,300 B, sha256 `B810D8110BFE4E3F7CBA64542F99F539EE1CD0C155916166EF0DBE2313D235AA`) — **해시가 워크트리 사본과 다름**. 본문은 이번 줄 단위 대조를 하지 않음.
2. `C:\HIL\MULTI_ANCHOR_20261201\anchor\docs\research\UWB_SPATIAL_P7_CHECKPOINT.md` (2,973 B, 17행 VERIFIED): 「좌표계 X는 좌우, +Y는 정면, Z는 높이」— REP-103이 아닌 연구 좌표계(K2). 원본은 새 입력을 REP-103으로 통일하자고 **제안**(D3).

## 문서 5종 요지 (전문 미복사)
- **ARCHITECTURE**: 장착·데이터 흐름·Studio type 8 vs IF0 정보량. A1/A2 25 Hz LIVE·보정 완료는 [사용자 확정, 저장소 미확인]. A2 동시 운용 로그·`1T2A-sequential-validation.json`은 원본도 찾지 못함(§10).
- **OBSERVATION_MODEL**: 관측 연결은 순차, `simultaneous:false`, `rf_seq8` 단독 묶기 금지(D6). 좌표는 `UNIQUE_IN_SEARCH`만(D7).
- **AUTO_ALIGNMENT**: 호스트 정렬과 MCU φ0 보정의 분리, RA1–RA4로만 설치 파라미터를 올림(D9). 단일 정면 표본으로 확정하지 않음.
- **FUSION_RESEARCH_PLAN**: 알고리즘 후보는 기존 `P7_DUAL`·`MIXED_LS` 재사용 가능, 축 분리 폐형식은 비교 후보(D8, 제안). Phase C–J 실측은 별도 오너 승인(K5).
- **DESIGN_DECISIONS**: 결정 D1–D12, 정정 §3, 충돌 K1–K8, NO-GO §5, 미결 P1–P7.

다섯 문서는 구조·NO-GO·보정 미확인·충돌 처리에서 서로 모순되지 않는다. 차이는 K3의 CLOSEOUT:52 인용(위 불일치)과, 02 본트리 vs TRACK A의 go_no_go 해시 차이뿐이다.

## 유지 사항
- 25 Hz 보류 유지(세션·문서의 25 Hz 언급은 출하 보류 해제가 아님).
- 연구 브랜치·미커밋 문서는 관찰만, 미채택.
- 11/23 재캡처 표기 유지: 세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인(본부장 확인 대기, UWB 전달). 이번 자료는 그 표기를 바꾸지 않는다.

## 결정사항
- 확정 구조 D1·D2·NO-GO 유지를 볼트 요약에 반영한다. 출하·HUB 0x244 제품 경로는 변경하지 않는다.
- MCU 보정 세 갈래 기록은 충돌로 보류한다. 확정 φ0 저장 위치는 TBD.

## Action Item
| 항목 | 담당 | 기한 |
|---|---|---|
| 사용자 확정 φ0(+118519/+174204, gen=1)의 기록 위치·시각 확인(원본 U7/P1) | TBD | TBD |
| A2 25 Hz LIVE 근거 로그 위치(P2) | TBD | TBD |
| 이전 설계안(v2 적층) 채택 상태 확인(P6) | TBD | TBD |
| 좌표계 통일 범위(P7 체크포인트 입력 변환) 오너 결정(P7/D3) | TBD | TBD |
| NO-GO 재검증 시험은 오너 별도 범위 승인 전 착수하지 않음 | TBD | TBD |

## 미결
- 설치 기하(B, 오프셋, 축·부호, 간격, TAG 높이) U2–U6, 합격 기준 수치 P5, IF0 순번 판정 문서 위치 P3.
- `1T2A-sequential-validation.json` 경로 TBD.
- HUB 실장 이미지, 듀얼 IF0 미커밋 작업 트리 실체.
- go_no_go 본트리·워크트리 내용 차이.

## wiki-link 후보
- [[UWB제품기준선_허브]] · [[2026-12-02]]
- 볼트에 없는 원본(경로만): `uwb_heading_interface_and_go_no_go_v2.md`, `UWB_SPATIAL_P7_CHECKPOINT.md`, `UWB_IDE_V2_MCU_SHADOW.md`
