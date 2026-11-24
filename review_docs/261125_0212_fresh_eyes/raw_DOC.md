### 발견
- ID: DOC-F-01 / 축: 오류 / 심각도: CRITICAL
  위치: C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:265
  인용: "Sabine RT60 (콘크리트) | ~0.2 s | 0.206 s | ✅" (PROJECT_SUMMARY.md:265)
  설명: 5×4×3 m(V=60, S=94)에서 0.206 s는 평균 α=0.5일 때의 값(0.161·60/47=0.2055)이며, 매뉴얼 부록의 콘크리트 α(500 Hz)=0.02로는 5.14 s다. 원본 스모크 로그(uf_impl_report:185 "Sabine RT60: 0.206 s")에는 재질 조건이 없는데 요약이 '콘크리트'와 기댓값 ~0.2 s를 붙여 틀린 값을 통과로 기록했으므로 검증 증적이 허위다.
  제안: 실제 입력 조건을 적고 콘크리트 기댓값을 다시 계산해 재시험 기록으로 교체한다.
  의존: 없음
- ID: DOC-F-02 / 축: 환각 / 심각도: CRITICAL
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:453
  인용: "full I/O contracts in uf_detail_motion.md" (uf.md:453)
  설명: W131–W134의 전체 I/O 계약 근거로 인용한 `uf_detail_motion.md`가 저장소 어디에도 없다(파일 존재 확인). UF-W132·W133·W134는 uf.md에 블록이 하나도 없어 계약의 유일한 근거가 존재하지 않는 파일이다.
  제안: 해당 파일을 작성하거나 인용을 지우고 W132–W134 계약을 uf.md에 직접 넣는다.
  의존: 없음
- ID: DOC-F-03 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:184; C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:187; C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:160; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:48
  인용: "[OK] ISM order=1: 26 image sources" (uf_impl_report_20260321.md:184); "ALL CORE SMOKE TESTS PASSED" (uf_impl_report_20260321.md:187); "test_w122 expects 6" (uf_impl_report_20260321.md:160); "exactly 6" (verification_plan.md:48)
  설명: 수락 기준이 '정확히 6'인 항목이 26으로 나왔는데 [OK]와 전체 통과로 기록됐다. 같은 보고서 NOTE-01이 불일치를 공개하므로 은폐는 아니지만 통과 판정은 사실과 다르다.
  제안: 해당 행을 FAIL로, 총괄 판정을 부분 실패로 고친다.
  의존: 없음
- ID: DOC-F-04 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:3; C:/Users/user/AI_workspace/audioSeparation/W100000/design_analysis_report.md:35; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:187
  인용: "Original 44 UFs retained; I/O contracts, algorithm summaries, and edge cases added." (uf.md:3); "44 UFs listed as one-liner descriptions." (design_analysis_report.md:35); "44개 UF 블록 전부 타입·단위·범위 명세" (PROJECT_SUMMARY.md:187)
  설명: 원 설계 §5의 UF는 80개이고 uf.md에는 47개 블록(원본 44 + 신규 3)만 있다. W132·W133·W134·W142·W144·W153·W154 전부 등 36개 UF의 계약이 빠졌는데 '44개 전부 유지·명세'로 적어 누락을 가린다.
  제안: UF 총수를 80으로 정정하고 빠진 36개의 목록과 처리(작성/제외)를 명시한다.
  의존: 없음
- ID: DOC-F-05 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:48; C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:9; C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:58
  인용: "| IF-W142 | REQ-W07: perturbation distribution | UF-W142-02 | ✅ | |" (uf_if_coverage_review.md:48); "⚠️ PARTIAL — UF exists but I/O contract or algorithm insufficient" (uf_if_coverage_review.md:9); "UF-W153-03 | ✅" (uf_if_coverage_review.md:58)
  설명: ✅로 인용된 UF-W142-02, W144-01/03, W151-03, W152-03, W153-01/03, W154-01/02는 uf.md에 블록 자체가 없다. 문서 자체 범례로는 최대 ⚠️이므로 커버리지 판정이 부풀려졌다.
  제안: 블록이 없는 UF를 근거로 한 행을 ⚠️/❌로 내리고 집계를 다시 한다.
  의존: 없음
- ID: DOC-F-06 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:109; C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:110; C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:112; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:189
  인용: "Total REQ Acceptance Criteria | 35" (uf_if_coverage_review.md:109); "✅ COVERED | 25 (71%)" (uf_if_coverage_review.md:110); "❌ UNCOVERED | 2 (6%)" (uf_if_coverage_review.md:112); "71% COVERED" (PROJECT_SUMMARY.md:189)
  설명: 표 본문은 43행(✅36, ⚠️7, ❌0)이고 requirements.md의 AC는 37개라 35/25/8/2 어느 값도 재현되지 않는다. REQ-W05 정위 오차 <5° RMS, REQ-W09 필수 필드 누락·스키마 호환, REQ-W11 dataset_index AC는 행이 아예 없다.
  제안: 37개 AC를 행 기준으로 전수 매핑하고 집계와 재인용 값을 고친다.
  의존: 없음
- ID: DOC-F-07 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:115; C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:73; C:/Users/user/AI_workspace/audioSeparation/W100000/W100000_Spatial_Simulator_Design.md:138
  인용: "Resolve GAP-01 and GAP-02 (add UF-W122-05 and UF-W133-05)" (uf_if_coverage_review.md:115); "GAP-02. Event timing alignment validation UF missing (❌ UNCOVERED)" (uf_if_coverage_review.md:73); "UF-W133-04**: Validate temporal alignment across all entities" (W100000_Spatial_Simulator_Design.md:138)
  설명: Stage 8 이전 필수 조치로 적은 UF-W122-05·W133-05가 uf.md·구현 보고서 어디에도 없는데 같은 날짜의 Stage 8 검증 계획이 확정됐다. GAP-02는 원 설계에 있는 UF-W133-04(정렬 검증)를 빠뜨린 채 없다고 단정한다.
  제안: GAP별 처분(추가/기각 사유)을 기록하고 UF-W133-04와의 관계를 정리한다.
  의존: 없음
- ID: DOC-F-08 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:116; C:/Users/user/AI_workspace/audioSeparation/W100000/W100000_Spatial_Simulator_Design.md:192; C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:106; C:/Users/user/AI_workspace/audioSeparation/W100000/W100000_Spatial_Simulator_Design.md:179; C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:101; C:/Users/user/AI_workspace/audioSeparation/W100000/W100000_Spatial_Simulator_Design.md:173
  인용: "UF-W154-04 | `plot_rt60_comparison`" (uf_impl_report_20260321.md:116); "UF-W154-04**: Provide scene replay for debugging" (W100000_Spatial_Simulator_Design.md:192); "UF-W152-03 | `track_resource_usage`" (uf_impl_report_20260321.md:106); "UF-W152-03**: Resume interrupted generation jobs" (W100000_Spatial_Simulator_Design.md:179); "UF-W151-03 | `load_config_from_file`" (uf_impl_report_20260321.md:101); "UF-W151-03**: Support seed-based deterministic reproduction" (W100000_Spatial_Simulator_Design.md:173)
  설명: 구현 보고서가 UF-ID를 다른 기능에 다시 배정하고 IMPLEMENTED로 적었다(W151-03/04, W152-03/04, W134-03, W154-04). 씬 리플레이·정확도/시간 절충 UF가 사라졌고, 커버리지 검토의 '재개=UF-W152-03' 추적 링크가 자원 추적 함수로 연결된다.
  제안: 원 UF-ID를 복원하고 새 함수에는 새 ID를 주며 미구현 UF는 NOT IMPLEMENTED로 적는다.
  의존: 없음
- ID: DOC-F-09 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:13; C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:14; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:60
  인용: "RT60 range | 0.05 s – 5.0 s" (assumptions_and_constraints.md:13); "max(3×RT60, 0.5 s), capped 4.0 s | Energy cutoff at −60 dB" (assumptions_and_constraints.md:14); "energy must decay ≥ 60 dB from peak to end" (requirements.md:60)
  설명: RT60>4 s이면 4.0 s 상한에서 감쇠가 60 dB에 못 미쳐(5 s면 48 dB) 세 조건을 동시에 만족할 수 없다. 3×RT60은 −180 dB 지점이라 근거 '−60 dB'와도 맞지 않는다.
  제안: RIR 상한을 RT60 범위에 맞추거나 60 dB 요구의 적용 RT60 범위를 제한한다.
  의존: 없음
- ID: DOC-F-10 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:96; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:99; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:101
  인용: "shoebox 5×4×3, concrete walls" (verification_plan.md:96); "DRR > 0 dB (direct path stronger than average reverb)" (verification_plan.md:99); "Energy decays ≥ 60 dB from peak by RIR end" (verification_plan.md:101)
  설명: 문서 값 α≈0.02~0.03이면 Sabine RT60은 3.4–5.1 s, 임계거리는 약 0.2 m라 거리 미지정 DRR>0 dB는 통상 배치에서 성립하지 않는다. α=0.02이면 4 s RIR에서 60 dB 감쇠도 불가능하다.
  제안: 거리와 재질을 고정하고 이론값에서 유도한 DRR·감쇠 기준으로 바꾼다.
  의존: 없음
- ID: DOC-F-11 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:44; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:48; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:308; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:316
  인용: "delay quantized to 1/Fs resolution" (requirements.md:44); "angular error < 1° at SNR ≥ 20 dB" (requirements.md:48); "두 조건은 정수 지연에서 함께 만족할 수 없다" (W1_audit_remediation_design.md:308); "분수 지연은 2° 이하" (W1_audit_remediation_design.md:316)
  설명: REQ-W03은 1/Fs 양자화와 2마이크 TDOA <1°를 함께 요구하고 마이크 간격·관측 조건이 없으며, 개선 설계가 양립 불가를 인정했는데도 요구사항 원문이 고쳐지지 않았다. 보고된 분수 지연 결과(2° 이하)도 1° 기준 충족을 보이지 못한다.
  제안: REQ-W03에 간격·평면 조건·분수 지연 허용을 넣어 개정하고 1° 충족 시험을 연결한다.
  의존: 없음
- ID: DOC-F-12 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/clarification_log.md:43; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:154; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:155; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:113; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:117
  인용: "bit-identical waveforms across runs and platforms (modulo IEEE 754 platform differences)" (clarification_log.md:43); "MD5 of all WAV files match between machines" (verification_plan.md:154); "threshold relaxed to RMS error < −100 dB" (verification_plan.md:155); "32비트 Float 연산 라운딩 오차를 제외하고" (W1_requirements.md:113); "MAE(Mean Absolute Error)가 0 이어야 한다" (W1_requirements.md:117)
  설명: 재현성 기준이 비트 동일·MD5 일치와 RMS/라운딩 허용을 같은 항목에 병기해 1 LSB 차이의 합격 여부가 정해지지 않는다. verification_plan:229는 'any MD5 mismatch'를 출시 차단으로 둔다.
  제안: 동일 기계=MD5, 이기종=RMS 임계로 기준을 나누고 단일 값으로 고정한다.
  의존: 없음
- ID: DOC-F-13 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:925; C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:30
  인용: "동적 씬에서는 타임라인 생성에 미세한 차이가 발생할 수 있습니다" (USER_MANUAL.md:925); "Bit-identical given (config, seed) pair" (assumptions_and_constraints.md:30)
  설명: 매뉴얼은 동적 씬에서 같은 시드라도 결과가 다를 수 있다고 안내하지만 제약 CC-04와 REQ-W14(동일 시드 동일 궤적)는 동일 결과를 요구한다.
  제안: 동적 씬 재현성을 시험으로 확인한 뒤 FAQ를 삭제하거나 CC-04에 예외를 명시한다.
  의존: 없음
- ID: DOC-F-14 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/clarification_log.md:18; C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:11; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:158; C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:54
  인용: "Shoebox must support dimensions up to 30 m × 20 m × 10 m" (clarification_log.md:18); "10 m³ – 5000 m³" (assumptions_and_constraints.md:11); "tiny room (2×2×2 m)" (verification_plan.md:158); "Volume < 10 m³ → warning; volume > 5000 m³ → warning" (uf.md:54)
  설명: 지원해야 하는 30×20×10 m는 6000 m³로 같은 문서의 최대 5000 m³를 넘고, E2E-04의 2×2×2 m(8 m³)는 최소 10 m³ 미만이다. REQ-W01은 이를 제약, UF-W111-04는 경고로 다뤄 거부/통과가 갈린다.
  제안: 부피와 변 길이 범위를 정합시키고 범위 밖 입력의 처리(오류/경고)를 하나로 정한다.
  의존: 없음
- ID: DOC-F-15 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/clarification_log.md:13; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:93
  인용: "Simulation tick = one audio segment of length 20–50 ms (configurable). Scene state may update at 20 Hz (50 ms segments) to 100 Hz (10 ms segments)" (clarification_log.md:13); "Segment length 10–100 ms" (requirements.md:93)
  설명: 틱 길이가 20–50 ms, 10–50 ms(20–100 Hz), 10–100 ms로 세 가지다. 10 ms 틱이 유효한지 판정할 수 없다.
  제안: 틱·세그먼트의 관계와 허용 범위를 한 값으로 통일한다.
  의존: 없음
- ID: DOC-F-16 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:265; C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:17; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:47
  인용: "A = ref_distance / max(distance, 0.01). Clamped to [0,1] for near-field safety." (uf.md:265); "0.1 m – 25 m" (assumptions_and_constraints.md:17); "(inverse-distance law)" (requirements.md:47)
  설명: [0,1] 클램프 때문에 지원 거리 0.1–1 m 전 구간에서 감쇠가 1.0으로 고정되어 역거리 법칙(0.5 m→2.0)이 깨진다. 0.01 m 하한도 클램프 뒤에는 의미가 없다.
  제안: 클램프를 제거하고 최소 거리 하한만 두거나 REQ-W03에 근거리 예외를 적는다.
  의존: 없음
- ID: DOC-F-17 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:382
  인용: "N < 0 (source in diffraction shadow) → gain = 0 dB" (uf.md:382)
  설명: Maekawa/Fresnel 규약에서 그림자 영역은 N>0이고 N<0은 가시(조명) 영역이므로 괄호 설명이 반대다. 그대로 구현하면 그림자 속 경로의 손실이 0 dB가 된다.
  제안: 'N<0(가시 영역)'으로 고치고 N=0 근처(−4.8 dB 불연속) 처리도 정의한다.
  의존: 없음
- ID: DOC-F-18 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:200; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:203; C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:380
  인용: "Maekawa approximation; loss range 0–20 dB" (requirements.md:200); "loss is within ±3 dB of analytical Maekawa result" (requirements.md:203); "`diffraction_gain_db`: float ∈ [−∞, 0]" (uf.md:380)
  설명: 10·log10(3+20N)은 N>4.85(4 kHz에서 경로차 약 0.21 m)면 20 dB, N>9.8이면 23 dB를 넘어 20 dB 상한과 ±3 dB 정확도가 충돌한다. UF 출력 범위는 −∞까지라 상한 적용 위치도 정해지지 않았다.
  제안: 상한을 조정하거나 ±3 dB 기준에서 상한 적용 구간을 제외한다고 명시한다.
  의존: 없음
- ID: DOC-F-19 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:365; C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:99; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:199
  인용: "Estimate frequency-independent amplitude attenuation due to obstacle occlusion." (uf.md:365); "loss_db_per_band: float[6]" (if_list.md:99); "per octave band, visibility flag (bool)" (requirements.md:199)
  설명: REQ·IF는 옥타브 대역별 손실을 요구하지만 UF-W123-02는 주파수 무관 손실을 내고, 이를 UF-W123-03(Maekawa)과 합치는 규칙이 없다. UF-W124-01은 대역별 손실을 Dirac 임펄스에 적용하는 방법도 정의하지 않는다.
  제안: 두 손실의 결합식과 대역별 적용 필터를 UF-W123/W124에 정의한다.
  의존: 없음
- ID: DOC-F-20 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:337; C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:340; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:50
  인용: "Adjust ISM/tail parameters so the final RIR matches a target RT60." (uf.md:337); "Output: `RT60_measured`: float (s); `fitting_error_s`: float" (uf.md:340); "RIR with RT60≈0.3 s, target=0.5 s | fitting_error | ≤ 50 ms" (verification_plan.md:50)
  설명: 목표는 RT60 맞춤인데 출력에 조정된 RIR이 없고 알고리즘은 측정·편차 보고다. 그래서 0.3 s RIR에 0.5 s 목표를 준 시험은 오차가 약 200 ms라 통과할 수 없다.
  제안: 출력에 보정 RIR을 넣거나 UF를 '측정'으로 바꾸고 시험을 측정 오차 기준으로 고친다.
  의존: 없음
- ID: DOC-F-21 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:541; C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:540
  인용: "All surfaces fully absorbing (α=1) → RT60=0 (anechoic, valid)" (uf.md:541); "Sabine RT60 estimate from volume/absorption sum" (uf.md:540)
  설명: Sabine 식은 α=1에서도 0.161V/S>0(5×4×3 m이면 0.103 s)을 주어 RT60=0이 되지 않는다(0은 Eyring 극한). RT60=0을 '유효'로 하면 같은 알고리즘이 검사하는 AC-04 하한 0.05 s와도 모순된다.
  제안: α→1에서 쓸 식(Eyring)과 무반향 예외를 AC-04에 명시한다.
  의존: 없음
- ID: DOC-F-22 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:31; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:226; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:51
  인용: "within ±15% of Sabine/Eyring prediction" (requirements.md:31); "RT60 accuracy vs. Sabine | < ±10% | ±10–15% | > ±15%" (verification_plan.md:226); "Target RT60 오차율 < 10% 내외 유지" (W1_requirements.md:51)
  설명: 기준식이 Sabine/Eyring 중 무엇인지 정해지지 않았고 평균 α=0.5에서 둘은 약 39% 차이(0.206 대 0.148 s)라 ±15% 판정이 식 선택에 따라 뒤집힌다. 허용치도 10%/15%/'10% 내외'로 갈린다.
  제안: α 구간별 기준식과 단일 허용치를 고정한다.
  의존: 없음
- ID: DOC-F-23 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:65; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:170; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:311
  인용: "When RIRs generated on 8-core CPU, Then throughput ≥ 1000 RIRs/s" (requirements.md:65); "≥ 1000 RIRs/s per core" (verification_plan.md:170); "8 워커 정상 상태 1,578 RIR/s" (W1_audit_remediation_design.md:311)
  설명: 요구사항은 8코어 합계, 검증 계획은 코어당이라 8배 차이가 난다. 보고된 8워커 1,578 RIR/s는 전자는 통과, 후자는 실패다.
  제안: 코어당/합계 중 하나로 통일한다.
  의존: 없음
- ID: DOC-F-24 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:18; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:170; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:133; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:338
  인용: "unit: test_room_geometry.py; integration: test_scene_builder.py" (requirements.md:18); "bench_rir_throughput.py" (verification_plan.md:170); "`e2e/test_batch_scaling.py`" (W1_requirements.md:133); "원 요구사항 문서의 시험 경로는 존재하지 않았으므로" (W1_audit_remediation_design.md:338)
  설명: requirements.md·uf.md·verification_plan.md·W1_requirements.md 등이 선언한 시험·벤치 파일 38종(test_*.py 33, bench_*.py 5)이 저장소에 없다. 개선 설계가 부재를 인정했지만 원 문서에는 정정·대체 안내가 없다.
  제안: 각 문서의 Tests/Verification 항목을 traceability.yaml 노드로 바꾸거나 '대체됨' 표시를 붙인다.
  의존: 없음
- ID: DOC-F-25 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:18; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:75
  인용: "## 2. Unit Test Plan (per UF)" (verification_plan.md:18); "### Module W151: Configuration" (verification_plan.md:75)
  설명: UF별 계획이라면서 W113, W114, W115, W131–W134, W141, W142, W144, W152–W155와 UF-W122-03, W123-02/04의 시험이 없다. REQ-W03 TDOA, REQ-W05 정위, REQ-W07, W12, W14, W15의 수락 기준이 단위 계획에서 검증되지 않는다.
  제안: 누락 모듈의 시험 ID를 추가하거나 범위를 '핵심 UF만'으로 명시한다.
  의존: 없음
- ID: DOC-F-26 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:134; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:138
  인용: "2 speech sources (moving), 4-mic ULA" (verification_plan.md:134); "2 output WAV files (stereo rendered + clean reference per source)" (verification_plan.md:138)
  설명: 4채널 ULA 출력이 '스테레오'로, 음원 2개의 참조를 포함하면 최소 3개인 파일이 2개로 적혀 기준을 판정할 수 없다.
  제안: 채널 수와 파일 목록(혼합 4ch, 참조 2개 등)을 명시한다.
  의존: 없음
- ID: DOC-F-27 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:95; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:232; C:/Users/user/AI_workspace/audioSeparation/W100000/uf_if_coverage_review.md:51; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:317
  인용: "energy discontinuity < −60 dB at segment boundaries" (requirements.md:95); "spectral energy above 4.5 kHz < −40 dB" (requirements.md:232); "BW limit > −40 dB above 4.5 kHz" (uf_if_coverage_review.md:51); "500 Hz 톤, 1 m/s에서 4 kHz 이상 에너지 < −60 dB" (W1_audit_remediation_design.md:317)
  설명: dB의 기준값(통과대역·피크·프레임)과 측정 창이 없어 판정할 수 없고, 커버리지 검토는 부등호까지 반대로 적었다. 개선 설계 §12는 기준을 새로 해석해 시험했다.
  제안: 기준 레벨·창 길이·신호를 AC에 명시하고 부등호를 고친다.
  의존: 없음
- ID: DOC-F-28 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:92; C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:93
  인용: "α_i ∈ [max(0, α_i−3σ), min(1, α_i+3σ)]" (uf.md:92); "sample Gaussian perturbation per band; clip to [0,1]" (uf.md:93)
  설명: 정규 표본을 [0,1]에서만 자르면 ±3σ 밖 값이 나와 출력 계약을 위반한다. 기본 σ=0.05는 콘크리트 α(0.02)보다 커서 약 1/3이 0으로 잘리고 평균 α가 편향된다.
  제안: ±3σ 절단을 알고리즘에 넣고 σ를 α에 비례시키는 방식을 검토한다.
  의존: 없음
- ID: DOC-F-29 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:499; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:137; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:67
  인용: "Gaussian noise with power = 10^(noise_floor_dbfs/10) × full-scale" (uf.md:499); "`10^(L/20)/√2`이다" (W1_audit_remediation_design.md:137); "활성 구간 RMS를 이 값으로 맞춘다" (W1_audit_remediation_design.md:67)
  설명: UF 명세(풀스케일 전력=1 기준)와 개선 설계(AES17)는 잡음 전력이 3 dB 다르고 UF 명세가 갱신되지 않았다. `level_dbfs`·`−40 dBFS RMS`가 어느 기준인지도 정의되지 않았다.
  제안: dBFS 규약을 한 곳에 정의하고 UF-W143-01, REQ-W08, level_dbfs에 같은 기준을 적용한다.
  의존: 없음
- ID: DOC-F-30 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:79; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:102; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:318; C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:276
  인용: "Given source at 90° azimuth (right)" (requirements.md:79); "`az = atan2(dx, dz)`" (W1_audit_remediation_design.md:102); "좌표 규약은 전방 +z, 오른쪽 귀 −x다" (W1_audit_remediation_design.md:318); "`doa_az_rad`: float (−π, π]" (uf.md:276)
  설명: az=atan2(dx,dz)에서 +90°는 +x, 즉 왼쪽인데 REQ-W05는 90°를 오른쪽으로 정의해 좌우 부호가 반대다. REQ-W03·UF-W121-03은 방위 0 방향과 부호를 정의하지 않는다.
  제안: 방위 0/부호 규약을 requirements에 고정하고 REQ-W05의 부호나 식을 바꾼다.
  의존: 없음
- ID: DOC-F-31 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:421; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:318
  인용: "convolve RIR with each ear filter" (uf.md:421); "직접파와 각 이미지 소스에 그 경로의 도달 방향으로 적용한다" (W1_audit_remediation_design.md:318)
  설명: UF-W124-02는 직접파 DOA의 HRTF 한 쌍을 RIR 전체(반사·꼬리 포함)에 컨볼루션해 모든 반사가 같은 방향에서 오게 되며, 개선 설계의 경로별 적용과 충돌한 채 남아 있다.
  제안: UF-W124-02를 경로별 적용 계약으로 갱신한다.
  의존: 없음
- ID: DOC-F-32 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:329
  인용: "Bandpass filter RIR into octave bands; apply band-specific decay; sum bands." (uf.md:329)
  설명: 입력 base_rir가 이미 감쇠된 RIR이면 대역 감쇠를 다시 곱할 때 유효 RT60이 조화 결합(0.5 s와 0.5 s → 0.25 s)으로 짧아진다. 비감쇠 입력인지 차분 감쇠인지 정의가 없다.
  제안: 적용 포락선을 1/RT60_band − 1/RT60_base 차분으로 정의하거나 입력을 비감쇠로 명시한다.
  의존: 없음
- ID: DOC-F-33 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:149; C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:144; C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:112; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:143
  인용: "σ ≤ 5 mm; clock skew ≤ 1 sample" (if_list.md:149); "**Downstream IFs:** IF-W142" (if_list.md:144); "IF-W141 → IF-W142 → IF-W143 → IF-W144" (verification_plan.md:112); "위치 오차는 **전파 계산 전에** 수음기 좌표에 더한다" (W1_audit_remediation_design.md:143)
  설명: if_list·IT-W04는 배열 위치 오차(IF-W142)를 렌더와 마이크 응답 뒤에 두는데, 출력이 기하뿐이고 W143 입력은 신호라 오차가 파형에 반영될 경로가 없다. 개선 설계의 '전파 전 적용'과 순서가 반대다.
  제안: IF-W142를 W115/W121 앞으로 옮기고 IT-W04 체인을 고친다.
  의존: 없음
- ID: DOC-F-34 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:198; C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:197; C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:539
  인용: "acoustic plausibility checks (RT60 bounds, DRR range)" (if_list.md:198); "ValidationResult {passed: bool, warnings: List[str], errors: List[str]}" (if_list.md:197); "`PlausibilityReport` {passed: bool, predicted_RT60: float, predicted_DRR_db: float, warnings: List[str]}" (uf.md:539)
  설명: DRR 허용 범위가 어느 문서에도 수치로 없어 W155의 렌더 차단 기준을 판정할 수 없다. IF 출력(errors 포함)과 UF 출력(errors 없음, 예측값 포함)도 다르다.
  제안: DRR 허용 범위와 공통 출력 타입을 정의한다.
  의존: 없음
- ID: DOC-F-35 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:15; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:171; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_assumptions_and_constraints.md:13
  인용: "8 simultaneous speech sources" (assumptions_and_constraints.md:15); "참여자 수 (2–12)" (USER_MANUAL.md:171); "최대 동시 10개" (W1_assumptions_and_constraints.md:13)
  설명: Zoom 생성기는 12명+TV까지 허용해 AC-06 상한 8을 넘고 다른 제약 문서는 10이다. WBS:161이 정합 필요를 지적했지만 세 문서 모두 그대로다.
  제안: 음원 상한을 하나로 정하고 생성기 범위와 검증기를 맞춘다.
  의존: 없음
- ID: DOC-F-36 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_assumptions_and_constraints.md:12; C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:12; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_assumptions_and_constraints.md:6; C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:28; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_assumptions_and_constraints.md:16
  인용: "$50m \times 50m \times 20m$ 이하" (W1_assumptions_and_constraints.md:12); "Each side 1–30 m" (assumptions_and_constraints.md:12); "실시간 배수(Real-time factor) 0.1 이하" (W1_assumptions_and_constraints.md:6); "≥ 1000 scenes/hour on 8-core CPU" (assumptions_and_constraints.md:28); "0.1s ~ 5.0s" (W1_assumptions_and_constraints.md:16)
  설명: W1_*(REQ-001~008)와 W100000/*(REQ-W01~W15) 두 요구 집합이 방 크기(50,000 대 5,000 m³), RT60 하한(0.1 대 0.05 s), 샘플레이트(2종 대 5종), 처리 속도(10 s당 1 s 대 3.6 s)에서 다른데 정본 지정이 없다.
  제안: 정본을 하나로 지정하고 나머지를 폐기(superseded) 표시한다.
  의존: 없음
- ID: DOC-F-37 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:53; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:15
  인용: "동일 위치에 배치된 단일 소스와 1채널 마이크 (d=1m) 및 반사 차수 1" (W1_requirements.md:53); "최소 폴리곤 수는 10,000개 미만 제한" (W1_requirements.md:15)
  설명: '동일 위치'와 d=1 m가 모순이고 방 크기·재질 없이 1차 반사 조건의 RT60 0.3 s를 ±0.03 s로 판정하라고 한다. '최소'이면서 '미만 제한'인 폴리곤 조건은 하한인지 상한인지 알 수 없다.
  제안: 거리·방·재질·잔향 모델을 명시하고 폴리곤 조건을 최대값으로 고친다.
  의존: 없음
- ID: DOC-F-38 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:87; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:68; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:98
  인용: "THD(Total Harmonic Distortion)가 일정비율 증가해야 한다" (W1_requirements.md:87); "HRTF 보간 오차 최소화. 어레이 마이크 간 거리는 최저밀리미터 수준(예: 0.04m)" (W1_requirements.md:68); "디스크 I/O 속도 최적화" (W1_requirements.md:98)
  설명: 비율·오차·속도의 수치가 없어 검증할 수 없고 0.04 m(40 mm)는 밀리미터 수준의 예시가 아니다.
  제안: THD 증가량, 보간 오차 한도, 위치 공차(mm), 쓰기 속도를 수치로 적는다.
  의존: 없음
- ID: DOC-F-39 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_requirements.md:125; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:151; C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:28
  인용: "100,000시간 분량의 합성 데이터 세트" (W1_requirements.md:125); "Generating 100k-scene datasets" (requirements.md:151); "Enables dataset of 100k scenes in ≤ 100 hours" (assumptions_and_constraints.md:28)
  설명: 10만 시간과 10만 씬(10 s면 약 278시간)은 규모가 약 360배 다르다. REQ-W10 속도로 10만 시간을 만들면 약 36,000시간이 걸려 성능 목표의 근거가 어느 쪽인지 불명확하다.
  제안: 목표 규모를 오디오 시간으로 통일하고 처리량 목표를 역산한다.
  의존: 없음
- ID: DOC-F-40 / 축: 환각 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:43
  인용: "air_atten ≈ 0.12 dB (ISO 9613)" (verification_plan.md:43)
  설명: ISO 9613-2:1996 표 2의 4 kHz 계수는 22.9–88.8 dB/km(10 m에서 0.23–0.89 dB)라 ±0.01 dB 기준으로 어떤 표 조건과도 맞지 않는다(검증: https://puc.sd.gov/commission/dockets/electric/2019/el19-003/KMExhibit9.pdf 표 2). 계수를 정하는 온도·습도도 지정되지 않았다.
  제안: 온도·습도를 고정하고 ISO 9613-1 계산값으로 기댓값을 교체한다.
  의존: 없음
- ID: DOC-F-41 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:32; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:1033; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:31
  인용: "concrete α=[0.02,0.02,0.03,0.04,0.05,0.05]" (verification_plan.md:32); "concrete | 0.01 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04" (USER_MANUAL.md:1033); "α ≈ 0.02 at 500 Hz" (requirements.md:31)
  설명: 같은 콘크리트의 흡음 계수가 문서마다 다르고(500 Hz 0.03 대 0.02) 어느 쪽에도 출처가 없어 RT60 기댓값이 1.5배 흔들린다.
  제안: 재질 표를 한 곳에 두고 출처를 달아 시험이 그 값을 참조하게 한다.
  의존: 없음
- ID: DOC-F-42 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:77; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:81; C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:44; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:935
  인용: "HRTF angular resolution interpolation error < 3° perceived direction" (requirements.md:77); "localization error (Rayleigh model) < 5° RMS" (requirements.md:81); "CIPIC 45-subject database; spherical interpolation" (assumptions_and_constraints.md:44); "방향은 최근접 측정점, 보간 없음" (USER_MANUAL.md:935)
  설명: ±45° 밖에서 방위 간격이 10~15°인 CIPIC 격자로 지각 3°를 달성한다는 근거가 없고 '지각 방향 오차'·'Rayleigh model'의 측정 절차가 정의되지 않았다. 현행 매뉴얼은 HUTUBS 최근접점·보간 없음이라 AM-04의 DB·보간 결정이 사문이 됐다.
  제안: 측정 방법을 정의하고 AM-04·REQ-W05를 실제 HRTF 소스에 맞게 개정한다.
  의존: 없음
- ID: DOC-F-43 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:776; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:779; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:375
  인용: "`concrete` | 매우 반사적 | ~0.6–1.0 s" (USER_MANUAL.md:776); "`wood` | 중간 | ~0.3–0.6 s" (USER_MANUAL.md:779); "RT60 범위: 0.312s ~ 0.421s" (USER_MANUAL.md:375)
  설명: 부록 계수로 6×4×2.8 m의 Sabine RT60(500–1000 Hz)은 콘크리트 3.5–5.2 s, 벽돌 2.6–3.5 s, 목재 1.0–1.5 s라 표가 2–8배 작다. §4의 콘크리트 예상 출력 0.31–0.42 s는 이 표와도 어긋난다.
  제안: 부록 계수로 다시 계산해 표와 예시 출력을 교체한다.
  의존: 없음
- ID: DOC-F-44 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:788; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:789; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:142
  인용: "| 2 | 18 | 빠름" (USER_MANUAL.md:788); "| 3 | ~38 | 보통" (USER_MANUAL.md:789); "|nx|+|ny|+|nz| ≤ order" (PROJECT_SUMMARY.md:142)
  설명: 누적 Manhattan 필터로는 1/2/3/5/8차가 6/24/62/230/832개인데 표는 해당 차수만의 개수(4n²+2 = 6/18/38/102/258)에 가까운 값을 섞어 적었다.
  제안: 누적 개수로 고치고 속도 안내(차수 3→2는 62→24)를 맞춘다.
  의존: 없음
- ID: DOC-F-45 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:357; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:852; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:273
  인용: "zoom_000000_n5, 5명, 방 9.0x5.0x3.0m, 장애물 8개" (USER_MANUAL.md:357); "4 sources, 6 obstacles" (USER_MANUAL.md:852); "Zoom 4인 씬 장애물 수 (TV+테이블+의자×4) | 6 | 6" (PROJECT_SUMMARY.md:273)
  설명: 장애물 수는 인원+2(TV·테이블)라 5명이면 7, 4명이면 6인데 예상 출력은 각각 8, 7로 하나씩 많고 같은 매뉴얼의 스모크 예시와 모순된다.
  제안: 예상 출력을 실제 실행 결과로 교체한다.
  의존: 없음
- ID: DOC-F-46 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:379; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:708
  인용: "audio_files: ['receiver_conf_mic.wav']" (USER_MANUAL.md:379); "더 이상 만들지 않는다" (USER_MANUAL.md:708)
  설명: §4 예상 출력이 §7에서 폐기한다고 선언한 파일명(`receiver_*.wav`, `rir_{src}_{rec}.wav`)을 그대로 쓴다.
  제안: §4 출력을 `mixture__*.wav`, `rir__*__*.wav`로 갱신한다.
  의존: 없음
- ID: DOC-F-47 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:766; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:1025; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:935; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:49; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:302
  인용: "이동 음원·수음기, `omni`가 아닌 지향성, 바이노럴은 렌더 전에 `UnsupportedProfileError`로 거부한다" (USER_MANUAL.md:766); "`render.profile`(`static_v1`/`dynamic_v1`)" (USER_MANUAL.md:1025); "바이노럴 기본값은 합성 구형 머리" (USER_MANUAL.md:935); "| 바이노럴 | 미지원 | 오류 |" (W1_audit_remediation_design.md:49); "정상 경로에 연결하지 않는다" (W1_audit_remediation_design.md:302)
  설명: 같은 매뉴얼이 이동·지향성·바이노럴을 거부한다고도, 지원한다고도 쓴다. 개선 설계 §2 지원표와 §9도 §12의 dynamic_v1·경로별 수음기 도입 뒤 갱신되지 않았다.
  제안: §7 지원 범위와 설계 §2·§9를 프로필별 표로 다시 쓴다.
  의존: 없음
- ID: DOC-F-48 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:727; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:88; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:86
  인용: "장치 열화 전에는 `Σ reference == mixture − noise`가 성립한다" (USER_MANUAL.md:727); "감도→자체잡음→이득→클리핑→코덱" (W1_audit_remediation_design.md:88); "**기기 열화 전** 음원별 수음 파형" (W1_audit_remediation_design.md:86)
  설명: `mixture`는 감도·이득이 적용된 열화 후 신호이고 reference는 열화 전이라, gain_db·sensitivity_db가 0이 아니면 클리핑·코덱이 없어도 등식이 깨진다. 조건 '장치 열화 전'은 mixture 정의와도 모순된다.
  제안: '감도·이득이 0 dB이고 클리핑·코덱이 없을 때'로 조건을 고치거나 이득 보정식을 제시한다.
  의존: 없음
- ID: DOC-F-49 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:98; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:89
  인용: "`snr_db[s] = 10·log10( P(y_s,ref) / P(noise_ref) )`" (W1_audit_remediation_design.md:98); "자체잡음 단계에서 더한 잡음(이득 적용 후)" (W1_audit_remediation_design.md:89)
  설명: 분자 y_s는 이득·감도 적용 전, 분모 잡음은 이득 적용 후라 SNR 라벨이 gain_db(와 감도)만큼 틀린다. 예를 들어 gain 12 dB면 SNR이 12 dB 낮게 기록된다.
  제안: 두 전력을 같은 단(이득 전 또는 후)에서 계산하도록 정의를 고친다.
  의존: 없음
- ID: DOC-F-50 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:64; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:93
  인용: "`[A-Za-z0-9_.-]{1,64}`" (W1_audit_remediation_design.md:64); "ID에는 밑줄 하나만 허용되므로 파일명을 ID로 되돌릴 때 모호하지 않다" (W1_audit_remediation_design.md:93)
  설명: 선언한 정규식은 `a__b`를 허용해 '단일 밑줄' 규칙과 다르다. 단일 밑줄만 허용해도 ID 양끝 밑줄(`a_`+`b` 대 `a`+`_b` → `a___b`)이면 역변환이 모호하다.
  제안: 정규식을 `[A-Za-z0-9.-]+(_[A-Za-z0-9.-]+)*`처럼 고친다.
  의존: 없음
- ID: DOC-F-51 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:583
  인용: "estimate_sabine_rt60({"L": 6.0, "W": 4.0, "H": 2.8})" (USER_MANUAL.md:583)
  설명: 공개 예제가 재질 맵 없이 호출하지만 저장소 함수는 `material_map`이 필수 인자라 예제는 TypeError로 끝난다. Sabine 식도 재질 없이는 계산할 수 없다.
  제안: 재질 맵을 넘기는 예제로 바꾼다.
  의존: src/simulator/uf/w122_reverberation.py:457 시그니처(매니페스트 밖, 읽기 확인함)
- ID: DOC-F-52 / 축: 환각 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:873; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:678; C:/Users/user/AI_workspace/audioSeparation/design_md/WBS_Overview_3D_Audio_Separation.md:136
  인용: "의자 장애물(absorptive)을 더 추가하세요" (USER_MANUAL.md:873); "`table` | reflective | 반사 (RT60 증가)" (USER_MANUAL.md:678); "장애물 폐색을 RIR에 합친다" (WBS_Overview_3D_Audio_Separation.md:136)
  설명: 설계·UF 어디에도 장애물 acoustic_role이 RT60을 바꾸는 계산이 없어(Sabine은 방 면 재질, 장애물은 폐색만) 안내한 효과의 근거가 없다. 반사성 물체 추가가 RT60을 늘린다는 설명도 근거가 제시되지 않았다.
  제안: RT60 효과 안내를 삭제하고 '직접파 폐색에만 영향'으로 고친다.
  의존: 없음
- ID: DOC-F-53 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:192; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:440; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:409; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:652
  인용: "테이블중심 − 테이블너비/2 − 0.3 m" (USER_MANUAL.md:192); ""position": [2.0, 1.18, 0.85]" (USER_MANUAL.md:440); ""position": [2.0, 0.45, 0.85]" (USER_MANUAL.md:409); ""position": [3.0, 1.18, 1.1]" (USER_MANUAL.md:652)
  설명: 규칙대로면 예시 테이블(너비 0.9·1.1 m)의 앞줄은 Z=1.25·1.65인데 예시는 0.85·1.1이다. 예시의 음원은 의자와 같은 XZ에 놓여 규칙과 다른 배치를 'Zoom 패턴'으로 안내한다.
  제안: 예시 JSON을 생성기 출력으로 교체하거나 규칙 값을 고친다.
  의존: 없음
- ID: DOC-F-54 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:896; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:759; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:565
  인용: "V1은 화이트 노이즈를 소스 신호로 사용합니다" (USER_MANUAL.md:896); "`signal_path`, `onset_s`, `level_dbfs`" (USER_MANUAL.md:759); "# 0.42" (USER_MANUAL.md:565)
  설명: FAQ는 음성 주입이 Python 인자로만 가능하다고 하지만 같은 매뉴얼 §7은 설정 `signal_path`를 지원한다. §5-2의 carpet 예시 주석 RT60 0.42 s도 Sabine 0.16–0.19 s 및 §8의 0.15–0.3 s와 맞지 않는다.
  제안: FAQ를 signal_path 안내로 바꾸고 예시 값을 갱신한다.
  의존: 없음
- ID: DOC-F-55 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:179; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:935; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:180; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:121; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:295
  인용: "합성 HRTF 사용 (CIPIC DB 미연동)" (PROJECT_SUMMARY.md:179); "해소(보간은 미구현)" (USER_MANUAL.md:935); "동적 RIR을 1/r 임펄스 근사" (PROJECT_SUMMARY.md:180); "| 18개 | ~200개" (PROJECT_SUMMARY.md:121); "총 506개 통과" (W1_audit_remediation_design.md:295)
  설명: PROJECT_SUMMARY는 최종 수정 2026-03-23으로 표기한 채 11월 버그(BUG-06~12)는 넣고 STUB·테스트 수(~240)·로드맵은 3월 상태로 남겨 HUTUBS·dynamic_v1·506개 시험과 어긋난다.
  제안: 최종 수정일과 현황 절을 현재 상태로 갱신하거나 구버전 스냅샷으로 표시한다.
  의존: 없음
- ID: DOC-F-56 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:129; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:309
  인용: "`A0 = 0.1·직접파 진폭`" (W1_audit_remediation_design.md:129); "면별 500 Hz 반사계수 평균 `mean(sqrt(1-α))`을 곱한다" (W1_audit_remediation_design.md:309)
  설명: 꼬리 크기를 직접파 진폭에 비례시키면 거리와 거의 무관해야 할 확산장이 1/d로 변해 꼬리 기준 DRR이 거리에 둔감해지는데, 0.1의 물리·실측 근거나 대안(확산장 에너지) 비교가 없다. 이 결정은 DRR 라벨과 학습 자료 전체에 영향을 준다.
  제안: 방 흡음으로 정하는 확산장 에너지로 크기를 정하거나 0.1의 실측 근거를 기록한다.
  의존: 없음
- ID: DOC-F-57 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:232; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:458; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:508; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:733
  인용: "DER·SDR은 진단 지표로 보고하고 합격 조건에는 넣지 않는다" (W1_audit_remediation_design.md:232); "REQ-402: 원음 대비 WER 상대 −15 % 이상, DER −5.0 %p 이상" (W1_audit_remediation_design.md:458); "**판정**(설계 §6.2, 2026-11-23 승인 규칙)" (W1_audit_remediation_design.md:508); "REQ-402 DER (원음 대비 ≤ −5 %p)" (W1_audit_remediation_design.md:733)
  설명: §6.2는 DER을 합격 조건에서 제외하고 표에도 DER 행이 없는데, 이후 REQ-402 판정은 DER −5 %p를 §6.2 승인 규칙의 합격 조건으로 쓴다.
  제안: §6.2에 DER 행을 추가하고 232행을 고쳐 decision_rules와 일치시킨다.
  의존: 없음
- ID: DOC-F-58 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:230; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:663; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:485
  인용: "표본 < 20 세션이면 판정 보류" (W1_audit_remediation_design.md:230); "−5.15 %p (CI −12.07..+1.92) | **보류(유의하지 않음)**" (W1_audit_remediation_design.md:663); "REQ-305 **미달**: −1.08 %p(세션 CI −3.51~+1.59). 20세션이라 보류하지 않는다" (W1_audit_remediation_design.md:485)
  설명: §6.2의 보류 사유는 20세션 미만뿐인데 24세션인 blind4는 CI 상한>0을 '보류'로 판정했다. 점추정만 통과하고 CI가 실패한 경우의 처분이 문서에 정의되지 않았다.
  제안: '점추정 통과·CI 실패'의 판정을 §6.2에 명시하고 과거 판정 표기를 통일한다.
  의존: 없음
- ID: DOC-F-59 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:742; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:735; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:227
  인용: "이 지표는 정답 분리 신호도 원음보다 나쁘게 매긴다고 확인했으므로 수용 지표가 아니다" (W1_audit_remediation_design.md:742); "REQ-405 회귀 (WER 악화 < 0.5 %p) | −16.5 %p | 통과" (W1_audit_remediation_design.md:735); "회귀 행(REQ-405)은 개정 범위 밖이라 시간순 결합 WER을 그대로 쓴다" (W1_audit_remediation_design.md:227)
  설명: 시간순 결합 WER을 '수용 지표가 아니다'라고 결론지으면서 REQ-405 합격은 같은 지표로 판정한다. 유지 사유가 '개정 범위 밖' 외에 없다.
  제안: REQ-405도 cpWER로 개정하거나 이 지표로 회귀를 보는 것이 타당한 이유를 기록한다.
  의존: 없음
- ID: DOC-F-60 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:600; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:594; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:593
  인용: "임계값(−3.0 %p, 상대 −15 %, 20세션, CI 규칙)은 그대로 둔다" (W1_audit_remediation_design.md:600); "스트림이 하나뿐이라 한 화자의 말을 모두 놓친 것으로 세기 때문이다" (W1_audit_remediation_design.md:594); "blind2·blind3의 REQ-402 WER 미달은 상당 부분 지표 탓이다" (W1_audit_remediation_design.md:593)
  설명: 지표 교체로 원음 기준이 0.446→0.838로 커져 상대 −15%의 의미가 바뀌는데 임계값 유지의 근거가 없다(지표 교체 자체는 사전 진단 규칙이 있음). 593행은 blind에서 cpWER을 계산하지 않았고 dev에서도 v3-mix가 −14.3%로 새 기준에 못 미치므로 일반화가 과하다.
  제안: cpWER 기준 임계값을 oracle·무분리 기준선으로 다시 정당화하고 593행을 dev에 한정한다.
  의존: 없음
- ID: DOC-F-61 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:743; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:354; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:739
  인용: "사전 등록 규약대로 REQ-303·305·402를 충족으로 바꾼다" (W1_audit_remediation_design.md:743); "배열 기준은 충족, 방 B 기준은 미달" (W1_audit_remediation_design.md:354); "같은 말뭉치·같은 장비(`mc_plaza_0`)다" (W1_audit_remediation_design.md:739)
  설명: REQ-303은 방 B 이득과 미지 배열 3종 반감 두 조건인데 배열 조건은 §14의 다른 모델(합성 강건 모델)에서만 확인됐고 v4-real은 학습에 쓴 배열로만 판정했다. 서로 다른 모델의 증거를 합쳐 충족으로 바꾼 것은 과잉 일반화다.
  제안: REQ-303을 조건별로 나눠 v4-real의 배열 조건을 미측정으로 표시하거나 같은 모델로 측정한다.
  의존: REQ-303 원문은 design_md/W300000/W3_requirements.md(매니페스트 밖, 두 조건 병기를 확인함)
- ID: DOC-F-62 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:737; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:540; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:662; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:626
  인용: "같은 모델에 blind5가 더 쉬웠고, 그 점 추정만 보면 v3-mix도 blind5에서는 REQ-303의 +1.5 dB를 넘는다" (W1_audit_remediation_design.md:737); "REQ-303 **충족**" (W1_audit_remediation_design.md:540); "+0.93 dB (CI +0.49..+1.40) | **미달**" (W1_audit_remediation_design.md:662); "REQ-303 상태는 이 결과로 갱신한다(미달이면 미달)" (W1_audit_remediation_design.md:626)
  설명: REQ-303은 blind2 미달→blind3 충족→blind4 미달→blind5 통과로 '마지막 세트'가 상태를 덮어쓰는데, blind5가 더 쉬웠다는 스스로의 관찰과 반복 시험의 다중성 처리 없이 충족으로 확정했다. 세트별 사전 등록은 있으나 세트 간 통합 판정 규칙의 근거가 없다.
  제안: 상태에 세트·코퍼스 조건을 붙이고 반복 시험의 통합 판정 규칙을 정한다.
  의존: 없음
- ID: DOC-F-63 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:506; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:453; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:535; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:538
  인용: "**기준 모델**: v2 base(합성 방 하나로만 학습, 증강 없음)" (W1_audit_remediation_design.md:506); "기준은 같은 버전의 base다" (W1_audit_remediation_design.md:453); "v2 base (기준) | −0.34" (W1_audit_remediation_design.md:535); "v1 base (참고) | 0.39" (W1_audit_remediation_design.md:538)
  설명: '고정 기준 모델'이 blind2의 v1 base에서 blind3부터 v2 base로 바뀌었는데, v2 base는 dev·blind3·blind4에서 v1 base보다 약하고(−0.05/−0.34/−0.50 dB) v1 base도 같은 '방 A' 조건이라 교체 사유가 없다. 원음보다 나쁜 기준과의 차이는 REQ-303·305 이득을 키운다.
  제안: 기준 선정 규칙(예: dev 최고 base)과 교체 사유를 기록하고 v1 base 대비 판정을 병기한다.
  의존: 없음
- ID: DOC-F-64 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:237; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:381; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:422; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:402
  인용: "채택 조건은 적합에 쓰지 않은 dev 세션에서의 태스크 이득(§6.2)과 회귀 금지다" (W1_audit_remediation_design.md:237); "후보는 dev SI-SDRi 평균이 가장 높은 신경망 모델이다" (W1_audit_remediation_design.md:381); "dev는 보정 프로파일을 추정한 회의라 미지 영역이 아니다" (W1_audit_remediation_design.md:422); "같은 모델 대비 SI-SDRi 쌍 비교 95 % CI 하한 > 0" (W1_audit_remediation_design.md:402)
  설명: 보정(cal) 모델을 보정에 쓴 같은 dev 회의의 SI-SDRi로 고르고 CORAL도 SI-SDRi CI만으로 채택해, §6.3의 '적합에 쓰지 않은 세션·§6.2 태스크 이득·회귀 금지' 조건을 어긴다.
  제안: 적합/선택 dev를 나누고 채택 규칙을 §6.3과 일치시킨다.
  의존: 없음
- ID: DOC-F-65 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:192; C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:159; C:/Users/user/AI_workspace/audioSeparation/reports/impl/uf_impl_report_20260321.md:168; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:90
  인용: "**Fix STUB-02** (ISM order filtering)" (uf_impl_report_20260321.md:192); "STUB-02 | UF-W134-03 `render_dynamic_scene`" (uf_impl_report_20260321.md:159); "UF implementation modules | 23" (uf_impl_report_20260321.md:168); "**22 files** | **~46 UFs** | **44/46 완료**" (PROJECT_SUMMARY.md:90)
  설명: ISM 필터 과제는 NOTE-01인데 STUB-02로 잘못 참조했다. PROJECT_SUMMARY 표의 UF 열 합은 87인데 합계는 ~46이고 파일 수는 23 대 22로 어긋난다.
  제안: 참조 ID와 합계를 표 본문에서 다시 계산해 맞춘다.
  의존: 없음
- ID: DOC-F-66 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/design_analysis_report.md:22; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W100000_UF_Validation_Report.md:5; C:/Users/user/AI_workspace/audioSeparation/W100000/design_analysis_report.md:170; C:/Users/user/AI_workspace/audioSeparation/W100000/design_analysis_report.md:174
  인용: "**Score: 3/9 stages adequately defined**" (design_analysis_report.md:22); "총 64개의 UF(UF-W111-01 ~ UF-W154-04)" (W100000_UF_Validation_Report.md:5); "resolve 8 ambiguous terms" (design_analysis_report.md:170); "`if_decomposition.md` | MISSING | Create" (design_analysis_report.md:174)
  설명: 표에는 적정 판정 단계가 0개(PARTIAL 6, MISSING 3)인데 3/9로, UF는 80개인데 64개로, 명확화 항목은 10개인데 8개로 적혔다. 생성하겠다던 `if_decomposition.md`는 존재하지 않는다.
  제안: 수치를 정정하고 미생성 산출물의 처분을 적는다.
  의존: 없음
- ID: DOC-F-67 / 축: 억지 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/design_analysis_report.md:115; C:/Users/user/AI_workspace/audioSeparation/W100000/design_analysis_report.md:116; C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:41
  인용: "W160000. Scene validation pipeline" (design_analysis_report.md:115); "W170000. Reproducibility control" (design_analysis_report.md:116); "IF-W155: Scene Validation Pipeline  [NEW — see R-02]" (if_list.md:41)
  설명: R-02는 W160000·W170000·W180000 신설을 권고했지만 if_list는 R-02를 근거로 W155 하나만 만들고 재현성·성능 IF의 기각 사유가 없다.
  제안: 미채택 권고의 기각 사유를 if_list에 남긴다.
  의존: 없음
- ID: DOC-F-68 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:190; C:/Users/user/AI_workspace/audioSeparation/W100000/design_analysis_report.md:66; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:27
  인용: "P-05 | 샘플레이트·틱 크기 미정의" (PROJECT_SUMMARY.md:190); "P-05. No Data Flow / Pipeline Specification" (design_analysis_report.md:66); "SimulatorOrchestrator (IF-W155)" (PROJECT_SUMMARY.md:27)
  설명: 같은 ID 체계(P-04~P-08)가 두 문서에서 서로 다른 문제를 가리켜(예: HRTF는 P-06 대 P-08) 해결 여부를 추적할 수 없다. IF-W155도 요약은 오케스트레이터, if_list는 씬 검증 파이프라인이다.
  제안: design_analysis_report의 ID를 정본으로 삼아 표를 다시 맞춘다.
  의존: 없음
- ID: DOC-F-69 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:111; C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:233
  인용: "KS-test p > 0.05" (requirements.md:111); "~50±10 segments zeroed (Bernoulli p=0.1)" (requirements.md:233)
  설명: 시드가 고정되지 않으면 올바른 구현도 KS 검정에서 5%, 이항분포 ±10(1.49σ)에서 약 12–14% 확률로 실패한다.
  제안: 시드를 고정하거나 유의수준을 낮추고 반복 시험 규칙을 둔다.
  의존: 없음
- ID: DOC-F-70 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:32; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:157
  인용: "32-bit float PCM WAV, channel-major" (assumptions_and_constraints.md:32); "float 바이트를 PCM int32로 표시해 값이 바뀌었다" (W1_audit_remediation_design.md:157)
  설명: IEEE float WAV는 PCM 형식이 아니고 WAV는 프레임 인터리브라 'PCM'·'channel-major' 모두 저장 형식과 맞지 않는다(PCM 태그 오기는 실제 결함의 원인이었다).
  제안: 'IEEE float32, 파일은 인터리브/메모리 [C,T]'로 고친다.
  의존: 없음
- ID: DOC-F-71 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/verification_plan.md:40; C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:253; C:/Users/user/AI_workspace/audioSeparation/PROJECT_SUMMARY.md:263
  인용: "delay=1/343 s, samples=46" (verification_plan.md:40); "delay_samples = round(delay_s × Fs)" (uf.md:253); "47 samples | 47 samples" (PROJECT_SUMMARY.md:263)
  설명: 16000/343=46.65이고 UF 정의는 반올림이므로 기댓값은 47이다. ±1 허용으로 통과하지만 46을 정답으로 적으면 절삭 구현을 잡지 못한다.
  제안: 기댓값을 47로 고치고 반올림을 검증한다.
  의존: 없음
- ID: DOC-F-72 / 축: 환각 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/clarification_log.md:39
  인용: "minimum 5° elevation, 5° azimuth spacing in dense region" (clarification_log.md:39)
  설명: CIPIC의 고도 간격은 360/64=5.625°이고 5°는 방위 ±45° 구간에만 해당한다(검증: https://www.ece.ucdavis.edu/cipic/wp-content/uploads/sites/12/2015/04/cipic_WASSAP_2001_143.pdf, https://arxiv.org/pdf/1005.5137).
  제안: 고도 간격을 5.625°로 고친다.
  의존: 없음
- ID: DOC-F-73 / 축: 환각 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:143; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:904
  인용: "ISM Order를 2로 낮추면 속도 3배 향상" (USER_MANUAL.md:143); "44100은 3배 느림" (USER_MANUAL.md:904)
  설명: 배율의 측정 근거가 문서 어디에도 없고, 잔향 꼬리·컨볼루션·저장 비용은 차수와 무관하므로 전체 시간 3배는 뒷받침되지 않는다.
  제안: 실측 벤치 값으로 바꾸거나 수치를 삭제한다.
  의존: 없음
- ID: DOC-F-74 / 축: 환각 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:935; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:369
  인용: "HUTUBS 96명" (USER_MANUAL.md:935); "HUTUBS SOFA (측정 96명)" (W1_audit_remediation_design.md:369)
  설명: HUTUBS는 96세트이며 1·96번은 FABIAN 더미 헤드의 반복 측정, 22·88번은 같은 사람의 반복 측정이라 96명이 아니다(검증: https://core.ac.uk/download/199376956.pdf 등 HUTUBS 문서의 웹 검색 결과, DOI 14279/depositonce-8487). 피험자 무작위 선택에 중복이 섞인다.
  제안: '96세트(중복·더미 포함)'로 고치고 중복 쌍을 한 그룹으로 묶는다.
  의존: 없음
- ID: DOC-F-75 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/README.md:1; C:/Users/user/AI_workspace/audioSeparation/README.md:18; C:/Users/user/AI_workspace/audioSeparation/README.md:26
  인용: "# 프로젝트 시작 팩" (README.md:1); "scripts/setup_shared_skills.py" (README.md:18); "scripts/build_project_template.py" (README.md:26)
  설명: 저장소 README가 이 프로젝트 설명이 아니라 시작 팩 템플릿이며, 안내하는 두 스크립트는 이 저장소에 없다(라이브러리 루트 기준 문구).
  제안: 프로젝트 README로 교체하거나 실행 위치가 다른 저장소임을 첫 줄에 적는다.
  의존: 없음
- ID: DOC-F-76 / 축: 억지 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:270; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:879
  인용: "시험 배치는 수음기를 벽면(z = W = 4.0) 위에 두고 대칭이다" (W1_audit_remediation_design.md:270); "`0 < Z < W`" (USER_MANUAL.md:879)
  설명: 입력 계약을 벗어난 경계 좌표를 쓰는 시험을 유효 좌표로 고치지 않고 판정을 '최대 피크'에서 '첫 도달'로 완화했다. 근거는 기록됐으나 배치를 고치는 대안 비교가 없다.
  제안: 수음기를 방 안쪽으로 옮긴 배치에서 원래의 피크 판정도 유지한다.
  의존: 없음
- ID: DOC-F-77 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:154; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:714
  인용: "기존 `<root>/<scene_id>`를 `.trash`로 옮기고 스테이징 디렉터리를 최종 이름으로 바꾼 뒤" (W1_audit_remediation_design.md:154); "QC 통과 후 원자적으로 확정" (USER_MANUAL.md:714)
  설명: 두 번의 이름 변경 사이에 중단되면 최종 폴더가 없는 상태가 남아 원자적이지 않고, 그 상태의 복구 규칙이 문서에 없다.
  제안: 중단 시 .trash 복구 절차를 정의하거나 '원자적' 표현을 고친다.
  의존: 없음
- ID: DOC-F-78 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:546; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:622
  인용: "dev 1위(v3-mix)와 blind3 1위(SI-SDRi 기준 v3-mix, WER 기준 v3-real)가 일치한다" (W1_audit_remediation_design.md:546); "순서 가정이 틀려도 ch0–ch1 간격은 4.25 cm 또는 8.5 cm다" (W1_audit_remediation_design.md:622)
  설명: WER 기준 1위는 v3-real이므로 '일치한다'는 SI-SDRi에만 참이다. 반지름 4.25 cm 6등분 원에서는 ch0–ch1이 7.36 cm(√3·r)일 수도 있어 간격 열거가 틀렸다.
  제안: SI-SDRi 한정으로 고치고 7.36 cm를 추가한다.
  의존: 없음
- ID: DOC-F-79 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:227; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:229; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:272; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:280; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:299
  인용: "2026-11-24 개정(제품 책임자 승인)" (W1_audit_remediation_design.md:227); "| 주요 조건별 회귀 | 고정 기준 모델 |" (W1_audit_remediation_design.md:229); "| `test_len_prepopulated` (재질 DB) |" (W1_audit_remediation_design.md:272); "## 10. 구현 현황 (2026-11-21)" (W1_audit_remediation_design.md:280); "## 9. 남는 위험과 확인 필요" (W1_audit_remediation_design.md:299)
  설명: 표 중간의 문단·빈 줄이 표를 끊어 합격 규칙 두 행(회귀·불확실성)과 시험 변경 한 행이 헤더 없는 조각이 됐고, 절 순서가 8→10→9→11이다.
  제안: 개정 문단을 표 밖으로 옮기고 절 순서를 바로잡는다.
  의존: 없음
- ID: DOC-F-80 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/WBS_Overview_3D_Audio_Separation.md:104; C:/Users/user/AI_workspace/audioSeparation/design_md/WBS_Overview_3D_Audio_Separation.md:111; C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:946
  인용: "현재 실행 코드는 W100000의 공간 음향 시뮬레이션에 집중되어 있다" (WBS_Overview_3D_Audio_Separation.md:104); "평가 파이프라인은 설계 단계다" (WBS_Overview_3D_Audio_Separation.md:111); "## 12. 데이터셋·학습·평가 파이프라인 (W2–W4)" (USER_MANUAL.md:946)
  설명: WBS §7의 '현재 상태'는 2026-11-20 기준(씬 실행 중단, W2–W4 설계 단계)으로 남아 매뉴얼 §12의 현황과 반대다.
  제안: §7을 기준일 스냅샷으로 표시하거나 현재 상태로 갱신한다.
  의존: 없음
- ID: DOC-F-81 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_stage_diagnosis.md:12; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_stage_diagnosis.md:11; C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W100000_UF_Validation_Report.md:26
  인용: "Created `assumptions_and_constraints.md`" (W1_stage_diagnosis.md:12); "No explicit `clarification_log.md` exists" (W1_stage_diagnosis.md:11); "Parent IF: IC-W1-02" (W100000_UF_Validation_Report.md:26)
  설명: design_md의 실제 파일은 `W1_assumptions_and_constraints.md`·`W1_requirements.md`이고 clarification_log.md는 W100000/에 존재한다. 검증 보고서의 '올바른 예시'도 Parent를 IF가 아닌 IC로 두어 3단 계층(IC→IF→UF) 정의와 어긋난다.
  제안: 파일명과 존재 여부를 고치고 예시 Parent를 IF-W124로 바꾼다.
  의존: 없음
### UNVERIFIABLE
- ID: DOC-U-01 / 위치: C:/Users/user/AI_workspace/audioSeparation/USER_MANUAL.md:950-1014 / 확인에 필요한 정보: §12의 CLI 인자·스테이지 이름(예: train_v4 `--variant nsf`)의 유효성 — scripts/의 argparse 정의(매니페스트 밖)
- ID: DOC-U-02 / 위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:311 / 확인에 필요한 정보: "8 워커 정상 상태 1,578 RIR/s", "시간당 약 13,000 씬" — reports/perf/ 원자료(하드웨어·조건·행)
- ID: DOC-U-03 / 위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:347 / 확인에 필요한 정보: "SI-SDRi 평균 **8.28 dB**" 등 §14–§19 실험 수치 — reports/experiments/ 원자료(문서 내부 산술은 대체로 일치)
- ID: DOC-U-04 / 위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:295 / 확인에 필요한 정보: "총 506개 통과" — 해당 시점의 시험 실행 로그
- ID: DOC-U-05 / 위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:293 / 확인에 필요한 정보: "2026-11-23 제품 책임자 승인" — 승인 기록 원본
- ID: DOC-U-06 / 위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W100000/W1_audit_remediation_design.md:622 / 확인에 필요한 정보: NOTSOFAR-1 `mc_plaza_0`의 반지름·채널 순서 — 논문(https://arxiv.org/html/2401.08887v1)과 공식 README(https://github.com/microsoft/NOTSOFAR1-Challenge)에 값이 없음을 확인했으나 베이스라인 코드·devices.json은 미열람
- ID: DOC-U-07 / 위치: C:/Users/user/AI_workspace/audioSeparation/design_md/WBS_Overview_3D_Audio_Separation.md:170 / 확인에 필요한 정보: REQ-401/402 목표값과 원 요구의 일치 — W4_requirements.md(매니페스트 밖)
- ID: DOC-U-08 / 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:19 / 확인에 필요한 정보: "Standard ISO 354 measurement bands" — ISO 354 §5 본문(옥타브/1/3 옥타브) 열람 불가
### 감사 커버리지
- 읽은 파일(20/20, 전문): PROJECT_SUMMARY.md; README.md; USER_MANUAL.md; W100000/ 9개(W100000_Spatial_Simulator_Design, assumptions_and_constraints, clarification_log, design_analysis_report, if_list, requirements, uf, uf_if_coverage_review, verification_plan); design_md/W100000/ 6개(W100000_Spatial_Simulator_Design[W100000/ 사본과 바이트 동일], W100000_UF_Validation_Report, W1_assumptions_and_constraints, W1_audit_remediation_design, W1_requirements, W1_stage_diagnosis); design_md/WBS_Overview_3D_Audio_Separation.md; reports/impl/uf_impl_report_20260321.md
- 매니페스트 밖에서 참조 실재 확인용으로만 본 자료: 문서가 인용한 파일·시험 이름의 존재 여부, src/simulator/uf/w122_reverberation.py(함수 시그니처), w121_direct_path.py(계수 검색), src/simulator/scenarios/zoom_meeting.py(좌석 상수), tests/unit/test_w122_reverberation.py(검색), app.py(Workers 검색), pyproject.toml, configs/decision_rules.yaml, design_md/W300000/W3_requirements.md(REQ 문구), reports/experiments/blind4·blind5 result.json(최상위 키). 설계↔코드 대조(Mode A-2)는 수행하지 않았다.
- 웹 검증: CIPIC 격자, ISO 9613-2 표 2(4 kHz), NOTSOFAR-1(배열 기술·화자 35명 일치), HUTUBS 피험자, DEMAND 라이선스(CC BY-SA 3.0 일치, https://zenodo.org/records/1227121)
- 못 읽은 파일과 사유: 없음(매니페스트 기준)
