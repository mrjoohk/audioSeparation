# 무맥락 감사 처분표 (전건)

감사 보고서: [261125 리포트](../261125_0212_fresh_eyes_audit.md). 원 보고는 같은 폴더의 `raw_*.md`다. 근거 열이 빈 행은 인용 원문 대조와 본문 검토만 했고 실행 재현은 하지 않았다.

## 묶음

| 묶음 | 내용 | 포함 |
| --- | --- | --- |
| C01 | 없는 문서 uf_detail_motion.md 인용 | UFA-F-01, UFB-F-01, DOC-F-02 |
| C02 | 선언된 시험·증거 경로 부재 | UFA-F-80, UFB-F-03, DOC-F-24, INT-F-60, ML-F-33, EXP-F-46 |
| C03 | uf.md에 없는 UF를 구현·커버로 표기 | UFA-F-91, UFB-F-02, DOC-F-04, DOC-F-05, DOC-F-06, DOC-F-07, DOC-F-08 |
| C04 | Maekawa N 부호 설명 반대 | UFA-F-08, UFB-F-08, DOC-F-17 |
| C05 | 1 m 이내 감쇠 클램프 | UFA-F-26, UFA-F-27, UFB-F-09, DOC-F-16 |
| C06 | RT60 5 s 대 RIR 4 s 모순 | UFA-F-42, UFA-F-43, UFB-F-05, DOC-F-09, INT-F-32 |
| C07 | IF-W142 순서가 구현과 반대 | UFA-F-82, UFB-F-06, DOC-F-33, INT-F-49 |
| C08 | REQ-W03 TDOA 기준 성립 불가·표본 부족 | UFA-F-30, UFA-F-31, DOC-F-11, INT-F-51, INT-F-52 |
| C09 | 방위 부호 규약 불일치 | UFA-F-11, DOC-F-30, INT-F-10 |
| C10 | 바이노럴 ITD 좌우 반전과 순환 시험 | UFA-F-10, UFA-F-81, INT-F-53 |
| C11 | 후기 잔향 크기가 직접파에 비례 | UFA-F-12, UFA-F-13, UFA-F-14, DOC-F-56 |
| C12 | 차폐·회절 손실 모델 오류 | UFA-F-02, UFA-F-03, UFA-F-04, UFA-F-05, UFA-F-06, DOC-F-18, DOC-F-19 |
| C13 | 재질 α·RT60 문서 값 불일치 | UFA-F-49, DOC-F-41, DOC-F-43, INT-F-35, INT-F-36, INT-F-75, UFB-F-108 |
| C14 | 공기 흡음 값 근거 부재 | UFA-F-28, UFA-F-29, DOC-F-40, INT-F-34 |
| C15 | 대역 잔향 이중 감쇠 | UFA-F-34, DOC-F-32 |
| C16 | 누락 화자 0 dB 점수 | ML-F-02, EXP-F-34 |
| C17 | 판정 게이트가 열린 채 실패 | ML-F-04, ML-F-05, ML-F-06, ML-F-07, ML-F-08, EXP-F-03, EXP-F-04 |
| C18 | REQ-405 조건별 회귀 미판정·낡은 증거 | EXP-F-05, EXP-F-06 |
| C19 | cpWER 전환과 원음 기준선 | ML-F-09, EXP-F-16, EXP-F-17, DOC-F-60 |
| C20 | 원음 DER 기준선(동일 사본 2개) | ML-F-10, EXP-F-15 |
| C21 | REQ-303 배열 조항 미충족/미측정 | ML-F-12, EXP-F-08, EXP-F-09, DOC-F-61 |
| C22 | 요구사항 원문이 WER 그대로 | ML-F-11, EXP-F-18 |
| C23 | REQ-402 given 조건(SNR 5 dB·30 %) 미확인 | ML-F-74, EXP-F-19 |
| C24 | 추적표 verified의 의미 | EXP-F-07, ML-F-29 |
| C25 | REQ-304 미실행인데 verified | ML-F-30, EXP-F-13 |
| C26 | BlindTestGuard 실효성 | ML-F-22, EXP-F-02, EXP-F-23 |
| C28 | REQ-405 1 % 대 0.5 % 모순 | ML-F-36, EXP-F-39 |
| C29 | RT60 KL 정의·표본 내 판정 | ML-F-65, ML-F-66, EXP-F-38 |
| C30 | PESQ·STOI·기준 비교 부재 | ML-F-75, EXP-F-40 |
| C31 | 약한 고정 기준 모델 | ML-F-13, ML-F-14, EXP-F-28, DOC-F-63 |
| C32 | 진단 지표와 합격 지표 모순 | ML-F-31, EXP-F-14, DOC-F-57 |
| C33 | scene_id 경로 이탈과 외부 폴더 삭제 | UFB-F-67, INT-F-07 |
| C34 | GUI 가져오기 손실·실행 실패 | INT-F-01, INT-F-02, INT-F-03, INT-F-04 |
| C35 | 매뉴얼 예제·표가 실행과 다름 | INT-F-38, INT-F-39, INT-F-40, INT-F-41, DOC-F-44, DOC-F-45, DOC-F-46, DOC-F-51, DOC-F-73 |
| C36 | 지원 범위 서술 모순 | DOC-F-47, INT-F-44 |
| C37 | acoustic_role 무효 | UFA-F-68, DOC-F-52, INT-F-37 |
| C38 | 저장량 외삽 분모 | EXP-F-36, INT-F-57 |
| C39 | 비정량 수락 기준 | ML-F-69, ML-F-70, EXP-F-41 |
| C40 | dBFS 기준 혼용 | UFB-F-54, UFB-F-55, DOC-F-29, INT-F-26 |
| C41 | SNR 식 문서 오류(코드는 정상) | DOC-F-49, INT-F-27 |
| C42 | 성분 합 등식 조건 누락 | DOC-F-48, INT-F-28 |
| C43 | 정위 오차 측정법 미정의 | UFA-F-87, UFB-F-12, INT-F-54, DOC-F-42 |
| C44 | 확률적 수락 기준 오탐 | UFA-F-85, UFA-F-86, UFB-F-14, DOC-F-69 |
| C45 | α ±3σ 미절단 | UFA-F-59, UFB-F-11, DOC-F-28 |
| C46 | 방 치수·부피 범위 불일치 | UFA-F-55, UFA-F-56, UFB-F-10, UFB-F-71, DOC-F-14, INT-F-31 |
| C47 | 배치 워커 종료·피클 실패 | UFB-F-77, UFB-F-78, UFB-F-79 |
| C48 | 처리량 주장 | DOC-F-23, INT-F-55, INT-F-56 |
| C49 | size 주석 half-extents | UFA-F-69, UFB-F-18, INT-F-66 |
| C50 | SceneState 생성 책임 중복 | UFA-F-83, UFB-F-17, INT-F-80 |
| C51 | 실험 재현 정보 부족 | ML-F-62, EXP-F-31 |
| C52 | 요약표에 cpWER 없음 | ML-F-26, EXP-F-45 |
| C53 | DOA 중복 매칭 | ML-F-16, EXP-F-49 |
| C54 | 재현성 기준 MD5 대 RMS | DOC-F-12, INT-F-59 |
| C55 | 동적 씬 비결정 안내 | DOC-F-13, INT-F-64 |
| C56 | α=1 처리 | UFA-F-48, UFB-F-104, DOC-F-21 |
| C57 | −60 dB 기준 미정의 | UFA-F-88, UFB-F-13, DOC-F-27 |
| C58 | fit_rt60 목적과 구현 | UFA-F-38, DOC-F-20 |
| C59 | 타당성 검사가 차단하지 않음·DRR 범위 없음 | UFA-F-84, DOC-F-34, UFB-F-101, INT-F-30 |
| C60 | NOTSOFAR 간격 열거 누락 | INT-F-63, DOC-F-78 |
| C61 | DRR>0 기준 불성립 | DOC-F-10, INT-F-33 |
| C62 | 출력 파일 수 기준 오류 | DOC-F-26, INT-F-58 |
| C63 | 배열 오차 상한 | UFB-F-65, INT-F-50 |
| C64 | 판정 표 깨짐 | DOC-F-79, INT-F-76 |
| C65 | 생성 규모 환산 | ML-F-34, DOC-F-39 |
| C66 | FAQ signal_path | DOC-F-54, INT-F-74 |
| C67 | 틱 범위 처리 | UFA-F-71, UFB-F-20 |
| C68 | SceneState 배열·바이노럴 누락 | UFA-F-79, UFB-F-33 |
| C69 | 음속 설정 미관통·미검증 | UFA-F-90, UFB-F-68 |
| C70 | output_dir 무시 | INT-F-47, UFB-F-80 |

## 전건

| ID | 심각도 | 축 | 처분 | 재발 | 묶음 | 위치 | 지적(요약) | 트리아지 근거 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DOC-F-01 | CRITICAL | 오류 | ACCEPTED | NEW | — | PROJECT_SUMMARY.md:265 | 5×4×3 m(V=60, S=94)에서 0.206 s는 평균 α=0.5일 때의 값(0.161·60/47=0.2055)이며, 매뉴얼 부록의 콘크리트 α(500 Hz)=0.02로는 5… | 재현: 현재 코드 concrete 5×4×3 m 3.426 s |
| DOC-F-02 | CRITICAL | 환각 | ACCEPTED | NEW | C01 | W100000/uf.md:453 | W131–W134의 전체 I/O 계약 근거로 인용한 `uf_detail_motion.md`가 저장소 어디에도 없다(파일 존재 확인). UF-W132·W133·W134는 uf.md에… |  |
| DOC-F-03 | WARN | 오류 | ACCEPTED | NEW | — | reports/impl/uf_impl_report_20260321.md:184 | 수락 기준이 '정확히 6'인 항목이 26으로 나왔는데 [OK]와 전체 통과로 기록됐다. 같은 보고서 NOTE-01이 불일치를 공개하므로 은폐는 아니지만 통과 판정은 사실과 다르다. |  |
| DOC-F-04 | WARN | 오류 | ACCEPTED | NEW | C03 | W100000/uf.md:3 | 원 설계 §5의 UF는 80개이고 uf.md에는 47개 블록(원본 44 + 신규 3)만 있다. W132·W133·W134·W142·W144·W153·W154 전부 등 36개 UF의… |  |
| DOC-F-05 | WARN | 오류 | ACCEPTED | NEW | C03 | W100000/uf_if_coverage_review.md:48 | ✅로 인용된 UF-W142-02, W144-01/03, W151-03, W152-03, W153-01/03, W154-01/02는 uf.md에 블록 자체가 없다. 문서 자체 범례로… |  |
| DOC-F-06 | WARN | 오류 | ACCEPTED | NEW | C03 | W100000/uf_if_coverage_review.md:109 | 표 본문은 43행(✅36, ⚠️7, ❌0)이고 requirements.md의 AC는 37개라 35/25/8/2 어느 값도 재현되지 않는다. REQ-W05 정위 오차 <5° RMS,… |  |
| DOC-F-07 | WARN | 오류 | ACCEPTED | NEW | C03 | W100000/uf_if_coverage_review.md:115 | Stage 8 이전 필수 조치로 적은 UF-W122-05·W133-05가 uf.md·구현 보고서 어디에도 없는데 같은 날짜의 Stage 8 검증 계획이 확정됐다. GAP-02는 원… |  |
| DOC-F-08 | WARN | 오류 | ACCEPTED | NEW | C03 | reports/impl/uf_impl_report_20260321.md:116 | 구현 보고서가 UF-ID를 다른 기능에 다시 배정하고 IMPLEMENTED로 적었다(W151-03/04, W152-03/04, W134-03, W154-04). 씬 리플레이·정확도… |  |
| DOC-F-09 | WARN | 오류 | ACCEPTED | NEW | C06 | W100000/assumptions_and_constraints.md:13 | RT60>4 s이면 4.0 s 상한에서 감쇠가 60 dB에 못 미쳐(5 s면 48 dB) 세 조건을 동시에 만족할 수 없다. 3×RT60은 −180 dB 지점이라 근거 '−60 d… |  |
| DOC-F-10 | WARN | 오류 | ACCEPTED | NEW | C61 | W100000/verification_plan.md:96 | 문서 값 α≈0.02~0.03이면 Sabine RT60은 3.4–5.1 s, 임계거리는 약 0.2 m라 거리 미지정 DRR>0 dB는 통상 배치에서 성립하지 않는다. α=0.02이… |  |
| DOC-F-11 | WARN | 오류 | ACCEPTED | RECURRING(F-09) | C08 | W100000/requirements.md:44 | REQ-W03은 1/Fs 양자화와 2마이크 TDOA <1°를 함께 요구하고 마이크 간격·관측 조건이 없으며, 개선 설계가 양립 불가를 인정했는데도 요구사항 원문이 고쳐지지 않았다.… |  |
| DOC-F-12 | WARN | 모호함 | ACCEPTED | NEW | C54 | W100000/clarification_log.md:43 | 재현성 기준이 비트 동일·MD5 일치와 RMS/라운딩 허용을 같은 항목에 병기해 1 LSB 차이의 합격 여부가 정해지지 않는다. verification_plan:229는 'any … |  |
| DOC-F-13 | WARN | 오류 | ACCEPTED | NEW | C55 | USER_MANUAL.md:925 | 매뉴얼은 동적 씬에서 같은 시드라도 결과가 다를 수 있다고 안내하지만 제약 CC-04와 REQ-W14(동일 시드 동일 궤적)는 동일 결과를 요구한다. |  |
| DOC-F-14 | WARN | 오류 | ACCEPTED | NEW | C46 | W100000/clarification_log.md:18 | 지원해야 하는 30×20×10 m는 6000 m³로 같은 문서의 최대 5000 m³를 넘고, E2E-04의 2×2×2 m(8 m³)는 최소 10 m³ 미만이다. REQ-W01은 이… |  |
| DOC-F-15 | WARN | 모호함 | ACCEPTED | NEW | — | W100000/clarification_log.md:13 | 틱 길이가 20–50 ms, 10–50 ms(20–100 Hz), 10–100 ms로 세 가지다. 10 ms 틱이 유효한지 판정할 수 없다. |  |
| DOC-F-16 | WARN | 오류 | ACCEPTED | NEW | C05 | W100000/uf.md:265 | [0,1] 클램프 때문에 지원 거리 0.1–1 m 전 구간에서 감쇠가 1.0으로 고정되어 역거리 법칙(0.5 m→2.0)이 깨진다. 0.01 m 하한도 클램프 뒤에는 의미가 없다. |  |
| DOC-F-17 | WARN | 오류 | ACCEPTED | NEW | C04 | W100000/uf.md:382 | Maekawa/Fresnel 규약에서 그림자 영역은 N>0이고 N<0은 가시(조명) 영역이므로 괄호 설명이 반대다. 그대로 구현하면 그림자 속 경로의 손실이 0 dB가 된다. |  |
| DOC-F-18 | WARN | 오류 | ACCEPTED | NEW | C12 | W100000/requirements.md:200 | 10·log10(3+20N)은 N>4.85(4 kHz에서 경로차 약 0.21 m)면 20 dB, N>9.8이면 23 dB를 넘어 20 dB 상한과 ±3 dB 정확도가 충돌한다. U… |  |
| DOC-F-19 | WARN | 모호함 | ACCEPTED | NEW | C12 | W100000/uf.md:365 | REQ·IF는 옥타브 대역별 손실을 요구하지만 UF-W123-02는 주파수 무관 손실을 내고, 이를 UF-W123-03(Maekawa)과 합치는 규칙이 없다. UF-W124-01은… |  |
| DOC-F-20 | WARN | 오류 | ACCEPTED | NEW | C58 | W100000/uf.md:337 | 목표는 RT60 맞춤인데 출력에 조정된 RIR이 없고 알고리즘은 측정·편차 보고다. 그래서 0.3 s RIR에 0.5 s 목표를 준 시험은 오차가 약 200 ms라 통과할 수 없다… |  |
| DOC-F-21 | WARN | 오류 | ACCEPTED | NEW | C56 | W100000/uf.md:541 | Sabine 식은 α=1에서도 0.161V/S>0(5×4×3 m이면 0.103 s)을 주어 RT60=0이 되지 않는다(0은 Eyring 극한). RT60=0을 '유효'로 하면 같은… |  |
| DOC-F-22 | WARN | 모호함 | ACCEPTED | NEW | — | W100000/requirements.md:31 | 기준식이 Sabine/Eyring 중 무엇인지 정해지지 않았고 평균 α=0.5에서 둘은 약 39% 차이(0.206 대 0.148 s)라 ±15% 판정이 식 선택에 따라 뒤집힌다. … |  |
| DOC-F-23 | WARN | 오류 | ACCEPTED | NEW | C48 | W100000/requirements.md:65 | 요구사항은 8코어 합계, 검증 계획은 코어당이라 8배 차이가 난다. 보고된 8워커 1,578 RIR/s는 전자는 통과, 후자는 실패다. |  |
| DOC-F-24 | WARN | 오류 | ACCEPTED | RECURRING(F-12) | C02 | W100000/requirements.md:18 | requirements.md·uf.md·verification_plan.md·W1_requirements.md 등이 선언한 시험·벤치 파일 38종(test_*.py 33, benc… |  |
| DOC-F-25 | WARN | 오류 | ACCEPTED | NEW | — | W100000/verification_plan.md:18 | UF별 계획이라면서 W113, W114, W115, W131–W134, W141, W142, W144, W152–W155와 UF-W122-03, W123-02/04의 시험이 없다.… |  |
| DOC-F-26 | WARN | 오류 | ACCEPTED | NEW | C62 | W100000/verification_plan.md:134 | 4채널 ULA 출력이 '스테레오'로, 음원 2개의 참조를 포함하면 최소 3개인 파일이 2개로 적혀 기준을 판정할 수 없다. |  |
| DOC-F-27 | WARN | 모호함 | ACCEPTED | NEW | C57 | W100000/requirements.md:95 | dB의 기준값(통과대역·피크·프레임)과 측정 창이 없어 판정할 수 없고, 커버리지 검토는 부등호까지 반대로 적었다. 개선 설계 §12는 기준을 새로 해석해 시험했다. |  |
| DOC-F-28 | WARN | 오류 | ACCEPTED | NEW | C45 | W100000/uf.md:92 | 정규 표본을 [0,1]에서만 자르면 ±3σ 밖 값이 나와 출력 계약을 위반한다. 기본 σ=0.05는 콘크리트 α(0.02)보다 커서 약 1/3이 0으로 잘리고 평균 α가 편향된다. |  |
| DOC-F-29 | WARN | 오류 | ACCEPTED | NEW | C40 | W100000/uf.md:499 | UF 명세(풀스케일 전력=1 기준)와 개선 설계(AES17)는 잡음 전력이 3 dB 다르고 UF 명세가 갱신되지 않았다. `level_dbfs`·`−40 dBFS RMS`가 어느 … |  |
| DOC-F-30 | WARN | 오류 | ACCEPTED | NEW | C09 | W100000/requirements.md:79 | az=atan2(dx,dz)에서 +90°는 +x, 즉 왼쪽인데 REQ-W05는 90°를 오른쪽으로 정의해 좌우 부호가 반대다. REQ-W03·UF-W121-03은 방위 0 방향과 … |  |
| DOC-F-31 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:421 | UF-W124-02는 직접파 DOA의 HRTF 한 쌍을 RIR 전체(반사·꼬리 포함)에 컨볼루션해 모든 반사가 같은 방향에서 오게 되며, 개선 설계의 경로별 적용과 충돌한 채 남아… |  |
| DOC-F-32 | WARN | 모호함 | ACCEPTED | NEW | C15 | W100000/uf.md:329 | 입력 base_rir가 이미 감쇠된 RIR이면 대역 감쇠를 다시 곱할 때 유효 RT60이 조화 결합(0.5 s와 0.5 s → 0.25 s)으로 짧아진다. 비감쇠 입력인지 차분 감… |  |
| DOC-F-33 | WARN | 오류 | ACCEPTED | RECURRING(F-09) | C07 | W100000/if_list.md:149 | if_list·IT-W04는 배열 위치 오차(IF-W142)를 렌더와 마이크 응답 뒤에 두는데, 출력이 기하뿐이고 W143 입력은 신호라 오차가 파형에 반영될 경로가 없다. 개선 … |  |
| DOC-F-34 | WARN | 모호함 | ACCEPTED | NEW | C59 | W100000/if_list.md:198 | DRR 허용 범위가 어느 문서에도 수치로 없어 W155의 렌더 차단 기준을 판정할 수 없다. IF 출력(errors 포함)과 UF 출력(errors 없음, 예측값 포함)도 다르다. |  |
| DOC-F-35 | WARN | 오류 | ACCEPTED | NEW | — | W100000/assumptions_and_constraints.md:15 | Zoom 생성기는 12명+TV까지 허용해 AC-06 상한 8을 넘고 다른 제약 문서는 10이다. WBS:161이 정합 필요를 지적했지만 세 문서 모두 그대로다. |  |
| DOC-F-36 | WARN | 오류 | ACCEPTED | RECURRING(F-12) | — | design_md/W100000/W1_assumptions_and_constraints.md:12 | W1_*(REQ-001~008)와 W100000/*(REQ-W01~W15) 두 요구 집합이 방 크기(50,000 대 5,000 m³), RT60 하한(0.1 대 0.05 s), 샘… |  |
| DOC-F-37 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_requirements.md:53 | '동일 위치'와 d=1 m가 모순이고 방 크기·재질 없이 1차 반사 조건의 RT60 0.3 s를 ±0.03 s로 판정하라고 한다. '최소'이면서 '미만 제한'인 폴리곤 조건은 하한… |  |
| DOC-F-38 | WARN | 모호함 | ACCEPTED | NEW | — | design_md/W100000/W1_requirements.md:87 | 비율·오차·속도의 수치가 없어 검증할 수 없고 0.04 m(40 mm)는 밀리미터 수준의 예시가 아니다. |  |
| DOC-F-39 | WARN | 오류 | ACCEPTED | RECURRING(F-11) | C65 | design_md/W100000/W1_requirements.md:125 | 10만 시간과 10만 씬(10 s면 약 278시간)은 규모가 약 360배 다르다. REQ-W10 속도로 10만 시간을 만들면 약 36,000시간이 걸려 성능 목표의 근거가 어느 쪽… |  |
| DOC-F-40 | WARN | 환각 | ACCEPTED | NEW | C14 | W100000/verification_plan.md:43 | ISO 9613-2:1996 표 2의 4 kHz 계수는 22.9–88.8 dB/km(10 m에서 0.23–0.89 dB)라 ±0.01 dB 기준으로 어떤 표 조건과도 맞지 않는다(… |  |
| DOC-F-41 | WARN | 오류 | ACCEPTED | NEW | C13 | W100000/verification_plan.md:32 | 같은 콘크리트의 흡음 계수가 문서마다 다르고(500 Hz 0.03 대 0.02) 어느 쪽에도 출처가 없어 RT60 기댓값이 1.5배 흔들린다. |  |
| DOC-F-42 | WARN | 억지 | ACCEPTED | NEW | C43 | W100000/requirements.md:77 | ±45° 밖에서 방위 간격이 10~15°인 CIPIC 격자로 지각 3°를 달성한다는 근거가 없고 '지각 방향 오차'·'Rayleigh model'의 측정 절차가 정의되지 않았다. … |  |
| DOC-F-43 | WARN | 오류 | ACCEPTED | NEW | C13 | USER_MANUAL.md:776 | 부록 계수로 6×4×2.8 m의 Sabine RT60(500–1000 Hz)은 콘크리트 3.5–5.2 s, 벽돌 2.6–3.5 s, 목재 1.0–1.5 s라 표가 2–8배 작다. … |  |
| DOC-F-44 | WARN | 오류 | ACCEPTED | NEW | C35 | USER_MANUAL.md:788 | 누적 Manhattan 필터로는 1/2/3/5/8차가 6/24/62/230/832개인데 표는 해당 차수만의 개수(4n²+2 = 6/18/38/102/258)에 가까운 값을 섞어 적… |  |
| DOC-F-45 | WARN | 오류 | ACCEPTED | NEW | C35 | USER_MANUAL.md:357 | 장애물 수는 인원+2(TV·테이블)라 5명이면 7, 4명이면 6인데 예상 출력은 각각 8, 7로 하나씩 많고 같은 매뉴얼의 스모크 예시와 모순된다. |  |
| DOC-F-46 | WARN | 오류 | ACCEPTED | NEW | C35 | USER_MANUAL.md:379 | §4 예상 출력이 §7에서 폐기한다고 선언한 파일명(`receiver_*.wav`, `rir_{src}_{rec}.wav`)을 그대로 쓴다. |  |
| DOC-F-47 | WARN | 오류 | ACCEPTED | NEW | C36 | USER_MANUAL.md:766 | 같은 매뉴얼이 이동·지향성·바이노럴을 거부한다고도, 지원한다고도 쓴다. 개선 설계 §2 지원표와 §9도 §12의 dynamic_v1·경로별 수음기 도입 뒤 갱신되지 않았다. |  |
| DOC-F-48 | WARN | 오류 | ACCEPTED | NEW | C42 | USER_MANUAL.md:727 | `mixture`는 감도·이득이 적용된 열화 후 신호이고 reference는 열화 전이라, gain_db·sensitivity_db가 0이 아니면 클리핑·코덱이 없어도 등식이 깨진… |  |
| DOC-F-49 | WARN | 오류 | ACCEPTED | NEW | C41 | design_md/W100000/W1_audit_remediation_design.md:98 | 분자 y_s는 이득·감도 적용 전, 분모 잡음은 이득 적용 후라 SNR 라벨이 gain_db(와 감도)만큼 틀린다. 예를 들어 gain 12 dB면 SNR이 12 dB 낮게 기록된… | 코드는 같은 단에서 계산(정상). 문서만 오류 |
| DOC-F-50 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:64 | 선언한 정규식은 `a__b`를 허용해 '단일 밑줄' 규칙과 다르다. 단일 밑줄만 허용해도 ID 양끝 밑줄(`a_`+`b` 대 `a`+`_b` → `a___b`)이면 역변환이 모호하… |  |
| DOC-F-51 | WARN | 오류 | ACCEPTED | NEW | C35 | USER_MANUAL.md:583 | 공개 예제가 재질 맵 없이 호출하지만 저장소 함수는 `material_map`이 필수 인자라 예제는 TypeError로 끝난다. Sabine 식도 재질 없이는 계산할 수 없다. |  |
| DOC-F-52 | WARN | 환각 | ACCEPTED | NEW | C37 | USER_MANUAL.md:873 | 설계·UF 어디에도 장애물 acoustic_role이 RT60을 바꾸는 계산이 없어(Sabine은 방 면 재질, 장애물은 폐색만) 안내한 효과의 근거가 없다. 반사성 물체 추가가 … |  |
| DOC-F-53 | WARN | 오류 | ACCEPTED | NEW | — | USER_MANUAL.md:192 | 규칙대로면 예시 테이블(너비 0.9·1.1 m)의 앞줄은 Z=1.25·1.65인데 예시는 0.85·1.1이다. 예시의 음원은 의자와 같은 XZ에 놓여 규칙과 다른 배치를 'Zoom… |  |
| DOC-F-54 | WARN | 오류 | ACCEPTED | NEW | C66 | USER_MANUAL.md:896 | FAQ는 음성 주입이 Python 인자로만 가능하다고 하지만 같은 매뉴얼 §7은 설정 `signal_path`를 지원한다. §5-2의 carpet 예시 주석 RT60 0.42 s도… |  |
| DOC-F-55 | WARN | 오류 | ACCEPTED | NEW | — | PROJECT_SUMMARY.md:179 | PROJECT_SUMMARY는 최종 수정 2026-03-23으로 표기한 채 11월 버그(BUG-06~12)는 넣고 STUB·테스트 수(~240)·로드맵은 3월 상태로 남겨 HUTU… |  |
| DOC-F-56 | WARN | 억지 | ACCEPTED | NEW | C11 | design_md/W100000/W1_audit_remediation_design.md:129 | 꼬리 크기를 직접파 진폭에 비례시키면 거리와 거의 무관해야 할 확산장이 1/d로 변해 꼬리 기준 DRR이 거리에 둔감해지는데, 0.1의 물리·실측 근거나 대안(확산장 에너지) 비교… |  |
| DOC-F-57 | WARN | 오류 | ACCEPTED | NEW | C32 | design_md/W100000/W1_audit_remediation_design.md:232 | §6.2는 DER을 합격 조건에서 제외하고 표에도 DER 행이 없는데, 이후 REQ-402 판정은 DER −5 %p를 §6.2 승인 규칙의 합격 조건으로 쓴다. |  |
| DOC-F-58 | WARN | 모호함 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:230 | §6.2의 보류 사유는 20세션 미만뿐인데 24세션인 blind4는 CI 상한>0을 '보류'로 판정했다. 점추정만 통과하고 CI가 실패한 경우의 처분이 문서에 정의되지 않았다. |  |
| DOC-F-59 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:742 | 시간순 결합 WER을 '수용 지표가 아니다'라고 결론지으면서 REQ-405 합격은 같은 지표로 판정한다. 유지 사유가 '개정 범위 밖' 외에 없다. |  |
| DOC-F-60 | WARN | 억지 | ACCEPTED | NEW | C19 | design_md/W100000/W1_audit_remediation_design.md:600 | 지표 교체로 원음 기준이 0.446→0.838로 커져 상대 −15%의 의미가 바뀌는데 임계값 유지의 근거가 없다(지표 교체 자체는 사전 진단 규칙이 있음). 593행은 blind에… |  |
| DOC-F-61 | WARN | 억지 | ACCEPTED | NEW | C21 | design_md/W100000/W1_audit_remediation_design.md:743 | REQ-303은 방 B 이득과 미지 배열 3종 반감 두 조건인데 배열 조건은 §14의 다른 모델(합성 강건 모델)에서만 확인됐고 v4-real은 학습에 쓴 배열로만 판정했다. 서로… |  |
| DOC-F-62 | WARN | 억지 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:737 | REQ-303은 blind2 미달→blind3 충족→blind4 미달→blind5 통과로 '마지막 세트'가 상태를 덮어쓰는데, blind5가 더 쉬웠다는 스스로의 관찰과 반복 시험… |  |
| DOC-F-63 | WARN | 억지 | ACCEPTED | NEW | C31 | design_md/W100000/W1_audit_remediation_design.md:506 | '고정 기준 모델'이 blind2의 v1 base에서 blind3부터 v2 base로 바뀌었는데, v2 base는 dev·blind3·blind4에서 v1 base보다 약하고(−0… |  |
| DOC-F-64 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:237 | 보정(cal) 모델을 보정에 쓴 같은 dev 회의의 SI-SDRi로 고르고 CORAL도 SI-SDRi CI만으로 채택해, §6.3의 '적합에 쓰지 않은 세션·§6.2 태스크 이득·… |  |
| DOC-F-65 | INFO | 오류 | ACCEPTED | NEW | — | reports/impl/uf_impl_report_20260321.md:192 | ISM 필터 과제는 NOTE-01인데 STUB-02로 잘못 참조했다. PROJECT_SUMMARY 표의 UF 열 합은 87인데 합계는 ~46이고 파일 수는 23 대 22로 어긋난다… |  |
| DOC-F-66 | INFO | 오류 | ACCEPTED | NEW | — | W100000/design_analysis_report.md:22 | 표에는 적정 판정 단계가 0개(PARTIAL 6, MISSING 3)인데 3/9로, UF는 80개인데 64개로, 명확화 항목은 10개인데 8개로 적혔다. 생성하겠다던 `if_dec… |  |
| DOC-F-67 | INFO | 억지 | ACCEPTED | NEW | — | W100000/design_analysis_report.md:115 | R-02는 W160000·W170000·W180000 신설을 권고했지만 if_list는 R-02를 근거로 W155 하나만 만들고 재현성·성능 IF의 기각 사유가 없다. |  |
| DOC-F-68 | INFO | 오류 | ACCEPTED | NEW | — | PROJECT_SUMMARY.md:190 | 같은 ID 체계(P-04~P-08)가 두 문서에서 서로 다른 문제를 가리켜(예: HRTF는 P-06 대 P-08) 해결 여부를 추적할 수 없다. IF-W155도 요약은 오케스트레이… |  |
| DOC-F-69 | INFO | 모호함 | ACCEPTED | NEW | C44 | W100000/requirements.md:111 | 시드가 고정되지 않으면 올바른 구현도 KS 검정에서 5%, 이항분포 ±10(1.49σ)에서 약 12–14% 확률로 실패한다. |  |
| DOC-F-70 | INFO | 오류 | ACCEPTED | NEW | — | W100000/assumptions_and_constraints.md:32 | IEEE float WAV는 PCM 형식이 아니고 WAV는 프레임 인터리브라 'PCM'·'channel-major' 모두 저장 형식과 맞지 않는다(PCM 태그 오기는 실제 결함의 … |  |
| DOC-F-71 | INFO | 오류 | ACCEPTED | NEW | — | W100000/verification_plan.md:40 | 16000/343=46.65이고 UF 정의는 반올림이므로 기댓값은 47이다. ±1 허용으로 통과하지만 46을 정답으로 적으면 절삭 구현을 잡지 못한다. |  |
| DOC-F-72 | INFO | 환각 | ACCEPTED | NEW | — | W100000/clarification_log.md:39 | CIPIC의 고도 간격은 360/64=5.625°이고 5°는 방위 ±45° 구간에만 해당한다(검증: https://www.ece.ucdavis.edu/cipic/wp-content… |  |
| DOC-F-73 | INFO | 환각 | ACCEPTED | NEW | C35 | USER_MANUAL.md:143 | 배율의 측정 근거가 문서 어디에도 없고, 잔향 꼬리·컨볼루션·저장 비용은 차수와 무관하므로 전체 시간 3배는 뒷받침되지 않는다. |  |
| DOC-F-74 | INFO | 환각 | ACCEPTED | NEW | — | USER_MANUAL.md:935 | HUTUBS는 96세트이며 1·96번은 FABIAN 더미 헤드의 반복 측정, 22·88번은 같은 사람의 반복 측정이라 96명이 아니다(검증: https://core.ac.uk/do… |  |
| DOC-F-75 | INFO | 오류 | ACCEPTED | NEW | — | README.md:1 | 저장소 README가 이 프로젝트 설명이 아니라 시작 팩 템플릿이며, 안내하는 두 스크립트는 이 저장소에 없다(라이브러리 루트 기준 문구). |  |
| DOC-F-76 | INFO | 억지 | REJECTED-JUSTIFIED |  | — | design_md/W100000/W1_audit_remediation_design.md:270 | 입력 계약을 벗어난 경계 좌표를 쓰는 시험을 유효 좌표로 고치지 않고 판정을 '최대 피크'에서 '첫 도달'로 완화했다. 근거는 기록됐으나 배치를 고치는 대안 비교가 없다. | 설계 §8(270행)에 시험 변경 근거가 있다 |
| DOC-F-77 | INFO | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:154 | 두 번의 이름 변경 사이에 중단되면 최종 폴더가 없는 상태가 남아 원자적이지 않고, 그 상태의 복구 규칙이 문서에 없다. |  |
| DOC-F-78 | INFO | 오류 | ACCEPTED | NEW | C60 | design_md/W100000/W1_audit_remediation_design.md:546 | WER 기준 1위는 v3-real이므로 '일치한다'는 SI-SDRi에만 참이다. 반지름 4.25 cm 6등분 원에서는 ch0–ch1이 7.36 cm(√3·r)일 수도 있어 간격 열… |  |
| DOC-F-79 | INFO | 오류 | ACCEPTED | NEW | C64 | design_md/W100000/W1_audit_remediation_design.md:227 | 표 중간의 문단·빈 줄이 표를 끊어 합격 규칙 두 행(회귀·불확실성)과 시험 변경 한 행이 헤더 없는 조각이 됐고, 절 순서가 8→10→9→11이다. |  |
| DOC-F-80 | INFO | 오류 | ACCEPTED | NEW | — | design_md/WBS_Overview_3D_Audio_Separation.md:104 | WBS §7의 '현재 상태'는 2026-11-20 기준(씬 실행 중단, W2–W4 설계 단계)으로 남아 매뉴얼 §12의 현황과 반대다. |  |
| DOC-F-81 | INFO | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_stage_diagnosis.md:12 | design_md의 실제 파일은 `W1_assumptions_and_constraints.md`·`W1_requirements.md`이고 clarification_log.md는 W… |  |
| UFA-F-01 | CRITICAL | 환각 | ACCEPTED | NEW | C01 | W100000/uf.md:453 | 계약 생략의 근거로 든 uf_detail_motion.md가 저장소 파일시스템과 git 전체 이력(`git log --all`) 어디에도 없다. 그 결과 IF-W132·W133·W… |  |
| UFA-F-02 | WARN | 오류 | ACCEPTED | NEW | C12 | src/simulator/uf/w123_occlusion.py:378 | Maekawa 감쇠를 차폐 손실에서 빼므로 주파수가 높을수록 손실이 작아져 Maekawa(10log10(3+20N), N∝f)와 추세가 반대다. 실측: 벽 중심이 0.6 m 벗어난… | 재현: 0.6 m 편심 12.54→0.70 dB(125→4k) |
| UFA-F-03 | WARN | 오류 | ACCEPTED | NEW | C12 | src/simulator/uf/w123_occlusion.py:374 | 회절 모서리 대신 물체 중심을 쓰므로 물체가 가시선 정중앙을 막으면 N=0, gain 0이 되어 전 대역 20 dB 평탄(실측 [20,20,20,20,20,20])이 되고 주파수 … | 재현: 정중앙 전 대역 20 dB |
| UFA-F-04 | WARN | 오류 | ACCEPTED | NEW | C12 | src/simulator/uf/w123_occlusion.py:379 | 물체별 손실을 상한 없이 누적하여 설계의 loss ∈ [0, 20] dB(if_list.md:100, requirements.md:200)를 위반한다. 실측: 벽 3개에서 대역별·… | 재현: 벽 3개 60 dB |
| UFA-F-05 | WARN | 오류 | ACCEPTED | NEW | C12 | src/simulator/uf/w123_occlusion.py:196 | 비율이 물체 자신의 투영면적/자신의 최대면적이라 가시선과의 상대 위치를 전혀 쓰지 않아 uf.md:370의 '부분 차폐→비례, 무차폐→0 dB'가 구현되지 않았다. 실측: 경로에서… | 범위 축소: 엔진은 가시성 검사로 걸러 경로 밖 물체는 0 dB(재현). 부분 차폐 비례만 유효 |
| UFA-F-06 | WARN | 모호함 | ACCEPTED | NEW | C12 | W100000/uf.md:369 | 선분은 단면적이 0이라 '가시선 내 물체 단면 비율'의 분모·분자가 정의되지 않으며, 이 손실과 UF-W123-03 Maekawa 손실의 결합 규칙도 문서에 없다. 또 AM-03 … |  |
| UFA-F-07 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w123_occlusion.py:299 | uf.md:394의 'threshold=0 → always re-evaluate'를 위반한다(실측: 변위 0, threshold 0 → updated=False). 'First c… |  |
| UFA-F-08 | WARN | 오류 | ACCEPTED | NEW | C04 | W100000/uf.md:382 | 관례상 N<0은 그림자 영역이 아니라 조명 영역이므로 설명이 반대다. 또 코드의 delta=d1+d2-d는 삼각부등식상 음수가 될 수 없어 이 분기가 도달 불가이고 N→0+에서 −… |  |
| UFA-F-09 | WARN | 오류 | ACCEPTED | NEW | — | tests/unit/test_w123_occlusion.py:289 | docstring은 'loss_db > 0'을 검증한다고 하나 단언은 0도 통과시키는 공허 조건이다. test_large_obstacle_more_loss(:133, `>=`)도 … |  |
| UFA-F-10 | WARN | 오류 | ACCEPTED | NEW | C10 | src/simulator/uf/w124_rir_rendering.py:393 | 양의 방위(오른쪽 음원)에서 오른쪽 귀 필터를 '지연'시켜 ITD가 반대다(실측 az=+90°, fs=16k: 피크 L=63, R=74 표본). 같은 함수의 ILD는 오른쪽을 키우… | 재현: 활성 경로 binaural_response에서 오른쪽 음원의 오른쪽 귀 피크가 74, 왼쪽 63표본 |
| UFA-F-11 | WARN | 오류 | ACCEPTED | NEW | C09 | src/simulator/uf/w121_direct_path.py:227 | 오른손 Y-up에서 +Z를 바라보면 오른쪽은 forward×up = z×y = −x인데 코드와 테스트는 +X를 '오른쪽(+90°)'으로 정의해 IF-W114 'Right-hand … |  |
| UFA-F-12 | WARN | 오류 | ACCEPTED | NEW | C11 | src/simulator/uf/w124_rir_rendering.py:208 | direct_amplitude가 차폐 이득을 포함하므로 잔향 꼬리까지 감쇠되어 uf.md:409 'apply occlusion loss to direct path'를 위반한다. 실… | 재현: 20 dB 차폐에서 200 ms 이후 꼬리도 −16.6 dB |
| UFA-F-13 | WARN | 억지 | ACCEPTED | NEW | C11 | src/simulator/uf/w124_rir_rendering.py:91 | 계수 0.1의 근거·출처가 없고 직접음에 비례시켜 확산장이 거리 불변이라는 물리와 달리 1~16 m 전 구간에서 DRR이 −5.21 dB로 고정된다(실측). 설계(uf.md)에도 … | 범위 축소: 실제 엔진에서 DRR은 1→16 m에 −3.8→−16.0 dB로 변한다. 꼬리 성분만 직접파에 비례 |
| UFA-F-14 | WARN | 오류 | ACCEPTED | NEW | C11 | src/simulator/uf/w122_reverberation.py:251 | 표본당 분산이 fs와 무관하게 고정되어 꼬리 총에너지가 fs에 비례한다. 동일 장면의 실측 DRR이 8k −2.15, 16k −5.21, 48k −10.10 dB로 달라진다. | 재현: 8k −5.27 / 16k −6.22 / 48k −8.65 dB |
| UFA-F-15 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w124_rir_rendering.py:224 | 측정 실패·비유한 시 목표(추정)값을 표시 없이 rt60_measured_s에 기록하므로 '측정값' 필드가 측정이 아닌 값이 될 수 있다(REQ-W11의 measured RT60 … |  |
| UFA-F-16 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w124_rir_rendering.py:228 | path_response가 FIR을 반환하면 직접음이 수십~백여 탭에 퍼지는데 창은 ±1표본이라 직접음 에너지가 잔향으로 집계된다. 실측: 무향·반사 없음 + 합성 HRTF FIR… |  |
| UFA-F-17 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w124_rir_rendering.py:298 | 대역 합이 전대역 통과가 아니어서 6대역이 동일해도 합 응답이 교차점에서 깊은 노치를 가진다(실측 최소 −24.9 dB @342 Hz, 354 Hz −19.0, 707 Hz −16… |  |
| UFA-F-18 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w124_rir_rendering.py:622 | scipy 'same'은 full 결과의 중앙을 잘라 인과 RIR에서 앞 (N_rir−1)/2 표본(직접음 포함)을 잃고 시간이 앞당겨진다. 실측: 500탭 Dirac RIR의 출… | 활성 경로는 mode=full |
| UFA-F-19 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w124_rir_rendering.py:494 | AM-04/UF-W124-02가 요구하는 CIPIC DB, 구면 보간, subject_id 미존재 KeyError, 격자 밖 DOA 경고가 모두 미구현이다(합성 HRTF·bilin… | USER_MANUAL.md:935와 매니페스트 hrtf.model=synthetic_sphere가 합성임을 밝힌다 |
| UFA-F-20 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:433 | interpolate_rir_segment(w124:565)는 선형 보간만 수행하며 시간 왜곡 경로가 없다. '큰 위상차'의 임계값도 정의되지 않았다. |  |
| UFA-F-21 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:410 | generate_static_rir에 두 경고가 모두 없고 테스트도 없다(실측 DRR −13.2, −17.5 dB에서도 설계된 경고 경로 부재). |  |
| UFA-F-22 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:407 | ImageSource에는 절대 위치만 있어 mic_pos·c 없이는 지연을 계산할 수 없으므로 계약이 불충분하고, 코드는 late_tail 대신 ReflectionData/Late… |  |
| UFA-F-23 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w124_rir_rendering.py:135 | DirectPath.air_atten_db·doppler_factor와 OcclusionResult.loss_db_per_band가 RIR 합성(w124) 어디에도 쓰이지 않아 A… | 확인: propagation이 band 손실·공기 흡음을 쓰지 않음 |
| UFA-F-24 | WARN | 오류 | ACCEPTED | NEW | — | tests/unit/test_w124_rir_rendering.py:169 | REQ-W04 수락 기준은 DRR > 40 dB인데 30 dB로 완화했고 α=1.0 무향 설정도 쓰지 않는다. mixing_time 500 ms로 꼬리가 RIR 길이 밖이 되어 실… |  |
| UFA-F-25 | WARN | 오류 | ACCEPTED | NEW | — | tests/unit/test_w124_rir_rendering.py:401 | OLA 블록은 2048(w124:46)인데 입력이 512라 블록이 한 번만 돌아 overlap-add 경로가 검증되지 않는다. 다른 OLA 테스트(:394, 1000표본)도 동일하… |  |
| UFA-F-26 | WARN | 오류 | ACCEPTED | NEW | C05 | src/simulator/uf/w121_direct_path.py:134 | 유효 거리 0.1~1 m(AC-08)에서 감쇠를 1.0으로 잘라 REQ-W03 역거리 법칙과 어긋난다(0.1 m에서 10 대신 1, −20 dB). 반사 경로는 gain/dist로… |  |
| UFA-F-27 | INFO | 오류 | ACCEPTED | NEW | C05 | W100000/uf.md:265 | 기본 ref=1 m에서 [0,1] 클램프가 1 m 이내를 모두 1로 만들어 0.01 m 하한과 'distance=0 → clamp to 0.01 m' 엣지 케이스가 사문이다. |  |
| UFA-F-28 | WARN | 환각 | ACCEPTED | NEW | C14 | src/simulator/uf/w121_direct_path.py:35 | 온·습도 조건 없이 ISO 값이라 하지만 250 Hz 0.6·500 Hz 1.4 dB/km는 공개 값(10°C/70% 1.0·1.9, 20°C/70% 1.1·2.8, 15°C/50… | 재계산: ISO 9613-1 10 °C/70 %는 250 Hz 1.04, 500 Hz 1.92 dB/km(코드 0.6, 1.4) |
| UFA-F-29 | INFO | 억지 | ACCEPTED | NEW | C14 | tests/unit/test_w121_direct_path.py:192 | 기대값이 구현 상수표(0.0038 dB/m)를 되풀이한 순환 검증이라 ISO 값과의 일치를 증명하지 못한다. |  |
| UFA-F-30 | WARN | 오류 | ACCEPTED | RECURRING(F-09) | C08 | W100000/requirements.md:44 | 같은 REQ의 '2-mic TDOA angular error < 1°'(:48)와 모순된다: 16 kHz 1표본=2.14 cm 경로차로 5 cm 간격 정면 부근에서 약 25°에 해… |  |
| UFA-F-31 | WARN | 모호함 | ACCEPTED | RECURRING(F-09) | C08 | W100000/requirements.md:48 | 마이크 간격·Fs·추정기·신호·끝방향 제외 여부·통계량(최대/평균)이 없어 판정할 수 없고, 직접경로 UF에는 SNR을 만드는 잡음 입력이 없다. 매니페스트 단위 테스트에도 이 기… |  |
| UFA-F-32 | INFO | 오류 | ACCEPTED | NEW | — | W100000/uf.md:289 | 입력 계약은 음원 방사속도 하나뿐이라 v_obs가 정의되지 않으며 코드는 c/(c−v_r)이다(w121:300). v>c이면 실측 doppler −6.0으로 docstring의 '… |  |
| UFA-F-33 | INFO | 오류 | ACCEPTED | NEW | — | W100000/uf.md:278 | 코드는 ValueError를 던지고(w121:213) PositionError 타입은 정의되지 않았다. 범위 표기 (−π/2, π/2]·(−π, π]도 asin/atan2의 폐구간… |  |
| UFA-F-34 | WARN | 오류 | ACCEPTED | NEW | C15 | src/simulator/uf/w122_reverberation.py:334 | 이미 감쇠 중인 RIR에 목표 감쇠를 다시 곱해 1/T=1/T_base+1/T_target이 되므로 docstring 'each band has the requested RT60'… | 비활성 함수(호출처 없음) |
| UFA-F-35 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w122_reverberation.py:341 | 피크를 항상 1로 정규화해 절대 레벨(1/r, DRR 기준)이 소실된다(실측: 입력을 1e−3배 해도 출력 피크 1.0). I/O 계약의 octave_centers 입력도 없고 5… | 비활성 함수 |
| UFA-F-36 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w122_reverberation.py:398 | 절단된 RIR의 EDC는 끝에서 인위적으로 −60 dB 아래로 떨어져 '짧으면 T20 외삽'(uf.md:342)이 발동하지 않고 RT60이 RIR 길이로 포화된다. 실측: RT60… |  |
| UFA-F-37 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w122_reverberation.py:415 | T20은 −5~−25 dB 구간(×3)인데 코드는 −5~−20 dB(×4, 즉 T15)이고 docstring은 'slope * 3'이라 서로 다르다. idx_20>=N 분기에서는 … |  |
| UFA-F-38 | WARN | 오류 | ACCEPTED | NEW | C58 | W100000/uf.md:337 | Goal은 '조정'이지만 Algorithm과 fit_rt60은 측정·편차 보고만 하며, 엣지 케이스 'Energy decays faster than target → adjust l… |  |
| UFA-F-39 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:318 | rt60_s=0, mixing_time 0에서 ZeroDivisionError가 나고(실측, w122:256) 아니면 길이 1 배열을 반환하며, mixing_time이 RIR보다 … |  |
| UFA-F-40 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:306 | 실측: 30×30×5 m·order 10에서 경고 0건, L=0인 방에서 오류 없이 이미지 6개를 반환한다. 범위 밖 order도 무음 clip된다(w122:117). |  |
| UFA-F-41 | WARN | 오류 | ACCEPTED | NEW | — | W100000/assumptions_and_constraints.md:41 | w122에는 ray tracing이 없고 MeshRoom에는 surfaces/surface_ids가 없어(types.py:61-68) 재질 할당·반사 계산이 불가능하다. IF-W1… |  |
| UFA-F-42 | WARN | 오류 | ACCEPTED | NEW | C06 | W100000/assumptions_and_constraints.md:13 | RIR 상한 4.0 s(AC-05)로 RT60 5 s는 끝에서 −48 dB에 그쳐 REQ-W04 'energy must decay ≥ 60 dB'와 IF-W122 'energy <… |  |
| UFA-F-43 | INFO | 모호함 | ACCEPTED | NEW | C06 | W100000/assumptions_and_constraints.md:14 | 3×RT60은 −180 dB 지점이라 근거 'Energy cutoff at −60 dB'가 규칙을 설명하지 못한다. |  |
| UFA-F-44 | WARN | 억지 | ACCEPTED | NEW | — | W100000/requirements.md:62 | 5×4×3 m에서 Sabine 0.5 s(α≈0.206)이면 Eyring 예측은 0.447 s(−10.7%)라 물리적으로 타당한 ISM이 기준을 벗어날 수 있고, REQ-W02는 … |  |
| UFA-F-45 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w122_reverberation.py:253 | 코드(:256)는 진폭에 exp(−6.9t/RT60)을 적용하며 그것이 60 dB 정의에 맞으므로 주석이 틀렸다(다음 줄의 e^(−ln10^6·t/T)와도 모순). |  |
| UFA-F-46 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w122_reverberation.py:55 | _wall_hits는 존재하지 않고(실제 중첩 함수 _hits) _reflect_coord 자체도 호출되지 않는 중복 구현이다. |  |
| UFA-F-47 | INFO | 오류 | ACCEPTED | NEW | — | tests/unit/test_w122_reverberation.py:58 | '26개까지 가능'이라는 docstring은 order<=ism_order로 거르는 현재 코드(w122:165, 정확히 6개)와 맞지 않는 낡은 설명이다. test_uniform_… |  |
| UFA-F-48 | WARN | 오류 | ACCEPTED | NEW | C56 | W100000/uf.md:541 | Algorithm의 Sabine 식은 α=1에서 0.161V/S>0(5×4×3 m면 0.103 s)이며 0이 되는 것은 Eyring이다. AC-04 하한 0.05 s와 비교하면 R… |  |
| UFA-F-49 | WARN | 오류 | ACCEPTED | NEW | C13 | W100000/requirements.md:31 | 코드 기본 concrete의 500 Hz α는 0.03(w112:36)이고 테스트도 0.03을 쓴다. Sabine RT60이 1.5배 달라지는 수치 표류다. |  |
| UFA-F-50 | WARN | 모호함 | ACCEPTED | NEW | — | W100000/requirements.md:27 | σ는 저장·직렬화만 되고 w122/w124 어디에서도 쓰이지 않으며 수락 기준도 없다. |  |
| UFA-F-51 | INFO | 환각 | UNVERIFIABLE |  | — | W100000/assumptions_and_constraints.md:19 | ISO 354:2003은 1/3옥타브 100~5000 Hz 대역을 규정하므로 '옥타브 125–4000 Hz'를 ISO 354 측정 대역이라 한 것은 공개 내용과 다르다(https:… | ISO 354 원문 열람 불가(U-의존 게이트, DOC-U-08) |
| UFA-F-52 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w111_room_geometry.py:363 | uf.md:53은 mesh 체적을 발산정리로 구하라 하지만 코드는 AABB 부피로 10/5000 m³를 판정한다(실측 사면체 27.0 vs 참값 4.5 m³). 테스트는 모서리만 … |  |
| UFA-F-53 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w111_room_geometry.py:95 | hall의 arch_height는 dict에 저장만 되고 표면·체적·AABB에 반영되지 않는다(15×8×5, arch 9 → 체적 600 m³, 높이 5). 설계에도 corrido… |  |
| UFA-F-54 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:30 | import_mesh_geometry에는 빈 파일 검사와 삼각화 경고가 없고 선언 테스트 test_mesh_import도 없다. 매니페스트 단위 테스트는 이 함수를 import조차… |  |
| UFA-F-55 | WARN | 오류 | ACCEPTED | NEW | C46 | src/simulator/uf/w111_room_geometry.py:77 | AC-03은 각 변 1–30 m인데 하한 0.5 m, 상한 없음이라(테스트는 L=50 m를 정상 생성) 설계 문서 간(uf.md:18 vs AC-03)·코드 간 범위가 표류한다. |  |
| UFA-F-56 | WARN | 모호함 | ACCEPTED | NEW | C46 | W100000/uf.md:54 | REQ-W01/AC-02는 10–5000 m³를 제약이라 하고 IF-W111은 Constraint로 적지만 UF와 코드는 경고만 하므로 위반 시 차단 여부의 책임 소재가 불명확하다… |  |
| UFA-F-57 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:70 | register()는 무음 clip이며(w112:145) 실측 경고 0건이다. 테스트도 경고를 확인하지 않는다. |  |
| UFA-F-58 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:82 | 코드는 미할당 surface를 경고 없이 default로 채우고 material_assignments의 오타 surface_id는 무시한다(실측 {'flor':'carpet'} →… |  |
| UFA-F-59 | WARN | 오류 | ACCEPTED | NEW | C45 | W100000/uf.md:92 | 코드는 [0,1]만 clip하고 3σ 절단을 하지 않아 계약을 어긴다(실측 1000시드×6대역 중 13건 초과). σ=0에서 'unchanged'도 이름이 _varied로 바뀌고 … |  |
| UFA-F-60 | WARN | 오류 | ACCEPTED | NEW | — | tests/unit/test_w112_material.py:180 | 이름은 공백 이름 거부 검증이지만 실제 입력은 빈 문자열 ""이라 앞 테스트의 중복이며 공백 이름은 검증되지 않는다(본문 주석에 자인). |  |
| UFA-F-61 | INFO | 억지 | ACCEPTED | NEW | — | src/simulator/uf/w112_material.py:35 | 재질 흡음계수 8종의 출처·측정 조건이 코드와 설계 어디에도 없고 σ 0.05도 근거가 없다. |  |
| UFA-F-62 | INFO | 오류 | ACCEPTED | NEW | — | W100000/if_list.md:58 | '최소 6'이지만 MaterialSpec은 정확히 6개만 허용한다(types.py:106). 검증도 assert라 -O에서 사라지고 α 범위는 생성자에서 검사하지 않는다. |  |
| UFA-F-63 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w113_obstacle.py:128 | Y축도 벽 여유 0.3 m 안에서 균등 추출해 의자·탁자가 공중에 뜬다(실측 바닥면 높이 0.30~1.94 m, 평균 1.06 m). 바닥에 서는 경우는 너무 큰 물체뿐이다. |  |
| UFA-F-64 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w113_obstacle.py:140 | 배치는 여유 0으로 겹침만 보지만 check_collisions 기본은 물체 간 0.3 m라 배치 결과가 자체 검증을 위반한다(실측 7물체 200시드 중 81시드, 테스트 fixt… |  |
| UFA-F-65 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/types.py:145 | rotation_y를 무작위로 부여하면서(w113:129) AABB는 회전을 무시하므로 충돌·벽 여유·가시선 판정이 실제 자세와 다르다. |  |
| UFA-F-66 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w113_obstacle.py:85 | 명시 위치는 방 안·충돌·여유 검사를 모두 건너뛴다(실측 10 m 방에 x=50 m 배치, 경고 0). IF-W113 'No inter-object collision; min 0.… |  |
| UFA-F-67 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:122 | 코드는 경고 후 skip하고(w113:117-124) 테스트도 경고를 고정한다(test_w113:126). 설계와 반대 동작이다. |  |
| UFA-F-68 | INFO | 모호함 | ACCEPTED | NEW | C37 | W100000/uf.md:129 | visibility_test와 ISM이 acoustic_role을 전혀 읽지 않아 모든 물체가 차폐체로 동작하며 role의 효과가 문서에도 없다. |  |
| UFA-F-69 | INFO | 오류 | ACCEPTED | NEW | C49 | src/simulator/types.py:138 | aabb는 size/2를 쓰므로 size는 전체 치수이고 ObjectSpec 주석(:126)과도 모순된다. |  |
| UFA-F-70 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w113_obstacle.py:193 | 실제 기본 맵은 7종(tv, monitor 등 포함)이다. serialize_obstacle_layout도 파일에는 list, 반환은 {'objects': list}라 docstr… |  |
| UFA-F-71 | WARN | 오류 | ACCEPTED | NEW | C67 | src/simulator/uf/w114_transforms.py:198 | uf.md:198의 'clamp + warning'과 :197의 'linear interpolation for sub-tick query'가 미구현이다(실측 경고 0건). 음수 t… |  |
| UFA-F-72 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:210 | 실측 TypeError(None/float)이며 테스트가 없다. 또 계약에 tick_duration(코드 tick_rate_hz)이 없어 알고리즘을 계산할 수 없고 Goal의 'u… |  |
| UFA-F-73 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w114_transforms.py:121 | uf.md:185 'apply convention alignment if needed'와 달리 WorldFrame의 origin·Z-up이 전혀 적용되지 않는다. 또 IF-W114… |  |
| UFA-F-74 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w114_transforms.py:32 | src가 아닌 저장소 루트를 넣어 자체 스모크(`python w114_transforms.py`)가 ModuleNotFoundError: simulator로 실패한다(실측). 다른… |  |
| UFA-F-75 | INFO | 환각 | REJECTED-TRIVIAL |  | — | src/simulator/uf/w114_transforms.py:22 | OpenGL 관례는 열벡터·열우선(M·v)이라 '행벡터 규약이 OpenGL과 일치'라는 서술은 부정확하다. | 동작과 무관한 주석의 비유 |
| UFA-F-76 | INFO | 오류 | ACCEPTED | NEW | — | W100000/if_list.md:71 | WorldTransformGraph 생성 함수가 w114에 없고 입력 LocalFrame(types.py:167)도 쓰이지 않는다. UF 4개 어디에도 이 산출물이 없다. |  |
| UFA-F-77 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:239 | 역직렬화 함수가 없고 _serialize_room은 표면·정점을 버려 왕복 동등이 불가능하다. test_serialize_roundtrip 군은 일부 필드만 비교한다. |  |
| UFA-F-78 | WARN | 오류 | ACCEPTED | NEW | — | W100000/if_list.md:79 | 단조 증가를 검사하는 코드·테스트가 없다(assemble_scene_state는 무상태). clamp 시에도 tick_id=999인 채 tick 1 데이터를 담아 시각과 내용이 어… |  |
| UFA-F-79 | WARN | 오류 | ACCEPTED | NEW | C68 | src/simulator/uf/w115_scene_state.py:128 | 모든 수신기를 비배열·비바이노럴로 고정해 SceneState에 배열/바이노럴 정보를 실을 수 없고 입력 계약에도 통로가 없다. REQ-W05·IF-W142 소비 경로가 끊긴다. |  |
| UFA-F-80 | WARN | 오류 | ACCEPTED | RECURRING(F-12) | C02 | W100000/uf.md:19 | uf.md가 선언한 테스트 파일(test_room_geometry, test_material_db, test_obstacle, test_transforms, test_scene_s… |  |
| UFA-F-81 | WARN | 오류 | ACCEPTED | NEW | C10 | W100000/uf.md:423 | REQ-W05 수락 기준(ILD>5 dB@2 kHz, 정면 ITD<50 µs)을 검사하는 테스트가 없고 test_w124의 BRIR 테스트는 좌우가 '다르다'만 본다(:267). … |  |
| UFA-F-82 | WARN | 오류 | ACCEPTED | RECURRING(F-09) | C07 | W100000/if_list.md:148 | W142가 렌더링(W134)·마이크 응답(W141) 뒤에 놓이고 W143의 입력은 mic_filtered_signal뿐이라 유효 위치·clock skew가 전파 계산에 들어갈 데이… |  |
| UFA-F-83 | WARN | 모호함 | ACCEPTED | NEW | C50 | W100000/if_list.md:127 | W115와 W133이 모두 SceneState를 산출하고 W133은 W115를 하류로 지정하지만 W115 입력에는 W133 출력이 없어 생성 책임과 순서가 불명확하다. |  |
| UFA-F-84 | INFO | 모호함 | ACCEPTED | NEW | C59 | W100000/if_list.md:198 | '모든 렌더링 전'이라면서 하류 차단은 IF-W122만 적었고(:200) 'DRR range'의 수치가 어느 문서에도 없다. |  |
| UFA-F-85 | WARN | 오류 | ACCEPTED | NEW | C44 | W100000/requirements.md:233 | 500회 Bernoulli(0.1)의 P(40≤X≤60)=0.883이라 올바른 구현도 약 11.7% 확률로 실패한다(σ=6.7). |  |
| UFA-F-86 | WARN | 모호함 | ACCEPTED | NEW | C44 | W100000/requirements.md:111 | 변위가 축별 성분인지 노름인지 미정(노름이면 정규분포가 아님)이며 p>0.05는 귀무가설 참에서도 5% 실패한다. |  |
| UFA-F-87 | WARN | 모호함 | ACCEPTED | NEW | C43 | W100000/requirements.md:81 | 'Rayleigh model' 정위 추정기와 'perceived direction'(:77) 측정법이 정의·인용되지 않아 관측 불가능한 기준이다. |  |
| UFA-F-88 | INFO | 모호함 | ACCEPTED | NEW | C57 | W100000/requirements.md:95 | 기준(0 dB 레퍼런스: 풀스케일/국소 에너지)과 측정 창이 없어 판정이 갈린다. |  |
| UFA-F-89 | INFO | 오류 | ACCEPTED | NEW | — | W100000/assumptions_and_constraints.md:46 | 코드 OLA 블록은 fs와 무관한 2048표본(16 kHz 128 ms, w124:46)이다. |  |
| UFA-F-90 | WARN | 오류 | ACCEPTED | NEW | C69 | W100000/assumptions_and_constraints.md:18 | compute_full_occlusion은 c를 받지 않아 maekawa 기본 343을 쓰고(w123:376), ISM 최대거리(w122:159)와 합성 HRTF(w124:361)… |  |
| UFA-F-91 | INFO | 모호함 | ACCEPTED | NEW | C03 | W100000/uf.md:480 | UF 번호가 W141-01/-03, W143-01/-03으로 건너뛰고 IF-W142·W144·W153·W154에는 UF가 하나도 없어 IF→UF 추적이 끊긴다. |  |
| UFB-F-01 | CRITICAL | 오류 | ACCEPTED | NEW | C01 | W100000/uf.md:453 | IF-W131~W134의 전체 I/O 계약 근거로 인용된 uf_detail_motion.md가 저장소 어디에도 없다(git ls-files 및 find 결과 0건). W132/W1… |  |
| UFB-F-02 | WARN | 오류 | ACCEPTED | NEW | C03 | src/simulator/uf/w132_receiver_trajectory.py:3 | uf.md에는 UF-W132-*, W133-*, W134-*, W142-*, W144-*, W153-*, W154-* 블록이 하나도 없고 W141은 01·03, W143은 01·0… |  |
| UFB-F-03 | WARN | 오류 | ACCEPTED | RECURRING(F-12) | C02 | W100000/uf.md:542 | 선언된 테스트 파일이 저장소에 없다(실제는 tests/unit/test_w155_validation.py이며 해당 이름의 테스트도 없음). REQ의 test_trajectory_g… |  |
| UFB-F-04 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w134_dynamic_render.py:157 | W132/W133/W134/W152에는 대응 단위 테스트(tests/unit/test_w132*·w133*·w134*·w152*)가 없다. REQ-W06 수락 기준(클릭 < −60… | tests/integration/test_stage6_rendering.py:30,40이 정적 동등·클릭을 검사한다(U-의존 해소) |
| UFB-F-05 | WARN | 오류 | ACCEPTED | NEW | C06 | W100000/assumptions_and_constraints.md:13 | RT60 5.0 s를 허용하면서 RIR 길이는 4.0 s로 제한하고(AC-05, REQ-W04) 동시에 RIR 끝까지 60 dB 이상 감쇠를 요구해, RT60 > 4 s에서는 두 … |  |
| UFB-F-06 | WARN | 오류 | ACCEPTED | RECURRING(F-09) | C07 | W100000/if_list.md:137 | 어레이 위치 오차(W142)가 렌더링(W134) 이후 단계로 배치되어 EffectiveArrayGeometry가 RIR 계산에 반영될 수 없고, 다음 IF-W143의 입력에도 ge… |  |
| UFB-F-07 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | W100000/uf.md:493 | 마이크 응답이 렌더 후 신호(직접음+반사+다중 화자 혼합)에 적용되는데 단일 DOA 이득 하나만 곱하므로, 반사음·타 화자의 입사각별 지향성이 표현되지 않는다. 다중 소스 혼합 신… | receiver_models.py:4-7이 같은 문제를 적고 경로별 적용으로 대체했다 |
| UFB-F-08 | WARN | 오류 | ACCEPTED | NEW | C04 | W100000/uf.md:382 | Maekawa 관례에서 N>0이 음영(가시선 차단), N<0이 조명 영역이므로 괄호 설명이 반대이다. 381행(N>0에서 손실)과도 모순된다(검증: https://www.firge… |  |
| UFB-F-09 | WARN | 오류 | ACCEPTED | NEW | C05 | W100000/uf.md:265 | [0,1] 클램프 때문에 허용 거리 0.1~1.0 m(AC-08) 전 구간에서 감쇠가 1.0으로 고정되어 같은 블록의 inverse-distance law 목표와 모순되고, 0.0… |  |
| UFB-F-10 | WARN | 오류 | ACCEPTED | NEW | C46 | W100000/uf.md:18 | AC-03은 각 변 1–30 m를 제약으로 두는데 UF는 0.5 m 미만만 오류로 하고 30 m 상한은 검사하지 않는다. |  |
| UFB-F-11 | INFO | 오류 | ACCEPTED | NEW | C45 | W100000/uf.md:92 | 출력 계약은 ±3σ 한정을 보장하지만 Algorithm Summary는 [0,1] 클립만 하므로 가우시안 표본이 ±3σ를 넘을 수 있다. |  |
| UFB-F-12 | WARN | 모호함 | ACCEPTED | NEW | C43 | W100000/requirements.md:81 | 'Rayleigh model'에 의한 정위 오차 산출식·참조가 정의되지 않아 5° RMS를 측정할 수 없다. |  |
| UFB-F-13 | INFO | 모호함 | ACCEPTED | NEW | C57 | W100000/requirements.md:95 | −60 dB의 기준 레벨(풀스케일/인접 세그먼트 RMS)과 측정 창이 정의되지 않았다. |  |
| UFB-F-14 | INFO | 오류 | ACCEPTED | NEW | C44 | W100000/requirements.md:233 | 500개 독립 Bernoulli(0.1)의 표준편차는 6.7이라 ±10은 약 1.5σ이며 올바른 구현도 시드의 약 12%에서 벗어난다. 테스트는 10 s/50±10이 아니라 2 s… |  |
| UFB-F-15 | INFO | 오류 | ACCEPTED | NEW | — | W100000/requirements.md:217 | 코드는 양 끝점을 포함해 10 s·50 Hz에서 501틱을 생성한다(재현: 501). |  |
| UFB-F-16 | INFO | 환각 | UNVERIFIABLE |  | — | W100000/assumptions_and_constraints.md:19 | ISO 354 측정은 1/3 옥타브 대역(100–5000 Hz)으로 수행되는 것으로 확인되어 125–4000 Hz 옥타브 6대역을 'ISO 354 measurement bands'… | ISO 354 원문 열람 불가(U-의존 게이트, DOC-U-08) |
| UFB-F-17 | INFO | 모호함 | ACCEPTED | NEW | C50 | W100000/if_list.md:127 | IF-W115와 IF-W133이 모두 SceneState 생성을 출력으로 가지며 W133은 W115의 상류로 적혀 있어 조립 책임이 불명하다. w133은 자체 _assemble_s… |  |
| UFB-F-18 | WARN | 오류 | ACCEPTED | NEW | C49 | src/simulator/types.py:138 | 주석은 half-extents라 하지만 aabb는 size/2를 반폭으로 사용(=전체 크기)하므로 주석을 믿는 호출자의 장애물은 절반 크기로 처리된다. |  |
| UFB-F-19 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/types.py:232 | 타입 계약은 어레이 중심 상대 좌표인데 create_array_template은 center_pos를 더한 월드 좌표를 저장한다(재현: center [1,2,3] → [0.975,… |  |
| UFB-F-20 | INFO | 오류 | ACCEPTED | NEW | C67 | src/simulator/types.py:197 | UF-W115-01의 'clamp + warning'과 달리 경고가 없고 음수 tick_id는 뒤에서부터의 틱을 조용히 반환한다. |  |
| UFB-F-21 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w131_trajectory.py:108 | 속도 상한 초과 시 velocity 필드만 자르고 위치는 그대로 두어 궤적이 2 m/s를 위반하고 위치-속도가 불일치한다(재현: linear 2 s → 실제 19.8 m/s·기록 … |  |
| UFB-F-22 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w131_trajectory.py:388 | 명시적 static 위치는 방 안이면 margin 0으로 통과해 REQ-W14의 벽 이격 ≥ 0.5 m가 강제되지 않는다(재현: [0.01,0.01,0.01] 통과). W132의 … |  |
| UFB-F-23 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w131_trajectory.py:176 | 감쇠 0.85와 step_std=0.3√dt의 정상상태는 50 Hz에서 3축 RMS 0.138 m/s, 1 kHz에서 0.031 m/s로(재현) 목표 0.3과 다르고 tick ra… |  |
| UFB-F-24 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:458 | 구현은 callable이 아니라 SourceTrajectory를 반환하며 uf의 params dict 입력도 **kwargs이다. |  |
| UFB-F-25 | INFO | 오류 | ACCEPTED | NEW | — | tests/unit/test_w131_trajectory.py:196 | 주석은 '~1 m'인데 허용치가 1.5 m이고 정답 거리는 해석적으로 0이라 보간 오류를 검출하지 못한다. |  |
| UFB-F-26 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w132_receiver_trajectory.py:40 | 실제 식은 yaw를 Z축, pitch를 Y축, roll을 X축에 적용하는 ZYX 공식이라 Y-up 규약과 다르다(재현: yaw=90° → [0,0,0.707,0.707], Y축 기… | 재현: yaw 90° → [0,0,0.707,0.707]. W121 DOA가 이 쿼터니언을 쓴다(UFB-U-07 해소) |
| UFB-F-27 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w132_receiver_trajectory.py:91 | 틱(50 Hz)마다 σ=15° 증분을 누적하므로 각속도 RMS가 약 800°/s(재현 800.3)로 고개 운동으로 성립하지 않고 tick rate에 따라 물리량이 변하며 σ의 근거… |  |
| UFB-F-28 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w132_receiver_trajectory.py:262 | robot 스윕 주기가 duration에 고정되어 짧은 장면에서 속도 제한이 없다(재현: 6×5 m 방, 5 s → 6.33 m/s). W132에는 REQ-W14 속도 상한 검사·… |  |
| UFB-F-29 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w132_receiver_trajectory.py:307 | add_jitter는 설정만 되고 읽히지 않으며 UF-W132-03 add_pose_estimation_error도 궤적 생성 경로에서 호출되지 않아 포즈 오차 모델이 사문이다. |  |
| UFB-F-30 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w133_sync.py:95 | tick_rate_hz를 사용하지 않고 궤적 간 rate 일치도 검사하지 않아 100 Hz 소스와 50 Hz 수신기가 인덱스로 묶인다(재현: 101 상태, 경고 없음). IF-W1… |  |
| UFB-F-31 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w133_sync.py:61 | 모든 소스가 항상 active이고 이벤트 타임라인을 SceneState에 반영하는 함수가 없어 일부 구간만 발화하는 정상 타임라인은 validate_temporal_alignmen… |  |
| UFB-F-32 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w133_sync.py:213 | 길이가 다른 입력은 zip으로 조용히 잘리고, 종료<시작이나 장면 밖 시작은 경고 없이 start_tick > end_tick인 빈 구간을 만든다(재현: 500/100, 50/25… |  |
| UFB-F-33 | WARN | 오류 | ACCEPTED | NEW | C68 | src/simulator/uf/w133_sync.py:70 | array_config/is_binaural을 채우지 않아 조립된 SceneState에서 어레이·바이노럴 정보가 항상 기본값(None/False)이 된다. |  |
| UFB-F-34 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w133_sync.py:354 | 스모크의 타임라인은 전 구간 active이므로 mismatch가 아니라 일치하며 결과를 assert하지도 않는다. |  |
| UFB-F-35 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w134_dynamic_render.py:288 | 동적 렌더가 직접음 임펄스 스텁만 써 room·materials·obstacles를 무시하므로 반사·잔향·차폐가 없고 IF-W134/REQ-W06 동적 렌더를 구현하지 않는다. 설… | 설계 W1_audit_remediation_design.md:302가 w134를 정상 경로에 연결하지 않는다고 적었고, 코드도 scene_pipeline.render_dynamic을 쓴다 |
| UFB-F-36 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w134_dynamic_render.py:193 | 대칭 Hann과 50% hop은 COLA를 만족하지 않고 첫·끝 half-hop이 페이드된다. 정적 장면에서 정적 컨볼루션 대비 오차가 전체 −19.3 dB, 내부 −59.3 dB… | 설계 W1_audit_remediation_design.md:302가 w134를 정상 경로에 연결하지 않는다고 적었고, 코드도 scene_pipeline.render_dynamic을 쓴다 |
| UFB-F-37 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w134_dynamic_render.py:134 | 스텁 RIR 길이(2×segment)를 넘는 지연은 마지막 샘플로 잘못 놓인다(재현: 1024탭·48 kHz·20 m → 1023, 실제 2799 샘플). AC-08 최대 25 m… | 설계 W1_audit_remediation_design.md:302가 w134를 정상 경로에 연결하지 않는다고 적었고, 코드도 scene_pipeline.render_dynamic을 쓴다 |
| UFB-F-38 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w134_dynamic_render.py:187 | tick rate가 하드코딩되고 인자도 없어 다른 rate의 scene_states를 주면 샘플-틱 매핑이 틀린다. | 설계 W1_audit_remediation_design.md:302가 w134를 정상 경로에 연결하지 않는다고 적었고, 코드도 scene_pipeline.render_dynamic을 쓴다 |
| UFB-F-39 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w134_dynamic_render.py:175 | 실제 반환은 소스를 합산한 1차원 [N]이다(재현 shape (16000,)). IF-W134의 다채널 출력과도 다르며 어레이 채널 개념이 없다. | 설계 W1_audit_remediation_design.md:302가 w134를 정상 경로에 연결하지 않는다고 적었고, 코드도 scene_pipeline.render_dynamic을 쓴다 |
| UFB-F-40 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w134_dynamic_render.py:86 | 세그먼트가 길수록 이동 추적이 거칠어지는데 accurate가 가장 길고, 샘플 수 고정이라 16 kHz에서 128 ms·8 kHz에서 256 ms로 REQ-W06의 10–100 m… | 설계 W1_audit_remediation_design.md:302가 w134를 정상 경로에 연결하지 않는다고 적었고, 코드도 scene_pipeline.render_dynamic을 쓴다 |
| UFB-F-41 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w134_dynamic_render.py:357 | 실제 통계에는 세그먼트별 시간이 없고 avg_elapsed_ms_per_pair만 있다. |  |
| UFB-F-42 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w141_mic_response.py:121 | 선형위상 FIR의 군지연(255샘플, 16 kHz에서 15.9 ms)을 보상하지 않고 앞을 남겨 잘라 출력이 지연되고 끝이 손실된다(재현: 지연 255, N=200 신호의 출력 에… | 범위 축소: 주파수응답 단계는 활성 경로에서 건너뜀. 대역 제한은 64표본 지연 재현 |
| UFB-F-43 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w141_mic_response.py:181 | 0.25+0.75cosθ는 hypercardioid 계수이고 supercardioid는 약 0.37+0.63cosθ이다(검증: https://ougfc.montana.edu/rma… | 비활성 경로(receiver_models가 0.37 사용) |
| UFB-F-44 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w141_mic_response.py:215 | 1차 지향성의 후방 로브(역위상)를 0으로 잘라 supercardioid 후방 로브가 사라지고 figure8은 abs로 극성이 소실된다(재현: 180° → 0.0, 같은 식의 원값… | 비활성 경로 |
| UFB-F-45 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w141_mic_response.py:190 | UF-W141-03은 pattern_fn(az, el)을 계약으로 하나 구현은 el을 무시해 el=90° 카디오이드 이득이 0.5가 아니라 1.0이 된다(재현). | 비활성 경로 |
| UFB-F-46 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w141_mic_response.py:92 | Nyquist 초과 빈을 Nyquist로 접어 그 이득을 Nyquist 값으로 쓴다(재현: fs=8 kHz, 8 kHz 빈 −40 dB → 3.9 kHz에서 −19 dB, 경고 없… |  |
| UFB-F-47 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w141_mic_response.py:109 | 필터 설계 실패 시 예외 대신 항등 필터로 진행해 설정과 다른 데이터가 경고만 남기고 생성된다. |  |
| UFB-F-48 | INFO | 오류 | ACCEPTED | NEW | — | W100000/uf.md:485 | 구현이 필수로 요구하는 freq_bins_hz가 I/O Contract에 없어 빈 주파수가 정의되지 않는다. |  |
| UFB-F-49 | INFO | 오류 | ACCEPTED | NEW | — | tests/unit/test_w141_mic_response.py:110 | 평탄 응답 테스트가 전력 ±6 dB만 보아 255샘플 지연·파형 오차를 검출하지 못하고 supercardioid·비평탄 응답 테스트가 없다. |  |
| UFB-F-50 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w142_array_geometry.py:91 | custom 토폴로지는 nominal 좌표를 받을 방법이 없어(IF-W142·REQ-W07 입력 미지원) 전 소자가 한 점이 되고, 사용자가 넣은 effective_position… |  |
| UFB-F-51 | WARN | 오류 | ACCEPTED | NEW | — | tests/unit/test_w142_array_geometry.py:59 | 축별 ±3σ 클립이므로 3D 변위 상한은 3√3σ인데 테스트는 노름 ≤3σ를 불변식으로 단언한다. 시드 200개 중 38개에서 위반(최대 7.57 mm, 재현)되어 시드 42에 의… |  |
| UFB-F-52 | INFO | 오류 | ACCEPTED | NEW | — | tests/unit/test_w142_array_geometry.py:64 | REQ-W07은 1000개 어레이의 KS 검정을 요구하나 100개·x축만 검정한다. |  |
| UFB-F-53 | INFO | 모호함 | REJECTED-JUSTIFIED |  | — | src/simulator/uf/w142_array_geometry.py:176 | 'clock skew'(통상 주파수 편차)라는 용어로 정수 고정 오프셋만 생성하며 이를 신호에 적용하는 함수가 W14x에 없다. | scene_pipeline.py의 _shift가 혼합음·참조에 적용한다(U-의존 해소) |
| UFB-F-54 | WARN | 오류 | ACCEPTED | NEW | C40 | W100000/uf.md:499 | 코드는 AES17 기준으로 이를 2로 나누므로(3.01 dB 차) 설계와 불일치하며 설계에는 dBFS 기준 정의가 없다. |  |
| UFB-F-55 | WARN | 오류 | ACCEPTED | NEW | C40 | src/simulator/uf/w143_noise_gain.py:144 | 같은 모듈에서 add_self_noise는 AES17(풀스케일 사인=0 dBFS), AGC는 RMS 1.0=0 dBFS를 써 3.01 dB 다르다(재현: target −20 → A… |  |
| UFB-F-56 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w143_noise_gain.py:64 | NaN noise_floor는 두 비교가 모두 False라 범위 검증을 통과해 출력 전체가 NaN이 된다(재현). |  |
| UFB-F-57 | WARN | 오류 | ACCEPTED | NEW | — | tests/unit/test_w143_noise_gain.py:122 | model_channel_snr의 기능인 채널별 목표 SNR 달성을 어떤 테스트도 측정하지 않는다(모양·변화 여부만 확인). |  |
| UFB-F-58 | WARN | 오류 | ACCEPTED | NEW | — | W100000/requirements.md:230 | apply_codec_artifacts는 저역통과와 잡음 가산만 하고 spectral hole을 만들지 않아 REQ-W15가 미구현이다. |  |
| UFB-F-59 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w144_codec.py:140 | HPF 잡음이 32샘플 지연된 채 원 잡음과 합산되어 +6 dB 선반이 아니라 500 Hz 간격 콤필터가 된다(재현: 3.5 kHz 이상 이득 −59.6~+6.0 dB, RMS +… |  |
| UFB-F-60 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w144_codec.py:113 | 식 bitrate×250에서 8 kbps는 4 kHz가 아니라 2 kHz이며, telephony를 8 kHz라 한 것도 REQ-W15의 '4 kHz (telephone)'과 다르다… |  |
| UFB-F-61 | WARN | 억지 | ACCEPTED | NEW | — | src/simulator/uf/w144_codec.py:95 | kbps를 dB처럼 지수에 넣고 0.01을 곱한 식으로 근거·출처가 없으며 32 kbps에서 −72 dB, 64 kbps에서 −104 dB라 실질적 열화가 없다. |  |
| UFB-F-62 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w144_codec.py:127 | 잡음 시드가 bitrate로만 정해져 같은 bitrate의 모든 장면·채널이 동일 잡음열을 공유한다. derive_subsystem_seeds의 'codec' 시드를 받을 인자가 … |  |
| UFB-F-63 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w144_codec.py:255 | codec 손상의 메타데이터에 bitrate 대신 패킷 손실 파라미터를 기록하며(재현: None/None) ImpairmentSpec에 bitrate 필드가 없다. |  |
| UFB-F-64 | WARN | 오류 | ACCEPTED | NEW | — | W100000/if_list.md:163 | apply_bandwidth_limit은 filter_order 상한을 검사하지 않으며(재현: 1024 통과), 기본 128은 48 kHz의 4.5–4.6 kHz에서 감쇠가 −37… |  |
| UFB-F-65 | WARN | 오류 | ACCEPTED | NEW | C63 | src/simulator/uf/w151_config.py:343 | 스키마는 position_sigma_m ≤ 100 mm, clock skew ≤ 64샘플을 허용하나(재현: 0.1/64 통과) REQ-W07/IF-W142는 5 mm·1샘플이고 w… |  |
| UFB-F-66 | WARN | 오류 | ACCEPTED | NEW | — | W100000/requirements.md:142 | validate()는 알 수 없는 최상위 필드를 경고 없이 버린다(재현: foo_bar → 경고 0). 오타 필드가 조용히 기본값으로 대체된다. |  |
| UFB-F-67 | WARN | 오류 | ACCEPTED | NEW | C33 | src/simulator/uf/w151_config.py:244 | source/receiver ID는 파일시스템 안전성을 검증하지만 scene_id는 공백만 검사해 '../../evil'이 통과한다(재현). w153은 이를 그대로 경로에 결합하므… | 재현: ../../evil이 검증 통과 |
| UFB-F-68 | WARN | 오류 | ACCEPTED | NEW | C69 | src/simulator/uf/w151_config.py:386 | AC-09 범위(330–350 m/s)를 검사하지 않아 NaN·음수가 통과한다(재현). |  |
| UFB-F-69 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w151_config.py:324 | corridor/hall은 동일한 L/W/H를 요구받으면서 위치 포함 검사가 빠지고(재현: x=999 통과), room.type 값 자체도 검증되지 않는다(재현: 'banana' … |  |
| UFB-F-70 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w151_config.py:278 | 키 존재만 보므로 position: None 소스가 통과하고(재현) 위치·motion이 모두 없는 장면이 만들어진다. |  |
| UFB-F-71 | WARN | 오류 | ACCEPTED | NEW | C46 | src/simulator/uf/w151_config.py:267 | AC-06(소스 ≤8), AC-07(채널 ≤64), AC-02/03(부피·치수) 상한을 검증하지 않아 20개 소스나 L=6000 m 방이 통과한다(재현). |  |
| UFB-F-72 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w151_config.py:332 | 숫자가 아닌 packet_error_rate는 field path 없는 일반 ValueError로 터져(재현) 'ValidationError with field path' 계약을 … |  |
| UFB-F-73 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:514 | 구현은 Pydantic이 아닌 수동 검증기+dataclass이며 IF-W151이 요구하는 ValidationReport도 반환하지 않는다. |  |
| UFB-F-74 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w151_config.py:248 | bool이 int의 하위형이라 seed=True, ism_order=True가 통과한다(재현). skew 검사에는 bool 제외가 있어 일관성이 없다. |  |
| UFB-F-75 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w151_config.py:492 | docstring 식은 내장 hash()이고 이를 쓴다고 서술하지만 실제 구현은 sha256이라 자기모순이다. |  |
| UFB-F-76 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w151_config.py:573 | EXTRA_TOP_LEVEL_KEYS에는 mix도 포함되어 docstring·types.py 주석과 불일치한다. |  |
| UFB-F-77 | WARN | 오류 | ACCEPTED | NEW | C47 | src/simulator/uf/w152_batch.py:410 | 워커가 비정상 종료(os._exit, OOM-kill 등)하거나 SystemExit를 내면 결과가 유실되어 배치가 무한 대기한다(재현: 4작업 중 1개 종료 → 25 s 시한까지 … | 재현: 워커 1개 종료 후 40 s 시한 초과 |
| UFB-F-78 | WARN | 오류 | ACCEPTED | NEW | C47 | src/simulator/uf/w152_batch.py:353 | 한 작업의 결과가 pickle 불가하면 MaybeEncodingError가 imap에서 전파되어 배치 전체가 중단된다(재현: ABORT MaybeEncodingError). 해당 … |  |
| UFB-F-79 | WARN | 오류 | ACCEPTED | NEW | C47 | src/simulator/uf/w152_batch.py:295 | spawn 환경(Windows)에서는 Pool initargs도 pickle되므로 lambda simulate_fn은 워커 시작 단계에서 실패한다(재현). 주석의 우회 근거가 성립… |  |
| UFB-F-80 | WARN | 오류 | ACCEPTED | NEW | C70 | src/simulator/uf/w152_batch.py:457 | output_dir는 mkdir에만 쓰이고 워커·검증은 cfg.output_dir를 사용한다(재현: 워커가 받은 값은 SOMEWHERE_ELSE). 호출자가 지정한 위치에 출력되지… |  |
| UFB-F-81 | WARN | 오류 | ACCEPTED | RECURRING(F-08) | — | src/simulator/uf/w152_batch.py:96 | fingerprint·job이 scene_id로만 키잉되는데 중복 scene_id를 거부하지 않아 서로 다른 설정(seed 1/99)이 같은 fingerprint를 갖고 같은 출력… |  |
| UFB-F-82 | WARN | 오류 | ACCEPTED | RECURRING(F-08) | — | src/simulator/uf/w152_batch.py:162 | 완료된 작업이 캐시 _skip에 추가되지 않아 모두 완료 후에도 pending_count가 전체 수를 반환하고 재순회 시 재실행된다(재현: 2/2 완료 후 2). |  |
| UFB-F-83 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w152_batch.py:163 | 작업마다 by_id dict와 전체 checkpoint JSON을 다시 만들어 O(N²)이다(재현: 500건 1.7 s, 2000건 19 s; 이차 외삽 시 100k 장면 약 13… |  |
| UFB-F-84 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:525 | 구현은 입력 순서대로 순회하며 우선순위 개념이 없다. |  |
| UFB-F-85 | WARN | 오류 | ACCEPTED | NEW | — | W100000/if_list.md:177 | 메모리 상한을 강제·측정하는 경로가 없고 track_resource_usage는 BatchExecutor에서 호출되지 않는다. |  |
| UFB-F-86 | INFO | 모호함 | ACCEPTED | NEW | — | src/simulator/uf/w152_batch.py:419 | n_completed는 skip을 포함하지만 throughput은 신규 완료만 분자로 써 같은 요약 안에서 '완료'의 정의가 다르다. |  |
| UFB-F-87 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w153_metadata.py:289 | 다중 화자 장면에서도 source_count가 항상 1로 기록되며 docstring의 'derived from acoustic_summary'와 다르다. 반환 dict에서 덮어쓰라… |  |
| UFB-F-88 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w153_metadata.py:243 | CC-06은 channel-major 다채널 WAV를 쓰므로 파일 수 ≠ 채널 수이다. 4채널 WAV 1개면 channel_count=1이 된다. |  |
| UFB-F-89 | WARN | 오류 | ACCEPTED | NEW | — | W100000/requirements.md:171 | 누락 파일은 경고만 하고 빈 파일은 검사하지 않는다(재현: 0바이트 WAV 경고 0). 불완전 매니페스트가 정상으로 기록된다. |  |
| UFB-F-90 | WARN | 오류 | ACCEPTED | NEW | — | W100000/if_list.md:184 | 경로를 입력 그대로 기록해 상대화하지 않으며 테스트는 절대경로(tmpdir)를 정답으로 고정한다. |  |
| UFB-F-91 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w153_metadata.py:64 | allow_nan 기본값 때문에 RT60=NaN, SNR=-Infinity(add_self_noise가 무음에서 -inf 반환)가 비표준 JSON으로 저장된다(재현). CC-07의… |  |
| UFB-F-92 | WARN | 오류 | ACCEPTED | NEW | — | W100000/requirements.md:169 | 구현 키는 DOA_az/DOA_el 스칼라라 DOA[] 배열 계약과 다르고 다중 소스·수신기 쌍을 표현할 수 없다. |  |
| UFB-F-93 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w153_metadata.py:135 | W133 create_event_timeline은 Dict[str, dict]를 반환하므로 두 모듈 간 타입 계약이 다르다. |  |
| UFB-F-94 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w153_metadata.py:4 | 헤더는 01~04라 하나 함수 5개와 'UF-W153-05 (bonus)'가 있다. |  |
| UFB-F-95 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w154_visualization.py:137 | w151이 허용하는 position=[x,y,z] 리스트 dict는 처리되지 않아 모든 소스·마이크가 (0,0)에 그려진다(재현: (0.0, 0.0)). REQ-W12 레이아웃 확… |  |
| UFB-F-96 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w154_visualization.py:268 | RT60 마커를 샘플 0 기준 인덱스로 그려 전파 지연이 포함되고(재현: 참값 0.3 s, 지연 62.5 ms → 0.363 s) fs 인자가 없어 초 단위 measured RT6… |  |
| UFB-F-97 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w154_visualization.py:279 | EDC 최솟값이 −55 dB보다 높으면 y축 하한이 −60 dB 위가 되어 −60 dB 선이 보이지 않는다. |  |
| UFB-F-98 | INFO | 오류 | REJECTED-TRIVIAL |  | — | src/simulator/uf/w154_visualization.py:372 | 비정수 kHz 대역(예: 2500 Hz)이 2 kHz로 표기된다. | 축 표기 반올림 |
| UFB-F-99 | INFO | 오류 | ACCEPTED | NEW | — | tests/unit/test_w154_visualization.py:80 | REQ-W12 수락 기준(모든 소스·마이크가 경계 내 표시, 5 s 이내)을 단언하는 테스트가 없고 파일 존재·크기만 확인한다. |  |
| UFB-F-100 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w155_validation.py:207 | 부피·흡음이 없고 지수가 무차원이 아니며 RT60이 길수록 DRR이 커져 방향이 반대이다(재현 d=2 m: RT60 0.1~0.5 s −6.02 dB, 2 s −5.88, 5 s … |  |
| UFB-F-101 | WARN | 오류 | ACCEPTED | NEW | C59 | W100000/if_list.md:198 | 예측 DRR은 보고만 되고 어떤 범위와도 비교되지 않으며 허용 DRR 범위가 문서에 없다. AC-08의 최대 25 m 거리도 검사하지 않는다(재현: 42 m에서 경고·오류 0). |  |
| UFB-F-102 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w155_validation.py:376 | impairments 키를 소스 ID로 간주하지만 w151 스키마의 impairments는 type/packet_error_rate/array_errors 키를 쓰므로 w151을 … |  |
| UFB-F-103 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w155_validation.py:276 | NaN 치수는 모든 비교가 False라 passed=True, 경고 0으로 통과한다(재현). 렌더링 전 게이트가 비유한 입력을 걸러내지 못한다. |  |
| UFB-F-104 | WARN | 오류 | ACCEPTED | NEW | C56 | W100000/uf.md:541 | Sabine 식은 α=1에서 0이 되지 않고(6×5×3 m에서 0.115 s), 구현은 10×1×1 m·α=1의 0.038 s를 error로 거부해(재현) 선언(valid)과 반대… |  |
| UFB-F-105 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w155_validation.py:180 | 표면 재질이 없으면 임의의 첫 항목을 기본값으로 조용히 사용한다(재현: 존재하지 않는 표면명 α=0.9 → RT60 0.128 s, 경고 0). |  |
| UFB-F-106 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/uf/w155_validation.py:85 | position이 없는 motion 소스는 dict 자신이 위치로 해석되어 (0,0,0)이 된다(재현). 이동 소스의 근접·DRR 판정이 잘못된 좌표로 계산된다. |  |
| UFB-F-107 | WARN | 오류 | ACCEPTED | NEW | — | W100000/uf.md:538 | RoomGeometry에는 MeshRoom이 포함되지만 구현은 치수를 0으로 보아 부피 0·RT60 inf 오류를 낸다(재현). 유효한 메시 장면도 항상 실패한다. |  |
| UFB-F-108 | WARN | 오류 | ACCEPTED | NEW | C13 | tests/unit/test_w155_validation.py:80 | 주석은 '콘크리트 α≈0.02'라 하지만 실제 값은 0.20이며, α=0.02에서는 같은 방이 RT60 5.75 s로 passed=False이다(재현). REQ-W02의 콘크리트 … |  |
| UFB-F-109 | INFO | 오류 | ACCEPTED | NEW | — | W100000/if_list.md:197 | IF는 ValidationResult, UF/코드는 PlausibilityReport이고 완전성 검사는 {passed, missing_refs} dict라 출력 계약이 다르다. U… |  |
| INT-F-01 | WARN | 오류 | ACCEPTED | RECURRING(F-07) | C34 | app.py:318 | 설정 가져오기가 문자열 선택지 드롭다운에 정수(16000)를 넣어, 가져온 뒤 Generate Scene/Export가 Gradio 검증에서 실패한다. Gradio 6.32 실제 … | 재현: Gradio 6.32 preprocess(16000) 오류 |
| INT-F-02 | WARN | 오류 | ACCEPTED | RECURRING(F-07) | C34 | tests/unit/test_app_callbacks.py:26 | GUI 시험이 gradio 전체를 MagicMock으로 바꿔 위젯 검증(선택지·타입)을 건너뛰므로, INT-F-01처럼 가져오기 후 실행이 실패하는 결함이 있어도 시험이 모두 통과… |  |
| INT-F-03 | WARN | 오류 | ACCEPTED | RECURRING(F-07) | C34 | app.py:337 | 프리셋이 아닌 재질(anechoic, {"alpha":[...]})을 가져오면 '보존된다'고 표시하지만, 위젯의 이전 값(concrete)이 병합되어 재질이 덮인다. 재현: 두 재… |  |
| INT-F-04 | WARN | 오류 | ACCEPTED | RECURRING(F-07) | C34 | app.py:306 | `motion.position`만 가진 정적 음원(설계 §2가 허용)을 가져오면 편집기가 (1,1,1)을 표시하고, 무편집 실행·내보내기에서 position=[1,1,1]을 넣고 … |  |
| INT-F-05 | WARN | 오류 | ACCEPTED | NEW | — | app.py:143 | 3D 미리보기가 Y축을 폭 W, Z축을 높이 H로 그리지만 위치 데이터는 Y-up(y=높이, z=폭)을 그대로 넣어 방과 엔터티의 축이 뒤바뀐다. 예: W=4, H=3에서 z=3.… |  |
| INT-F-06 | WARN | 오류 | ACCEPTED | NEW | — | app.py:9 | `theme`는 Gradio 6에서 Blocks 생성자에서 launch()로 옮겨진 인자인데 선언된 하한은 4.0(pyproject도 동일)이라, 4.x/5.x에서는 launch(… |  |
| INT-F-07 | WARN | 오류 | ACCEPTED | NEW | C33 | src/simulator/scene_io.py:183 | scene_id에는 ID 패턴 검사가 없고(음원·수음기 ID만 검사) 경로에 그대로 결합되어, scene_id='../victim'·'../../outside'이면 QC 실패 격리… | 재현: 출력 루트 밖 폴더의 기존 파일이 삭제됨. 데이터 위험 |
| INT-F-08 | WARN | 오류 | ACCEPTED | RECURRING(F-08) | — | src/simulator/scene_io.py:163 | 두 번째 replace가 실패하면(Windows 파일 잠금 등) 예외 처리의 discard()가 새 결과를 지우고 이전 정상 결과는 `.staging/trash-*`에 남아 최종 … |  |
| INT-F-09 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/scene_pipeline.py:266 | 지향성·바이노럴은 `yaw_deg`로 회전하지만 DOA 라벨은 정적 궤적의 쿼터니언으로 계산되어 yaw가 반영되지 않는다. 재현: yaw_deg 0과 90의 cardioid/bin… | 재현: yaw 0/90에서 doa_az 모두 −116.57° |
| INT-F-10 | WARN | 모호함 | ACCEPTED | NEW | C09 | W100000/requirements.md:79 | 요구사항은 방위 +90°를 오른쪽으로 쓰지만 매니페스트 DOA 규약(+x 쪽이 양수)과 '오른쪽 귀 −x'를 합치면 오른쪽 음원은 −90°로 기록된다(재현: −x쪽 음원이 −90.… |  |
| INT-F-11 | WARN | 오류 | ACCEPTED | RECURRING(F-08) | — | src/simulator/config_resolver.py:262 | asset_hashes가 음원 WAV만 해시해 `receivers[].hrtf.sofa` 내용이 지문에 들어가지 않는다. 재현: SOFA 파일 내용을 바꿔도 render_finge… |  |
| INT-F-12 | WARN | 오류 | ACCEPTED | RECURRING(F-08) | — | src/simulator/scene_pipeline.py:406 | 메모리 배열(source_signals) 입력은 내용과 무관하게 None으로 들어가, 서로 다른 배열을 넣은 두 렌더의 지문이 같다(재현). 입력이 바뀌면 지문이 달라진다는 계약(… |  |
| INT-F-13 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/config_resolver.py:506 | 미지의 최상위 키가 있으면 preflight는 '무시'라고 경고하면서 지문에는 포함하고, 실행은 검증기가 키를 버린 설정으로 지문을 만든다. 재현: foo=1 추가 시 prefli… |  |
| INT-F-14 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:177 | 설계의 resolve_config는 정적 운동에 위치를 주입한다고 하나 코드는 하지 않는다(주입은 dynamics._motion_kwargs). 그래서 렌더가 동일한 `positi… |  |
| INT-F-15 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/config_resolver.py:176 | preflight가 실행 시 실패하는 설정을 ok=True로 통과시킨다: 방 밖 motion.position, hall의 방 밖 position, 씬 길이를 넘는 onset_s, … |  |
| INT-F-16 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/config_resolver.py:231 | alpha에 숫자가 아닌 값이 있으면 check_profile의 float()가 try 밖에서 ValueError를 내 preflight가 보고서 대신 예외로 끝난다(재현). GU… |  |
| INT-F-17 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/config_resolver.py:490 | 작업량 추정이 바이노럴 수음기를 1채널로 세어 쌍 수·저장량을 절반으로 낸다. 재현: 바이노럴 1개 씬에서 추정 1,151,988 B, 실제 2,282,567 B. |  |
| INT-F-18 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/scene_pipeline.py:745 | 범위 밖 장치 값은 UF에서 −70~−30 dBFS, −20~+30 dB로 잘리는데 매니페스트에는 요청값이 실려 적용값과 다르다. 재현: gain 60 dB 요청은 실제 30.0 … |  |
| INT-F-19 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/if_modules/capture.py:231 | 설계는 비선형 단계가 '실제로 샘플을 바꿨는지' 기록하라고 하나, 코드는 type만 보고 applied=True로 둔다. PER 미지정 packet_loss와 대역폭 미지정 ban… |  |
| INT-F-20 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/if_modules/capture.py:250 | 채널마다 다른 시드로 패킷 손실을 걸면서 같은 키를 덮어써 매니페스트에는 마지막 채널의 손실 수만 남는다. |  |
| INT-F-21 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:95 | 성분 합 QC 허용치가 설계(1e-5·max(1,peak))와 구현(1e-4·peak, 정규화 기준도 다름)에서 다르다. |  |
| INT-F-22 | WARN | 억지 | ACCEPTED | NEW | — | src/simulator/scene_pipeline.py:518 | '독립 렌더 경로'라고 하지만 같은 엔진의 _rir_cache에 있는 동일 RIR과 동일 건조 신호를 다시 합성할 뿐이라 RIR 생성 오류(N-06·N-07류)는 검출할 수 없다.… |  |
| INT-F-23 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:79 | QC 라벨 정렬 허용치가 바이노럴 수음기가 하나라도 있으면 씬의 모든 쌍에 65샘플(16 kHz에서 4.06 ms), 분수 지연이면 17샘플(1.06 ms)이 되어 §3.2의 1 … |  |
| INT-F-24 | WARN | 오류 | ACCEPTED | NEW | — | src/simulator/scene_pipeline.py:740 | static_v1용 상수 목록이 dynamic_v1 씬에도 그대로 실린다(재현: 성분 합 QC가 not_applicable인 dynamic 매니페스트에 네 항목이 모두 있음). b… |  |
| INT-F-25 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:67 | 레벨 정규화가 배치(절단) 전 신호 전체 RMS로 계산되어 잘린 신호의 활성 구간 RMS가 목표와 다르다. 재현: 절단된 극단 사례에서 level_dbfs=−20인데 배치 구간은 … |  |
| INT-F-26 | WARN | 오류 | ACCEPTED | NEW | C40 | design_md/W100000/W1_audit_remediation_design.md:65 | RMS 0.01은 문서가 선언한 AES17 규약으로 −37.0 dBFS다(실측 −37.00). 같은 문서 안에서 두 dBFS 기준이 섞였다. |  |
| INT-F-27 | WARN | 오류 | ACCEPTED | NEW | C41 | design_md/W100000/W1_audit_remediation_design.md:98 | 설계의 noise는 이득 적용 후 성분인데 코드는 감도 적용 참조와 이득 전 잡음의 비를 쓴다. 설계 식을 문자대로 쓰면 이득이 0 dB가 아닌 채널에서 값이 달라진다. | 코드는 정상, 문서만 오류 |
| INT-F-28 | WARN | 오류 | ACCEPTED | NEW | C42 | USER_MANUAL.md:727 | gain_db나 sensitivity_db가 0이 아니거나 AGC를 켜면 성립하지 않는다. 재현: gain 12 dB에서 잔차가 혼합음 피크의 75 %였다. |  |
| INT-F-29 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:112 | 매니페스트 sources에 선언된 중첩 `signal{}` 객체가 없고 kind·path·sha256이 최상위에 펼쳐져 있으며, path는 사용자가 준 경로가 그대로 들어간다. 스… |  |
| INT-F-30 | WARN | 오류 | ACCEPTED | NEW | C59 | W100000/if_list.md:200 | 선언된 차단 불변식이 구현되지 않아 plausibility.passed=False여도 렌더·확정이 계속된다. 재현: 10×10×10 m 콘크리트(예측 RT60 8.94 s)와 30… |  |
| INT-F-31 | WARN | 오류 | ACCEPTED | NEW | C46 | W100000/requirements.md:13 | E2E-04는 8 m³ 방이 예외 없이 비어 있지 않은 WAV를 내야 한다고 하지만 REQ-W01 하한은 10 m³라 두 기준이 동시에 성립할 수 없다. 코드는 8 m³를 plau… |  |
| INT-F-32 | WARN | 오류 | ACCEPTED | NEW | C06 | W100000/verification_plan.md:158 | RT60 5 s이면 4 s 안의 감쇠는 약 48 dB라 4 s 상한·60 dB 감쇠 조건과 E2E-04가 양립하지 않는다. Sabine 8.94 s 방에서 measured RT60… |  |
| INT-F-33 | WARN | 오류 | ACCEPTED | NEW | C61 | W100000/verification_plan.md:99 | 콘크리트 5×4×3 m에서 DRR은 크게 음수라(2.24 m 거리 실행값 −16.4 dB) 통과 기준이 일반 배치에서 성립하지 않으며 거리 조건도 없다. DRR(에너지비) 정의와 … |  |
| INT-F-34 | WARN | 오류 | ACCEPTED | NEW | C14 | W100000/verification_plan.md:43 | ISO 9613-1 식으로 계산하면 4 kHz·10 m는 10 °C/70 % 0.33 dB, 20 °C/50 % 0.30 dB, 20 °C/70 % 0.23 dB이고(0~40 °C… |  |
| INT-F-35 | WARN | 오류 | ACCEPTED | NEW | C13 | W100000/verification_plan.md:32 | 콘크리트 500 Hz 흡음률이 문서마다 0.03/0.02로 다르다. 매뉴얼 부록은 carpet(500 Hz 0.57, 코드 0.14)·acoustic_tile(0.81, 코드 0.… |  |
| INT-F-36 | WARN | 오류 | ACCEPTED | NEW | C13 | USER_MANUAL.md:776 | 코드 estimate_sabine_rt60(6×4×2.8 m)는 concrete 3.47, brick 3.47, glass 0.58, wood 1.04, carpet 0.74, a… |  |
| INT-F-37 | WARN | 환각 | ACCEPTED | NEW | C37 | USER_MANUAL.md:678 | 코드에서 장애물은 직접파 차폐에만 쓰이고 반사·Sabine RT60에 들어가지 않는다. 재현: 경로 밖 의자 5개 또는 테이블 추가 전후 RT60·DRR이 완전히 같고, 경로를 막… |  |
| INT-F-38 | WARN | 환각 | ACCEPTED | NEW | C35 | USER_MANUAL.md:143 | 출처 없는 수치다. 같은 Zoom 4인 5 s 씬 3회 최솟값은 ISM 3이 0.232 s, ISM 2가 0.239 s로 이득이 없고 44.1 kHz는 1.9배였다. |  |
| INT-F-39 | WARN | 오류 | ACCEPTED | NEW | C35 | USER_MANUAL.md:788 | 차수별 증가분을 전체 개수로 적었다. compute_image_sources 실측은 1/2/3/5/8차에서 6/24/62/230/832개다. |  |
| INT-F-40 | WARN | 환각 | ACCEPTED | NEW | C35 | USER_MANUAL.md:583 | 매뉴얼 API 예제·'핵심 스모크 테스트'가 실행되지 않는다: 앞의 둘은 필수 인자 누락 TypeError, 이어지는 `room.aabb`는 AttributeError다. 세 번째… |  |
| INT-F-41 | WARN | 오류 | ACCEPTED | NEW | C35 | USER_MANUAL.md:379 | 예상 출력이 같은 매뉴얼에서 폐지했다고 한 파일명과 실제로 나올 수 없는 값을 보인다. 실행하면 씬 ID는 n6,n5,n5,n4,n4이고 장애물은 n+2개(5명이면 7개)라 852… |  |
| INT-F-42 | WARN | 오류 | ACCEPTED | NEW | — | USER_MANUAL.md:222 | GUI는 참여자를 n−2~n+2에서 뽑으므로 4를 골라도 4인 씬 10개가 나오지 않는다. 기본 시드 42로 생성하면 첫 씬은 zoom_000042_n2라 안내한 파일이 존재하지 … |  |
| INT-F-43 | WARN | 오류 | ACCEPTED | NEW | — | USER_MANUAL.md:487 | seed는 scene_id와 하류 시드에만 쓰이고 배치·방·재질은 인원수와 인자로만 정해진다. 매뉴얼 예제 그대로 1000개를 만들면 재질은 모두 concrete, 서로 다른 기하… |  |
| INT-F-44 | WARN | 오류 | ACCEPTED | NEW | C36 | USER_MANUAL.md:766 | 매뉴얼 §7과 설계 §2 지원 표는 지향성·바이노럴을 거부한다고 하지만 check_profile과 시험, 매뉴얼 §12·L-01, 설계 §12는 지원한다. 어느 쪽이 현재 계약인지… |  |
| INT-F-45 | WARN | 오류 | ACCEPTED | RECURRING(F-07) | — | app.py:555 | Batch Generator는 단일 루프로 순차 실행하며 워커·체크포인트·재개가 없다. 화면 설명의 병렬 주장과 다르다. |  |
| INT-F-46 | WARN | 오류 | ACCEPTED | NEW | — | USER_MANUAL.md:212 | Tab 6은 완료 후 한 번에 표를 반환하며 열은 세 개, 상태는 completed/failed/load_error다. 소요시간·RT60 열과 실시간 진행은 없다. |  |
| INT-F-47 | WARN | 오류 | ACCEPTED | NEW | C70 | src/simulator/simulator.py:27 | 파사드의 output_dir 인자가 씬 설정에 전달되지 않아 결과가 config의 output_dir(기본 "output")에 쓰이고 run_batch는 체크포인트만 요청 폴더에 … |  |
| INT-F-48 | WARN | 오류 | ACCEPTED | NEW | — | W100000/if_list.md:183 | build_dataset_index는 임포트만 되고 src·scripts·app 어디에서도 호출되지 않아(UF 자체 스모크 제외) 배치 실행이 dataset_index.json을 … |  |
| INT-F-49 | WARN | 오류 | ACCEPTED | RECURRING(F-09) | C07 | W100000/if_list.md:144 | IF 목록은 배열 위치 오차(IF-W142)를 렌더 후 체인(W141→W142→W143)에 두는데 설계·코드는 전파 전에 적용한다. capture.process_full_chain… |  |
| INT-F-50 | WARN | 오류 | ACCEPTED | NEW | C63 | W100000/requirements.md:108 | 설계는 상한이 없고 검증기는 0.1 m·64샘플까지 받는다(재현). 수용 시험 test_array_errors_change_geometry도 10 mm·3샘플로 요구 범위 밖 값만… |  |
| INT-F-51 | WARN | 환각 | ACCEPTED | RECURRING(F-09) | C08 | design_md/W100000/W1_audit_remediation_design.md:145 | requirements.md에는 그런 주석이 없고 원 문구(임의 10,000쌍, 1° 미만)가 그대로다. 설계 §11이 양자화 조건과 함께 만족 불가라고 한 요구도 개정되지 않았다… |  |
| INT-F-52 | WARN | 오류 | ACCEPTED | RECURRING(F-09) | C08 | tests/integration/test_tdoa.py:64 | 추적표가 REQ-W03·W05에 연결한 시험의 표본이 12개로 요구(10,000쌍, 100방향)에 못 미친다. random_yaw 시험은 음원 위치도 고정한다. |  |
| INT-F-53 | WARN | 억지 | ACCEPTED | NEW | C10 | tests/integration/test_stage6_rendering.py:133 | 렌더러가 합성 HRTF에 넣은 것과 동일한 Woodworth 식·반경(0.0875 m)으로 역산하므로 측위 정확도 검증이 순환한다. REQ-W05의 측위 오차를 독립적으로 확인하지… | 재현: 시험 기대값이 같은 부호라 반전이 통과 |
| INT-F-54 | WARN | 모호함 | ACCEPTED | NEW | C43 | W100000/requirements.md:81 | 'Rayleigh model'과 'perceived direction' 오차의 계산 절차가 정의되지 않아 합격 여부를 재현할 수 없다. |  |
| INT-F-55 | WARN | 오류 | ACCEPTED | RECURRING(F-11) | C48 | W100000/verification_plan.md:170 | 계획은 코어당, 요구는 8코어 합계라 8배 차이가 나며 기록된 단일 프로세스 345 RIR/s는 계획 기준 미달이다. 'met' 판정값 1,578은 최장 워커 순수 계산시간으로 나… |  |
| INT-F-56 | WARN | 억지 | ACCEPTED | RECURRING(F-11) | C48 | scripts/bench_throughput.py:135 | 프로필당 16씬을 시간당 값으로 외삽해 REQ-W10 'met'을 출력하며 1,000씬 완주와 워커 메모리는 측정하지 않는다. 설계 §11은 이를 '시간당 약 13,000 씬(RE… |  |
| INT-F-57 | WARN | 오류 | ACCEPTED | NEW | C38 | scripts/bench_throughput.py:160 | 저장량 외삽은 건조 길이(10 s)로 나누는데 같은 표의 audio hours는 꼬리 포함 길이(약 13.1 s)를 센다. 한 표 안의 '오디오 시간' 정의가 달라 100k 시간 … |  |
| INT-F-58 | WARN | 오류 | ACCEPTED | NEW | C62 | W100000/verification_plan.md:138 | 4마이크 씬을 '스테레오'로 세고, 음원별 참조를 합치면 최소 3개라 '2개'와 맞지 않는다. 현행 매니페스트 v2의 출력 집합과도 다르다. |  |
| INT-F-59 | WARN | 모호함 | ACCEPTED | NEW | C54 | W100000/verification_plan.md:154 | 기계 간 재현성이 MD5 일치와 RMS −100 dB 완화로 동시에 정의되고 회귀 표는 MD5 불일치를 무조건 출시 차단으로 둔다. 어느 기준이 판정인지 정해지지 않았다. |  |
| INT-F-60 | WARN | 오류 | ACCEPTED | RECURRING(F-12) | C02 | W100000/requirements.md:18 | 인용한 시험·벤치 파일이 저장소에 없다(tests는 test_w1xx_*.py 체계, 벤치는 scripts/bench_throughput.py). 설계 §13이 부재를 인정하고 t… |  |
| INT-F-61 | WARN | 오류 | ACCEPTED | NEW | — | tests/integration/test_batch_resume.py:62 | 이름은 손상 시 재실행을 주장하지만 JobQueue 결정이나 재실행을 확인하지 않고 verify_scene_output만 부른다. |  |
| INT-F-62 | WARN | 오류 | ACCEPTED | NEW | — | tests/integration/test_scene_world.py:84 | 통과를 확인한다는 시험이 passed의 타입만 검사해 False여도 통과한다. |  |
| INT-F-63 | WARN | 오류 | ACCEPTED | NEW | C60 | design_md/W100000/W1_audit_remediation_design.md:622 | 반지름 4.25 cm 육각 배치에서 ch0·ch1이 모두 링 위이고 한 칸 건너면 간격은 2r·sin60°=7.36 cm라 세 번째 경우가 빠졌다. 사전 등록의 배열 가정 위험 평… |  |
| INT-F-64 | WARN | 환각 | ACCEPTED | NEW | C55 | USER_MANUAL.md:925 | 요구사항은 같은 시드의 동일 수열을 요구하고 궤적 생성은 시드로 파생되는데, 매뉴얼은 근거 없이 비재현성을 정상으로 안내한다. |  |
| INT-F-65 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/hrtf_db.py:60 | RIR 배치 중심은 (128−1)//2=63탭인데 측정 HRIR 시작점은 64탭, 합성 모델 중심은 63.5탭이다. 측정 HRTF 경로가 선언 지연보다 1샘플(합성보다 0.5샘플)… |  |
| INT-F-66 | INFO | 오류 | ACCEPTED | NEW | C49 | src/simulator/types.py:138 | size 주석은 half-extents인데 aabb와 ObjectSpec은 전체 크기로 쓴다. |  |
| INT-F-67 | INFO | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:288 | 구현 현황 표가 이미 존재하는 TDOA 방향 복원 시험을 미구현으로 적는다. |  |
| INT-F-68 | INFO | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:303 | 설계 §9·§10은 GUI 로드 불가·클릭 확인 남음으로, 매뉴얼 L-07은 해결로 적혀 상태가 다르다(이 환경에서 Gradio 6.32 로드 확인). |  |
| INT-F-69 | INFO | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:54 | 벽면 좌표 포함 여부가 설계(닫힌 구간)와 매뉴얼·검증기(열린 구간)에서 다르다. |  |
| INT-F-70 | INFO | 오류 | ACCEPTED | NEW | — | USER_MANUAL.md:183 | 회의 마이크가 카메라 벽에 있다는 그림·GUI·독스트링 설명과 실제 위치(테이블 중앙)가 다르다. |  |
| INT-F-71 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/scenarios/zoom_meeting.py:183 | 자동 scene_id 형식 설명이 구현과 다르다. |  |
| INT-F-72 | INFO | 오류 | ACCEPTED | NEW | — | USER_MANUAL.md:165 | 설계가 확인한 겹침 결함과 매뉴얼의 정확성 주장이 모순된다. |  |
| INT-F-73 | INFO | 오류 | ACCEPTED | NEW | — | app.py:417 | 클릭 배치 안내 상수와 active_target 상태가 어디에도 연결되지 않은 사문이다. |  |
| INT-F-74 | INFO | 오류 | ACCEPTED | NEW | C66 | USER_MANUAL.md:896 | FAQ가 같은 매뉴얼에 있는 설정 필드 signal_path를 반영하지 않은 낡은 안내다. |  |
| INT-F-75 | INFO | 오류 | ACCEPTED | NEW | C13 | tests/integration/test_stage6_rendering.py:83 | 시험 주석(코드 값)과 매뉴얼 부록의 carpet 계수가 다르다. |  |
| INT-F-76 | INFO | 모호함 | ACCEPTED | NEW | C64 | design_md/W100000/W1_audit_remediation_design.md:227 | 판정 표 중간에 문단이 끼어 회귀·불확실성 행이 머리글 없는 별도 표로 분리된다. |  |
| INT-F-77 | INFO | 모호함 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:704 | 선택 집합이 36회의에서 15회의로 줄어든 이유가 문서에 없다(코드에는 dev1 최소 장면 기준이 없고 장면이 0인 회의만 빠진다). |  |
| INT-F-78 | INFO | 모호함 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:159 | '피크 > 0 dBFS 전'의 측정 지점이 불명확하다. allow_stress와 fail_on_clip이 함께면 설계 159행의 '의도한 스트레스 조건은 flag만'과 달리 코드는… |  |
| INT-F-79 | INFO | 오류 | ACCEPTED | NEW | — | src/simulator/scene_pipeline.py:364 | dynamic_v1도 처리하는 함수·렌더러 버전이 static 전용으로 표기되어 있다. |  |
| INT-F-80 | INFO | 모호함 | ACCEPTED | NEW | C50 | W100000/if_list.md:78 | IF-W115와 IF-W133이 모두 SceneState를 산출하고 W133이 W115를 하류로 두어 조립 책임이 겹친다. |  |
| ML-F-01 | WARN | 오류 | ACCEPTED | NEW | — | src/datatools/ami.py:198 | 실측 중첩 장면(AMI·NOTSOFAR) 매니페스트에 QC 검사를 한 번도 실행하지 않고 통과 기록을 고정값으로 쓴다. loader.py:67은 이 값을 품질 관문으로 사용하므로 … | CRITICAL→WARN. checks에 실행한 QC 항목을 적지 않아 거짓 검사 기록은 아니고 선언된 관문의 미구현이다. blind4·5 1,580장면은 라벨 범위 정상, v4_train 1,094장면 중 4장면이 VAD 범위 초과 |
| ML-F-02 | WARN | 오류 | ACCEPTED | NEW | C16 | src/datatools/metrics.py:62 | missing_score가 0 dB 고정이라 추정의 SI-SDR(i)가 음수이면 그 화자를 버릴 때 평균이 올라가 선언된 불변식이 깨진다(재현: 추정 2개 −5.07 dB, 1개만… | 재현: 추정 2개 −25.99, 1개 −4.75 dB |
| ML-F-03 | WARN | 오류 | ACCEPTED | NEW | — | src/datatools/metrics.py:42 | 무음 추정은 target·err가 모두 0이라 SI-SDR이 0 dB가 되고, 혼합 SI-SDR이 음수인 화자에서는 무음 출력만으로 큰 SI-SDRi를 얻는다(재현: 0.3배 화자… | 재현: 무음 SI-SDR 0.0, 혼합 −10.6 dB |
| ML-F-04 | WARN | 오류 | ACCEPTED | NEW | C17 | src/evaluation/gate.py:108 | 규칙·회귀가 비어 verdicts가 빈 목록이면 기본값이 pass가 된다(재현: decide({}, {}, "c") → pass). 잘못된 규칙 파일이나 키 이름 오류가 출시 통과… | 재현: decide({},{}) → pass |
| ML-F-05 | WARN | 오류 | ACCEPTED | NEW | C17 | src/evaluation/gate.py:94 | 세션 WER이 NaN이거나 양쪽이 inf(빈 참조, metrics.py:155)이면 deg가 NaN이 되어 비교가 False, 즉 회귀 통과로 판정된다(재현: NaN 및 inf−i… |  |
| ML-F-06 | WARN | 오류 | ACCEPTED | NEW | C17 | src/evaluation/gate.py:55 | 기준 평균이 0이면 min_sessions 검사(68행) 전에 pass를 반환해 1세션만으로 통과한다(재현 확인). 이는 decision_rules.yaml:42 "fewer se… |  |
| ML-F-07 | WARN | 오류 | ACCEPTED | NEW | C17 | src/evaluation/gate.py:87 | 후보 결과가 없는 세션을 조용히 제외하고 회귀 검사에는 최소 세션 수도 없어, 30세션 중 1세션만 평가돼도 pass가 된다(재현 확인). 비교 규칙도 규칙별로 common 집합을… |  |
| ML-F-08 | WARN | 모호함 | ACCEPTED | NEW | C17 | src/evaluation/gate.py:88 | 조건 라벨이 없으면 모든 세션을 "all" 하나로 합쳐 조건별 회귀 규칙이 전체 평균 검사로 축소되는데도 pass를 낸다. 어떤 조건 축이 필수인지 decision_rules.ya… |  |
| ML-F-09 | WARN | 억지 | ACCEPTED | NEW | C19 | configs/decision_rules.yaml:21 | cpWER은 부족한 스트림을 빈 문자열로 채우므로(metrics.py:101-103) 단일 스트림인 무처리 혼합은 완벽히 인식해도 약 100 % 오류가 되어(재현: 4단어+4단어,… | 확인: blind5 원음 WER 0.409, cpWER 0.837. 표준 정의라는 설명은 있음(설계 594) |
| ML-F-10 | WARN | 억지 | ACCEPTED | NEW | C20 | src/evaluation/compare.py:57 | 무처리 시스템은 동일 혼합을 K번 복제해(systems.py:35) 모든 스트림이 항상 활성으로 잡혀 DER이 오경보로 부풀지만, ASR 경로는 asr.py:121-128에서 동일… |  |
| ML-F-11 | WARN | 오류 | ACCEPTED | NEW | C22 | configs/traceability.yaml:65 | REQ-402 수락 기준(W4_requirements.md:36)은 WER 상대 감소 15 % 이상인데 기록상 WER은 악화됐고, 지표를 cpWER로 바꾼 뒤 "met"으로 표시했… |  |
| ML-F-12 | WARN | 억지 | ACCEPTED | NEW | C21 | configs/traceability.yaml:46 | REQ-303 수락 기준(W3_requirements.md:52)은 SDR +1.5 dB 외에 "학습 시 본 적이 없는 3종 이상의 마이크 배열 환경 모두에서 성능 하락폭이 기준 … |  |
| ML-F-13 | WARN | 억지 | ACCEPTED | NEW | C31 | configs/traceability.yaml:55 | 기준 v2 base(0.866)는 같은 세트의 무처리(0.837, 65행)보다 나쁘므로 REQ-305의 −22.4 %p에는 기준선 자체의 열화가 포함된다. 또 AC가 요구하는 "F… |  |
| ML-F-14 | WARN | 모호함 | ACCEPTED | NEW | C31 | configs/decision_rules.yaml:16 | fixed_baseline이 systems.py:39의 "Fixed (untrained) baseline"(이름 baseline_ds)인지 traceability.yaml:55의 … |  |
| ML-F-15 | WARN | 오류 | ACCEPTED | NEW | — | configs/decision_rules.yaml:35 | REQ-405 수락 기준은 "기존 SOTA 모델 대비"(W4_requirements.md:79) 회귀인데 규칙은 fixed_baseline 대비로 검사한다. 이전 출시 모델보다 나… |  |
| ML-F-16 | WARN | 오류 | ACCEPTED | NEW | C53 | src/evaluation/compare.py:63 | 각 참 방위마다 가장 가까운 추정을 중복 허용으로 골라 두 화자가 같은 추정을 공유해도 벌점이 없다(train.py:38은 일대일 Hungarian). DOA 오차가 체계적으로 낙… |  |
| ML-F-17 | WARN | 억지 | ACCEPTED | NEW | — | src/training/dsp.py:58 | 2마이크 pair10(scenario_prior.yaml:7)에서도 360° 방위를 추정해 compare.py:61의 DOA 오차와 train.py:74의 화자 배정에 쓰지만, l… |  |
| ML-F-18 | WARN | 오류 | ACCEPTED | NEW | — | src/datatools/ami.py:272 | 함수 본문(274-284행)에는 결합 텍스트와 장면 전사를 비교하는 코드가 없다. 로컬 AMI 데이터가 없으면 건너뛰는 시험(test_cpwer.py:50)에서만 확인한다. |  |
| ML-F-19 | WARN | 오류 | ACCEPTED | NEW | — | src/datatools/ami.py:133 | build_scenes가 t0 − lead_s로 호출하므로 단어가 0.1초 이전에 시작하면 a가 음수가 되어 배열 끝 기준 슬라이스(대개 빈 구간)를 읽는다. NOTSOFAR 판(… | 영향 없음 확인: 저장된 장면 2,674개에 t0<lead 0건. 잠재 결함 |
| ML-F-20 | WARN | 오류 | ACCEPTED | NEW | — | src/datatools/ami.py:200 | NOTSOFAR 장면도 같은 작성기를 쓰므로 mc_plaza_0 녹음의 출처 기록에 AMI 장치 "Array1"이 기록된다. 근거 추적용 provenance가 사실과 다르다. |  |
| ML-F-21 | WARN | 억지 | REJECTED-JUSTIFIED |  | — | src/datatools/notsofar.py:95 | 바로 윗줄 주석은 "not re-verified here"인데 확인 필드를 True로 고정한다(ami.py:94-95 동일). real_sessions.py:88의 동의 관문이 이… | 설계 §13 실측 자료 절이 "동의는 코퍼스 라이선스로 확인한다"고 적었다. 라이선스의 동의 근거 자체는 ML-U-01로 남긴다 |
| ML-F-22 | WARN | 오류 | ACCEPTED | RECURRING(F-04) | C26 | src/datatools/real_sessions.py:212 | 동결 해시와 접근 기록이 인스턴스 메모리에만 있고 해시는 호출자가 준 문자열이라, 새 인스턴스를 만들면 다른 후보로 다시 열 수 있다. "opened only for a froze… |  |
| ML-F-23 | WARN | 오류 | ACCEPTED | NEW | — | src/datatools/loader.py:109 | 참조 파형이 없으면 예외로 끝나 W4_assumptions_and_constraints.md:19의 "자동 폴백해야 함"(참조 없는 실측셋은 ASR/DER 지표로)이 구현되지 않았… |  |
| ML-F-24 | WARN | 오류 | ACCEPTED | NEW | — | src/evaluation/diarization.py:56 | 참조 발화가 없으면 오경보가 얼마나 많아도 DER 0.0(만점)을 반환한다(재현 확인). 빈 참조에 inf를 주는 WER 규칙(metrics.py:126)과 다르다. |  |
| ML-F-25 | WARN | 오류 | ACCEPTED | NEW | — | src/evaluation/ablation.py:60 | REQ-404는 영향 계수가 "누락 없이" PDF로 출력될 것을 요구하나(W4_requirements.md:66), 누락 목록은 반환값·JSON에만 있고 Markdown/PDF에는… |  |
| ML-F-26 | INFO | 오류 | ACCEPTED | NEW | C52 | src/evaluation/compare.py:135 | 승인된 판정 지표인 cpWER 열이 요약표에 없다. 사람이 읽는 comparison.md 평균표만으로는 게이트 결과를 확인할 수 없다. |  |
| ML-F-27 | INFO | 오류 | ACCEPTED | NEW | — | src/evaluation/asr.py:145 | 구현(149행)은 전사된 스트림이 아니라 단어가 나온 스트림 수를 센다. 분리 스트림 하나가 빈 전사를 내면 나머지 스트림의 누설어가 게이트되지 않는다. |  |
| ML-F-28 | INFO | 오류 | ACCEPTED | NEW | — | src/evaluation/localization.py:98 | 구현(125-126행)은 중단된 트랙 수가 아니라 재연결 사건 수를 누적한다. truth_tracks의 +0.05 s(186·191행)도 frame_s=0.1 고정 가정이다. |  |
| ML-F-29 | INFO | 모호함 | ACCEPTED | NEW | C24 | configs/traceability.yaml:2 | 실제로는 "met: …"이 쓰이지만 허용 어휘에 없고, status가 없는 REQ-304·401·404 등이 충족인지 미판정인지 정의가 없다. |  |
| ML-F-30 | WARN | 오류 | ACCEPTED | RECURRING(F-10) | C25 | configs/traceability.yaml:47 | 상태 없이 CORAL·BCE 단위 시험만 연결했으나 REQ-304 AC는 "적대적 학습 50 에폭 가동"과 1,000시간+1,000시간 데이터(W3_requirements.md:6… |  |
| ML-F-31 | WARN | 억지 | ACCEPTED | NEW | C32 | configs/decision_rules.yaml:45 | 여기서 진단 전용으로 선언한 지표가 REQ-303(SDR 1.5 dB), REQ-304(BCE 0.69), REQ-401(SI-SDRi 8 dB), REQ-302(KL 0.1)의 … |  |
| ML-F-32 | INFO | 오류 | ACCEPTED | NEW | — | configs/traceability.yaml:69 | REQ-406은 W4_requirements.md(REQ-401~405)에 존재하지 않는 ID이며 수치 수락 기준이 없다. |  |
| ML-F-33 | WARN | 오류 | ACCEPTED | RECURRING(F-12) | C02 | design_md/W200000/W2_requirements.md:20 | W2·W3·W4 요구사항 16건의 Tests·Evidence 경로 32개 전부가 실재하지 않는다(evidence_pack 폴더 자체가 없음, 경로 대조 확인). traceabili… |  |
| ML-F-34 | WARN | 오류 | ACCEPTED | RECURRING(F-11) | C65 | design_md/W200000/W2_assumptions_and_constraints.md:8 | 100,000시간 ÷ (1,000코어 × 168시간) ≈ 코어당 0.6배속이므로 병기한 50배속과 약 84배 차이가 난다. 어느 쪽이 요구인지 결정할 수 없다. |  |
| ML-F-35 | WARN | 오류 | ACCEPTED | RECURRING(F-05) | — | design_md/W400000/W4_requirements.md:19 | 1시간 분량을 1시간에 처리하면 RTF 1.0인데 같은 요구의 제약(15행)은 RTF 0.5 미만(30분)이다. |  |
| ML-F-36 | WARN | 오류 | ACCEPTED | RECURRING(F-06) | C28 | design_md/W400000/W4_requirements.md:77 | 1 % 미만 허용이라면 0.5 % 악화는 통과여야 하는데 AC(79-81행)는 0.5 % 악화를 Fail로 요구한다. 상대 %인지 %p인지도 없어 decision_rules.yam… |  |
| ML-F-37 | INFO | 오류 | ACCEPTED | NEW | — | design_md/W400000/W4_stage_diagnosis.md:13 | REQ-402는 "15% 이상"(W4_requirements.md:36)이고 decision_rules는 등호를 통과로 하므로 경계가 다르다. |  |
| ML-F-38 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W400000/W4_assumptions_and_constraints.md:6 | REQ-405는 같은 벤치마크 스위트를 쓰는 CI 게이트를 최대 4시간으로 제한한다(W4_requirements.md:77). 12시간 걸리는 평가로는 4시간 게이트를 채울 수 없… |  |
| ML-F-39 | WARN | 억지 | ACCEPTED | NEW | — | design_md/W400000/W4_assumptions_and_constraints.md:24 | 저장소 기록상 SI-SDRi가 무처리보다 +4.48 dB 좋은 모델의 WER이 무처리보다 나쁘다(traceability.yaml:46·65, 0.655 대 0.410). 자체 증거… |  |
| ML-F-40 | WARN | 억지 | ACCEPTED | NEW | — | design_md/W200000/W2_assumptions_and_constraints.md:28 | REQ-204가 검증해야 할 명제(동기 오차 < 1 ms)를 가정으로 미리 채택해 순환한다. |  |
| ML-F-41 | WARN | 억지 | ACCEPTED | NEW | — | tests/integration/test_datagen.py:149 | 정답을 라벨 생성기와 같은 vad_segments(dry)와 같은 매니페스트 직접 지연으로 만들어(vad.py:5-6의 라벨 정의와 동일) 지연·VAD 오류가 양쪽에 똑같이 들어간… |  |
| ML-F-42 | WARN | 오류 | ACCEPTED | NEW | — | tests/integration/test_datagen.py:165 | REQ-203은 렌더된 1,000건 VAD 누적 50 % ± 5 %를 요구하나 시험은 4장면 ±8 %이고, ±5 % 시험(80행)은 렌더 없이 계획값만 300건 본다. 수락 기준 … |  |
| ML-F-43 | INFO | 오류 | ACCEPTED | NEW | — | tests/integration/test_datagen.py:172 | REQ-205의 "정확하게 5%" 배치와 다른 1/24(4.2 %) 조건이고, 보충 시험은 if deficits:(193행)라 부족이 없으면 아무것도 검사하지 않는다. |  |
| ML-F-44 | WARN | 오류 | ACCEPTED | NEW | — | src/datagen/planner.py:194 | 해시 본문에 31비트 난수 cfg["seed"](348행)가 포함되어 음향적으로 같은 장면도 거의 항상 다른 해시가 된다. 따라서 REQ-201의 중복률 < 0.1 % 시험(tes… |  |
| ML-F-45 | INFO | 오류 | ACCEPTED | NEW | — | src/datagen/planner.py:265 | 주석은 누적 기준이라 하지만 조건(267행)은 장면 단위 achieved를 쓴다. schedule_onsets는 누적 오차를 최소화하므로 보정 장면에서 불필요한 화자 추가·제거가 … |  |
| ML-F-46 | WARN | 오류 | ACCEPTED | NEW | — | src/datagen/planner.py:303 | 50회 안에 조건을 못 맞추면 마지막 좌표를 그대로 사용해 0.6 m 최소 거리 제약이 조용히 깨진다. check_plan_constraints도 L과 화자 수만 검사한다. |  |
| ML-F-47 | WARN | 오류 | ACCEPTED | NEW | — | src/datatools/splits.py:126 | 작은 풀에서는 비율이 있는 분할이 자산 0개를 받을 수 있고(재현: 기본 합성 노이즈 6종, 800/100/100 → train 5·val 1·test 0), planner.py:… |  |
| ML-F-48 | WARN | 오류 | ACCEPTED | NEW | — | design_md/W200000/W2_assumptions_and_constraints.md:17 | qc_gate(publish.py:58-108)에는 SNR −20 dB 미만 태깅이 없고 scenario_prior.yaml:8의 등급은 easy/medium/hard뿐이라 W20… |  |
| ML-F-49 | WARN | 오류 | ACCEPTED | NEW | — | src/datagen/assets.py:92 | 0초·완전 무음 음성도 vad=[]로 정상 등록되어 "조기 실패(Fail-fast)하고 매니페스트에 원인 코드"(W2_assumptions_and_constraints.md:15)… |  |
| ML-F-50 | WARN | 오류 | ACCEPTED | NEW | — | scripts/make_dataset.py:54 | 릴리스 meta에 코드 리비전과 seed가 없어 UF-W243-02("Link version to simulator/config/code revision")와 재현성 요구가 릴리스… |  |
| ML-F-51 | WARN | 오류 | ACCEPTED | NEW | — | src/datagen/publish.py:96 | QC는 클리핑·무음·SNR만 보고 UF-W241-02(라벨-오디오 정렬)와 UF-W241-04(중복 표시)를 검사하지 않는다. 정렬 검사 함수 loader.check_label_a… |  |
| ML-F-52 | INFO | 오류 | ACCEPTED | NEW | — | src/datagen/publish.py:240 | 같은 분할에 보충을 두 번 호출하면 기본 접두어 때문에 scene_id가 겹쳐 이전 렌더를 덮거나 재사용한다. |  |
| ML-F-53 | WARN | 오류 | ACCEPTED | NEW | — | src/training/neural.py:262 | 실제 학습기는 도메인을 독립 난수로 뽑아 REQ-301의 배치 비율 50 ± 5 %를 보장하지 않으며, 그 요구의 시험 대상인 MixedDomainSampler·Curriculum… |  |
| ML-F-54 | WARN | 오류 | ACCEPTED | NEW | — | tests/unit/test_domain_gap.py:26 | AC는 "배치 내" 비율 50 ± 5 %인데 시험은 누적 비율을 보고 처음 10스텝도 제외하며 loss 계산·GPU 대기도 없다. |  |
| ML-F-55 | WARN | 오류 | ACCEPTED | NEW | — | src/training/curriculum.py:131 | 로드 예외가 나면 작업 스레드가 종료되고 get()의 무한 대기 q.get()(144행)은 영원히 멈춘다(재현: 전 스레드 종료 확인). 다중 작업자라 배치 순서도 실행마다 달라져… |  |
| ML-F-56 | WARN | 오류 | ACCEPTED | NEW | — | src/training/curriculum.py:86 | 현재 단계에서 가중치가 있는 등급의 항목이 없으면 p.sum()=0으로 NaN이 되어 예외가 난다(재현: easy 100 %로 시작, hard 항목만 존재). UF-W312-04와… |  |
| ML-F-57 | WARN | 오류 | ACCEPTED | NEW | — | src/training/systems.py:7 | 구현(20-22행)은 항상 매니페스트의 정답 화자 수를 쓰며 레지스트리에는 화자 수 필드를 읽는 경로가 없다. 실측 blind 평가도 정답 화자 수를 받는 조건인데 판정문(trac… |  |
| ML-F-58 | WARN | 오류 | ACCEPTED | NEW | — | src/training/systems.py:5 | NeuralSeparator는 cfg.n_spk(기본 2)개를 항상 반환하고(neural.py:349-351) 마이크 1개면 예외를 던져(321행) 이 계약과 W4 경계조건(예외 … |  |
| ML-F-59 | WARN | 오류 | ACCEPTED | NEW | — | src/training/neural.py:97 | NetConfig.n_spk는 설정 가능하지만 PIT는 정순·역순 두 경우만 비교해 n_spk ≥ 3이면 잘못된 순열로 학습한다(검사 없음). |  |
| ML-F-60 | WARN | 오류 | ACCEPTED | NEW | — | src/training/neural.py:91 | 무작위 구간에서 한 화자가 무음이면 t=0으로 값이 −80 dB 상수, 기울기 0이 된다. 부분 중첩 장면에서는 흔한 경우로, 무음 화자 억제가 학습되지 않고 기록되는 train_… |  |
| ML-F-61 | INFO | 오류 | ACCEPTED | NEW | — | src/training/neural.py:165 | 표본율 16 kHz를 고정하지만 load_training_set은 장면 fs를 확인하지 않아 다른 표본율 장면이 오류 없이 잘못 증강된다. |  |
| ML-F-62 | WARN | 오류 | ACCEPTED | NEW | C51 | src/training/experiment.py:33 | 신경망 학습(neural.py)의 실험 기록에도 torch·CUDA 버전이 없고 git_state는 --untracked-files=no라 추적되지 않은 소스를 dirty로 보지 … |  |
| ML-F-63 | WARN | 오류 | ACCEPTED | NEW | — | src/training/models.py:4 | to_bytes/load(100-118행)는 W·config·n_frames만 저장하고 _xtx/_xty를 저장하지 않아 이어서 학습할 수 없다. |  |
| ML-F-64 | INFO | 오류 | ACCEPTED | NEW | — | src/training/__init__.py:5 | 같은 패키지의 neural.py:25가 torch를 사용하므로 낡은 설명이다. |  |
| ML-F-65 | WARN | 오류 | ACCEPTED | RECURRING(F-10) | C29 | src/training/calibration.py:115 | 지정 구간 밖 표본이 버려져 재생성 분포의 큰 이탈이 KL에 반영되지 않는다(재현: 재생성 표본 90 %가 범위 밖이어도 KL=0.0). closed_loop_calibrate는 … |  |
| ML-F-66 | WARN | 모호함 | ACCEPTED | RECURRING(F-10) | C29 | design_md/W300000/W3_requirements.md:37 | KL 방향·구간 폭·평활화가 정의되지 않았고 코드도 8구간 자동 범위(calibration.py:114)와 0.2 s 폭 10구간(138행)을 섞어 쓴다. 0.2 s 구간에서는 한… |  |
| ML-F-67 | INFO | 오류 | ACCEPTED | NEW | — | src/training/calibration.py:104 | 흡음률이 잘리면 실현 RT60이 목표와 달라지는데 planner.py:368은 자르기 전 목표값을 라벨로 기록한다. |  |
| ML-F-68 | WARN | 오류 | ACCEPTED | NEW | — | src/training/adaptation.py:9 | 두 도메인 표본 수가 다르면 무정보 기준 BCE가 ln 2보다 작아 해석이 틀린다. 또 표준화 통계를 평가 절반까지 포함해 계산하고(76행) 행 단위 무작위 분할이라 "held-o… |  |
| ML-F-69 | WARN | 모호함 | ACCEPTED | RECURRING(F-10) | C39 | design_md/W300000/W3_requirements.md:67 | "근방"·"횡보"·"유의미"의 범위와 관측 구간이 없어 판정할 수 없다. |  |
| ML-F-70 | WARN | 모호함 | ACCEPTED | NEW | C39 | design_md/W300000/W3_requirements.md:82 | "합리적으로"는 검증할 수 없고, 같은 문서 48행의 "허용 가능한 범위"와 52행의 "일관되게"도 수치가 없다. |  |
| ML-F-71 | INFO | 모호함 | ACCEPTED | NEW | — | design_md/W200000/W2_requirements.md:72 | −40 dB의 기준(절대 dBFS인지 최대 프레임 대비인지)과 프레임 길이가 없다. vad.py:4-5가 최대 프레임 RMS 대비 1 ms로 임의로 정했다. |  |
| ML-F-72 | INFO | 모호함 | ACCEPTED | NEW | — | design_md/W200000/W2_requirements.md:50 | %p인지 상대 %인지, 장면별인지 누적인지 불명확하고 AC(54행)의 ± 5 %와 등호 처리도 다르다. 코드는 누적 5 %p 미만(publish.py:143)으로 해석했다. |  |
| ML-F-73 | WARN | 억지 | ACCEPTED | NEW | — | design_md/W300000/W3_assumptions_and_constraints.md:6 | 정답이 있는 실측 데이터 5 % 미만 제약과 REQ-301의 50/50 합성·실측 학습(W3_requirements.md:18), 참조가 있는 실측 장면으로 학습한 v3/v4-re… |  |
| ML-F-74 | WARN | 오류 | ACCEPTED | NEW | C23 | design_md/W400000/W4_requirements.md:34 | 판정에 쓴 실측 장면은 단일 화자 구간 두 개를 짧은 쪽 길이의 20~60 %로 겹쳐 만든 것(ami.py:209·242)이며 SNR 5 dB·30 % 조건을 만들거나 측정하지 않… |  |
| ML-F-75 | WARN | 오류 | ACCEPTED | RECURRING(F-05) | C30 | design_md/W400000/W4_requirements.md:14 | PESQ·STOI 구현이 저장소 파이썬 코드에 없고, RTF 시험(test_evaluation.py:96-107)도 SI-SDR만 측정하면서 REQ-401 제약의 근거로 쓰인다. |  |
| ML-F-76 | INFO | 오류 | ACCEPTED | NEW | — | src/training/neural.py:296 | 임의 코드 실행이 가능한 pickle 로드이며 experiment.json의 sha256과 대조하지 않는다. 저장 내용은 텐서와 기본형뿐이라 weights_only=True로 충분… |  |
| EXP-F-01 | WARN | 오류 | ACCEPTED | NEW | — | scripts/release_gate.py:37 | 게이트 CLI가 세션이 아니라 장면(scene_id)을 세션으로 세므로 `min_sessions: 20`과 "세션 쌍 부트스트랩"(설계 §6.2)이 장면 수로 충족되고, 실제 산출… |  |
| EXP-F-02 | WARN | 오류 | ACCEPTED | RECURRING(F-04) | C26 | scripts/release_gate.py:10 | 선언된 `--blind-checkpoint` 옵션은 argparse에 없고 동결 후보 검사 자체가 구현되어 있지 않다(실행 확인: "unrecognized arguments: --… |  |
| EXP-F-03 | WARN | 오류 | ACCEPTED | NEW | C17 | src/evaluation/gate.py:55 | 기준 평균이 0이면 `min_sessions` 검사 전에 반환하므로 세션 1개로도 pass가 나온다(실행 확인: 1세션, cpwer=der=0이면 세 비교 규칙과 전체 판정이 모두… |  |
| EXP-F-04 | WARN | 오류 | ACCEPTED | NEW | C17 | src/evaluation/gate.py:93 | 회귀 규칙은 NaN 비교가 False라 통과로 처리된다. `metrics.wer`가 빈 참조에 inf를 반환하므로 후보·기준이 모두 inf인 조건은 degradation=nan인데… |  |
| EXP-F-05 | WARN | 오류 | ACCEPTED | NEW | C18 | scripts/run_real_data_experiments.py:787 | REQ-405 회귀는 "어떤 조건도 WER 절대 +0.5 %p 이상 악화 금지"(설계:229)인데 조건 매핑을 넘기지 않아 blind4·blind5 모두 "condition": "… | 재계산: blind4 ROOM_10035(1세션) WER +36.0 %p, blind5 4방 모두 개선 |
| EXP-F-06 | WARN | 오류 | ACCEPTED | NEW | C18 | reports/gate/gate.md:1 | REQ-405의 유일한 증거인 gate.md는 승인 전 규칙·구 지표(wer)·WER 세션 0개·INCONCLUSIVE 결과인데 추적표는 상태 주석 없이 verified로 집계한다… | 확인: gate.md INCONCLUSIVE, proposed, WER 세션 0 |
| EXP-F-07 | WARN | 오류 | ACCEPTED | NEW | C24 | scripts/trace_check.py:66 | 상태가 비었거나 알 수 없는 문자열(예: 접두어 오타)이어도 시험 함수 이름과 증거 파일의 존재만으로 "verified"가 되며 시험 실행·수용 기준 대조는 하지 않는다. 그 결과… |  |
| EXP-F-08 | WARN | 오류 | ACCEPTED | NEW | C21 | configs/traceability.yaml:46 | REQ-303 수용 기준의 둘째 절("3종 이상의 마이크 배열 환경 모두에서 성능 하락폭이 기준 모델 대비 절반 이하")은 v4-real로 측정된 적이 없다. 증거로 연결된 실음성… | 재계산: v1·v2의 robust/cal 모두 square4에서 절반 이하 조건 불충족. v4-real 측정 없음 |
| EXP-F-09 | WARN | 억지 | ACCEPTED | NEW | C21 | scripts/run_robustness_experiment.py:136 | 기준 모델 하락이 음수(미지 배열에서 오히려 개선)여도 robust 하락이 0 이하면 "halved: true"로 센다. summary_v2의 linear3·square4와 sum… |  |
| EXP-F-10 | WARN | 오류 | ACCEPTED | NEW | — | reports/experiments/req305/attribution.md:18 | 이후 v3-mix·v3-real·v4 실측 학습이 있었는데 요인표는 v1/v2의 cal−base만 다루며, REQ-305 수용 기준의 "Factor attribution 테이블이 … |  |
| EXP-F-11 | WARN | 오류 | ACCEPTED | NEW | — | scripts/req305_attribution.py:63 | "설계 §6.2"를 합격 조건으로 인용하지만 §6.2는 세션별 차이의 부트스트랩을 요구하는데 장면 단위 부트스트랩을 쓴다. AMI dev v1의 "충족"은 장면 CI 상한 −2.2… |  |
| EXP-F-12 | WARN | 오류 | ACCEPTED | RECURRING(F-10) | — | scripts/run_domain_gap_experiment.py:192 | REQ-404는 4종 요인 제거와 SI-SDR·WER 영향을 요구하지만 요인 2개·SI-SDRi·DER만 산출했고, WER을 입력에서 제외한 채 "factors_missing_me… |  |
| EXP-F-13 | WARN | 오류 | ACCEPTED | RECURRING(F-10) | C25 | configs/traceability.yaml:47 | REQ-304 수용 기준(합성·실측 각 1,000시간, 적대적 학습 50 에폭, BCE 0.69 횡보)은 실행되지 않았고 CORAL로 대체되었는데 상태 주석 없이 verified다… |  |
| EXP-F-14 | WARN | 오류 | ACCEPTED | NEW | C32 | design_md/W100000/W1_audit_remediation_design.md:232 | 승인된 decision_rules는 `der_vs_unprocessed`(−5.0 %p)를 합격 규칙으로 쓰고, SI-SDRi를 diagnostic_only로 두면서 REQ-303… |  |
| EXP-F-15 | WARN | 억지 | ACCEPTED | NEW | C20 | design_md/W100000/W1_audit_remediation_design.md:488 | 설계가 인정하듯 DER 조건은 분리가 안 되는 시스템도 통과시킨다(v2-base는 blind3에서 SI-SDRi −0.34 dB인데 원음 대비 DER −19.2 %p, v1-cal… |  |
| EXP-F-16 | WARN | 억지 | ACCEPTED | NEW | C19 | design_md/W100000/W1_audit_remediation_design.md:571 | 문제는 참조를 "A문장+B문장"으로 잇고 가설은 시간순으로 잇는 불일치인데, 시간순 참조·ORC형 WER 등 화자 귀속을 벌하지 않는 대안을 비교하지 않고 cpWER 하나만 규칙에… | 대안 지표 비교가 없음을 확인 |
| EXP-F-17 | WARN | 억지 | ACCEPTED | NEW | C19 | design_md/W100000/W1_audit_remediation_design.md:593 | 진단 자료는 AMI dev 160장면·4세션뿐이고 oracle의 지표 불이익은 +3.8 %p인데 v3-mix는 원음보다 +25.3 %p 나빠 대부분은 분리기 몫이며, blind2·… | 재계산: blind5 v4-real 시간순 WER 원음 대비 +24.6 %p(CI +20.8~+28.5) |
| EXP-F-18 | WARN | 오류 | ACCEPTED | NEW | C22 | design_md/W400000/W4_requirements.md:36 | 승인 개정(cpWER)은 설계 §6.2와 decision_rules에만 반영되고 요구사항 원문 REQ-305·REQ-402는 여전히 WER이라, 원문대로면 blind5는 원음 대비… |  |
| EXP-F-19 | WARN | 억지 | ACCEPTED | NEW | C23 | design_md/W400000/W4_requirements.md:34 | blind5 장면은 SNR을 지정·측정하지 않았고 중첩은 짧은 클립의 20~60 % 균등분포(`overlap: Tuple[float, float] = (0.2, 0.6)`)라 수용… |  |
| EXP-F-20 | WARN | 오류 | ACCEPTED | RECURRING(F-03) | — | design_md/W100000/W1_audit_remediation_design.md:213 | 승인 규칙은 근접 참조 파형이 없는 세션의 SI-SDRi 보고와 지도 손실을 금지하는데, 등록부의 모든 실측 세션은 has_ref_wave=false(유효 분모 "n_with_la… |  |
| EXP-F-21 | WARN | 오류 | ACCEPTED | RECURRING(F-03) | — | design_md/W100000/W1_audit_remediation_design.md:213 | 승인된 최소 수량은 주석 검수 10 %인데 다섯 등록부의 모든 행이 annotation_qc_sample=false로 검수 세션이 0개다. 검수 없이 정식 판정을 냈고 이 미충족이… |  |
| EXP-F-22 | WARN | 오류 | REJECTED-JUSTIFIED |  | — | src/datatools/notsofar.py:94 | 확인하지 않았다고 적으면서 `consent_verified`를 True로 하드코딩하므로, `validate_rows`의 "split assigned but consent_verif… | 설계 §13 실측 자료 절이 "동의는 코퍼스 라이선스로 확인한다"고 적었다. 라이선스의 동의 근거 자체는 ML-U-01로 남긴다 |
| EXP-F-23 | WARN | 오류 | ACCEPTED | RECURRING(F-04) | C26 | scripts/run_real_data_experiments.py:355 | BlindTestGuard는 메모리 객체라 매 실행에서 방금 계산한 해시로 freeze와 open을 연달아 호출해 항상 통과하고 실질 보호는 삭제 가능한 access_log.jso… |  |
| EXP-F-24 | WARN | 오류 | ACCEPTED | NEW | — | scripts/run_real_data_experiments.py:1167 | v3 단계(train_v3, ami_v3_dev, asr_diag_dev, ami_train_build)는 출력 폴더를 전역 OUT(=real_<tag>)에 쓰면서 태그를 검사하지… |  |
| EXP-F-25 | WARN | 오류 | ACCEPTED | NEW | — | src/datatools/ami.py:235 | 순서쌍으로 중복을 검사해 같은 두 구간의 (A,B)와 (B,A)가 별개 장면이 되므로 "장면 10개 이상" 기준이 고유 쌍 5개로도 충족되고, 소규모 회의의 장면 수가 2·4·6·… | 재계산: 고유 쌍 10개 이상은 blind4 24→14세션, blind5 26→21세션 |
| EXP-F-26 | WARN | 억지 | ACCEPTED | NEW | — | configs/traceability.yaml:46 | 세션 부트스트랩은 26세션을 독립으로 보지만 등록부상 (방, 참가자 집합) 조합은 4개(11·7·5·3세션)뿐이고 화자도 12명이라 실효 표본은 4군집이며 blind4도 방 5개·… | 확인: blind5 군집 4개·화자 12명 |
| EXP-F-27 | WARN | 억지 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:725 | 사전 등록 회의의 절반(blind4 26/50, blind5 26/52)이 "0.5 s 안에 다른 사람 발화 없음" 구간 부족으로 제외되어, 발화가 빽빽한 회의가 체계적으로 빠지고… |  |
| EXP-F-28 | WARN | 억지 | ACCEPTED | NEW | C31 | design_md/W100000/W1_audit_remediation_design.md:506 | blind2까지는 같은 버전 base(v1-base)가 기준이었는데 blind2에서 더 약했던 v2-base(−0.23 vs +0.26 dB)로 바꾸면서 선택 이유를 적지 않았다.… |  |
| EXP-F-29 | WARN | 오류 | ACCEPTED | NEW | — | configs/decision_rules.yaml:6 | 상태(proposed→approved)와 지표(wer→cpwer)가 바뀌었는데 버전이 1 그대로라, gate.json(구 지표)과 blind4·5 result.json(신 지표)이… |  |
| EXP-F-30 | WARN | 오류 | ACCEPTED | NEW | — | scripts/run_neural_benchmark.py:109 | 버전 고정 벤치마크 synthmeet-2spk-1h의 릴리스를 임시 폴더에 만들고 실행 끝에 삭제하므로 보존된 benchmark_spec.yaml로는 `load_benchmark`… |  |
| EXP-F-31 | WARN | 오류 | ACCEPTED | NEW | C51 | reports/experiments/real_v4/model_real/experiment.json:910 | 모든 학습·평가 기록이 커밋 fd867f9 + dirty이며 diff 해시가 없고, 해당 커밋에는 v1~v4 코드가 없어 실행 코드를 특정할 수 없다. 실측 학습의 data 항목도… |  |
| EXP-F-32 | WARN | 오류 | ACCEPTED | NEW | — | scripts/run_real_data_experiments.py:1054 | 실측 장면은 매니페스트 fingerprint가 None이고 평가도 기대 지문 None으로 호출되어, access_log·result 어디에도 평가 데이터의 해시가 남지 않는다. R… |  |
| EXP-F-33 | WARN | 오류 | ACCEPTED | RECURRING(F-04) | — | scripts/run_real_data_experiments.py:917 | 실측 학습 세션(AMI 16회의, NOTSOFAR 71회의)은 split=train으로 어느 등록부에도 없고 누수 검사 때만 "dev"로 위장해 넣은 뒤 버린다(다섯 CSV의 sp… |  |
| EXP-F-34 | WARN | 오류 | ACCEPTED | NEW | C16 | src/datatools/metrics.py:62 | SI-SDRi는 음수가 될 수 있는데 누락 화자는 0.0으로 채워져 나쁜 추정을 빼면 점수가 오른다(실행 확인: 2스트림 51.0 → 1스트림 74.8). 선언된 불변식이 성립하지… |  |
| EXP-F-35 | WARN | 오류 | ACCEPTED | NEW | — | src/evaluation/asr.py:65 | POSIX 모드 `shlex.split`은 역슬래시를 이스케이프로 지워 Windows 경로 명령을 망가뜨린다(실행 확인: `C:\whisper\main.exe` → `C:whisp… |  |
| EXP-F-36 | WARN | 오류 | ACCEPTED | NEW | C38 | reports/perf/pilot_report.md:20 | 저장량 외삽은 잔향 꼬리를 뺀 scene_duration_s=10으로 나눠 580.1/359.4 TB를 냈지만, 같은 표의 QC 처리량은 꼬리를 포함한 실측 길이(0.05767 h… |  |
| EXP-F-37 | WARN | 오류 | ACCEPTED | NEW | — | reports/experiments/e2e_synthetic_v1/qc_report.json:18 | 릴리스된 데이터셋의 중첩률이 medium 0.265(목표 0.2), hard 0.413(목표 0.5)으로 두 단계 모두 ±5 % 기준 미달인데 150/150장면이 수용됐고 거부 사… |  |
| EXP-F-38 | WARN | 억지 | ACCEPTED | RECURRING(F-10) | C29 | design_md/W300000/W3_requirements.md:37 | KL의 구간·범위·표본 수가 요구사항에 없고, 첫 시도(0.22→0.25) 실패 후 n=300·층화 배정으로 바꾼 뒤 0–2 s를 0.2 s 폭 10구간으로 나눈 거친 히스토그램에… |  |
| EXP-F-39 | WARN | 오류 | ACCEPTED | RECURRING(F-06) | C28 | design_md/W400000/W4_requirements.md:77 | 같은 요구사항의 수용 기준은 0.5 % 악화를 "허용 한도 … 초과"로 Fail 처리하라고 하여 제약(1 % 미만 허용)과 모순되고 %와 %p도 구분되지 않는다. 설계:229가 0… |  |
| EXP-F-40 | WARN | 오류 | ACCEPTED | RECURRING(F-05) | C30 | design_md/W400000/W4_requirements.md:14 | 평가 코드(metrics.py, compare.py)와 REQ-401 산출물에는 PESQ·STOI가 없고, 수용 기준의 "Baseline을 초과"도 분리 기준 모델 없이 원음(0 … |  |
| EXP-F-41 | WARN | 모호함 | ACCEPTED | NEW | C39 | design_md/W300000/W3_requirements.md:52 | "일관되게", REQ-303 제약 "허용 가능한 범위", REQ-304 "0.69 근방에서 횡보하고 유의미하게", REQ-305 "합리적으로 도출"은 관측 기준이 없고, REQ-3… |  |
| EXP-F-42 | WARN | 모호함 | ACCEPTED | NEW | — | configs/decision_rules.yaml:13 | WER/cpWER 집계(장면별 비율의 평균 후 세션 평균 vs 총오류/총단어)가 규칙에 없고 코드는 장면 비율 평균을 쓴다. temperature 0 고정 Whisper의 반복 출… |  |
| EXP-F-43 | WARN | 오류 | ACCEPTED | NEW | — | reports/progress/261124_asr_metric_progress.md:47 | 설계는 eval 세트를 blind4 50 + 미개봉 79 = 129회의로 다루고 공식 저장소도 eval-full "129 meetings"로 적어 137과 어긋난다. 검증 URL:… |  |
| EXP-F-44 | INFO | 오류 | ACCEPTED | NEW | — | scripts/run_real_data_experiments.py:745 | 사전 등록은 50회의로 개정되었고(preregistration.json:65) 코드도 목록 전체를 검사하는데 docstring과 §18 본문은 30회의로 남아 있다. 파일 머리 d… |  |
| EXP-F-45 | INFO | 오류 | ACCEPTED | NEW | C52 | reports/experiments/blind5_notsofar/eval/comparison.md:5 | 수용 지표가 cpWER로 바뀌었는데 보고서 평균표에는 cpWER 열이 없어 시스템별 cpWER을 Markdown에서 볼 수 없고 짝 차이도 장면 단위 CI뿐이다. blind4·re… |  |
| EXP-F-46 | INFO | 오류 | ACCEPTED | RECURRING(F-12) | C02 | design_md/W300000/W3_requirements.md:22 | evidence_pack 폴더와 `unit/test_mixed_dataset_loader.py`, `e2e/…` 시험 경로가 실재하지 않는다. traceability.yaml이 시… |  |
| EXP-F-47 | INFO | 오류 | ACCEPTED | NEW | — | src/datatools/real_sessions.py:9 | 코드의 필수 열에는 `speakers`가 있으나 인용한 설계 §6.1 목록에는 없다. 또한 `room_id`·`speakers`가 빈 값이어도 검증을 통과해 화자 누수 검사가 공허… |  |
| EXP-F-48 | INFO | 오류 | ACCEPTED | NEW | — | design_md/W100000/W1_audit_remediation_design.md:377 | v1 base의 실제 학습 장면은 1,199개다. REQ-302 수용 사례도 요구 100개 중 99개만 쓰였는데(추정 실패 1개 제외) 제외 사실이 보고에 없다. |  |
| EXP-F-49 | INFO | 오류 | ACCEPTED | NEW | C53 | src/evaluation/compare.py:63 | 각 참값에 가장 가까운 추정을 중복 허용으로 고르므로 추정을 많이 내거나 한 방향만 맞혀도 오차가 작아진다. 같은 파일의 다른 지표가 쓰는 1:1 매칭과 다르다. |  |
| EXP-F-50 | INFO | 모호함 | ACCEPTED | NEW | — | reports/experiments/real_v4/build.json:24 | dev1 선택은 장면 1개 이상인 회의를 모두 세션으로 세어 4장면 회의가 40장면 회의와 같은 가중치를 갖는데, blind 세트의 10장면 기준과 다른 이 규칙이 사전 등록에 정… |  |
| EXP-F-51 | INFO | 오류 | REJECTED-TRIVIAL |  | — | reports/progress/implementation_roadmap.md:8 | 이 내용은 이미 커밋 df00595에 포함되어 있어 기준 커밋 표기가 낡았다. 정본 로드맵이 실제 상태와 다른 커밋을 가리킨다. | 커밋 직전 작업 트리 표기 |
