### 발견

- ID: EXP-F-01 / 축: 오류 / 심각도: WARN
  위치: scripts/release_gate.py:37 (관련 :26-38, :48) / 인용: "out.setdefault(row["scene_id"], {})[role] = metrics" / 설명: 게이트 CLI가 세션이 아니라 장면(scene_id)을 세션으로 세므로 `min_sessions: 20`과 "세션 쌍 부트스트랩"(설계 §6.2)이 장면 수로 충족되고, 실제 산출물 reports/gate/gate.json:28도 24장면을 "n_sessions": 24로 적었다. `--conditions`도 "{session_id: condition}"으로 문서화됐지만 scene_id로 조회되어 session_id 키를 주면 모든 행이 조용히 "all"로 합쳐진다.
  제안: scene_id를 세션으로 묶어 평균한 뒤(`blind4_verdict`와 동일하게) `decide`에 넘기고, 조건 파일도 세션 키로 조회하며 미매칭을 오류로 처리한다.
  의존: 없음

- ID: EXP-F-02 / 축: 오류 / 심각도: WARN
  위치: scripts/release_gate.py:10 (관련 :6, :42-50) / 인용: "Blind-test sessions may be evaluated only for a frozen candidate: pass --blind-checkpoint with the checkpoint sha256 recorded at freeze time." / 설명: 선언된 `--blind-checkpoint` 옵션은 argparse에 없고 동결 후보 검사 자체가 구현되어 있지 않다(실행 확인: "unrecognized arguments: --blind-checkpoint abc"). 더구나 argparse 오류의 종료 코드 2가 문서화된 "2 inconclusive"와 겹쳐 사용법 오류와 판정 보류를 구분할 수 없다.
  제안: 옵션과 BlindTestGuard 검사를 구현하거나 선언을 지우고, 보류 종료 코드를 2 외의 값으로 바꾼다.
  의존: 없음

- ID: EXP-F-03 / 축: 오류 / 심각도: WARN
  위치: src/evaluation/gate.py:55-64 (관련 :68-70) / 인용: "out.update(change=None, verdict="pass" if ok else "fail", reason=f"zero reference ({zr})")" / 설명: 기준 평균이 0이면 `min_sessions` 검사 전에 반환하므로 세션 1개로도 pass가 나온다(실행 확인: 1세션, cpwer=der=0이면 세 비교 규칙과 전체 판정이 모두 "pass"). 설계 §6.2의 "표본 < 20 세션이면 판정 보류"(design_md/W100000/W1_audit_remediation_design.md:230)가 우회된다.
  제안: `min_sessions` 검사를 zero_reference 분기보다 먼저 수행한다.
  의존: 없음

- ID: EXP-F-04 / 축: 오류 / 심각도: WARN
  위치: src/evaluation/gate.py:93-97 / 인용: "failed = deg >= thr" / 설명: 회귀 규칙은 NaN 비교가 False라 통과로 처리된다. `metrics.wer`가 빈 참조에 inf를 반환하므로 후보·기준이 모두 inf인 조건은 degradation=nan인데 verdict="pass"가 됨을 실행으로 확인했고, 세션 수 하한도 없어 조건당 1세션도 pass한다.
  제안: 비유한 값은 inconclusive/fail로 처리하고 회귀 규칙에도 조건별 최소 세션 수를 정의한다.
  의존: 없음

- ID: EXP-F-05 / 축: 오류 / 심각도: WARN
  위치: scripts/run_real_data_experiments.py:787 / 인용: "gate = decide(rules, per, "candidate")" / 설명: REQ-405 회귀는 "어떤 조건도 WER 절대 +0.5 %p 이상 악화 금지"(설계:229)인데 조건 매핑을 넘기지 않아 blind4·blind5 모두 "condition": "all" 한 행으로만 판정됐다(blind4 result.json:133, blind5 result.json:125). blind4 comparison.json을 등록부의 방별로 재계산하면 ROOM_10035(1세션)가 +36.0 %p 악화라 방을 조건으로 쓰면 설계:667의 "REQ-405 … 통과"가 fail로 바뀐다(blind5는 4개 방 모두 개선).
  제안: 조건(방·SNR·장치)의 정의를 규칙 파일에 고정하고 blind 판정에서 조건별 회귀를 계산·기록한다.
  의존: 없음

- ID: EXP-F-06 / 축: 오류 / 심각도: WARN
  위치: reports/gate/gate.md:1 (관련 :3, :7-9, configs/traceability.yaml:68) / 인용: "Rules status `proposed`: thresholds are not approved; verdict is advisory." / 설명: REQ-405의 유일한 증거인 gate.md는 승인 전 규칙·구 지표(wer)·WER 세션 0개·INCONCLUSIVE 결과인데 추적표는 상태 주석 없이 verified로 집계한다. 현행 규칙(approved, cpwer)과 내용이 어긋난 낡은 산출물이다.
  제안: 현행 규칙으로 게이트를 다시 실행해 증거를 교체하거나 REQ-405 상태에 증거의 한계를 적는다.
  의존: 없음

- ID: EXP-F-07 / 축: 오류 / 심각도: WARN
  위치: scripts/trace_check.py:66-67 (관련 reports/traceability.md:40) / 인용: "else: state = "verified"" / 설명: 상태가 비었거나 알 수 없는 문자열(예: 접두어 오타)이어도 시험 함수 이름과 증거 파일의 존재만으로 "verified"가 되며 시험 실행·수용 기준 대조는 하지 않는다. 그 결과 "verified 32 … acceptance not met 0"과 진척 보고의 "수용 기준 100 % 검증 32/32"가 수용 기준 충족을 뜻하지 않는다(EXP-F-06, F-08~F-13 사례).
  제안: 허용 상태 목록 외 값을 오류로 처리하고, 파일 존재 확인은 "mapped", 수용 판정은 별도 열로 구분한다.
  의존: 없음

- ID: EXP-F-08 / 축: 오류 / 심각도: WARN
  위치: configs/traceability.yaml:46 (관련 design_md/W300000/W3_requirements.md:52) / 인용: "met: judged on the pre-registered new-site blind5 test" / 설명: REQ-303 수용 기준의 둘째 절("3종 이상의 마이크 배열 환경 모두에서 성능 하락폭이 기준 모델 대비 절반 이하")은 v4-real로 측정된 적이 없다. 증거로 연결된 실음성 heldout_arrays.json을 같은 `halved` 정의로 재계산하면 v1 robust·v1 cal·v2 robust·v2 cal 모두 linear3_4cm와 square4_8cm에서 미충족(예: v1 robust square4 하락 0.376 vs 기준 0.193 dB)인데 상태 주석에 없다.
  제안: v4-real의 미지 배열 3종 결과를 추가하거나 REQ-303 상태를 SI-SDRi 절만 충족으로 한정한다.
  의존: 없음

- ID: EXP-F-09 / 축: 억지 / 심각도: WARN
  위치: scripts/run_robustness_experiment.py:136-137 (관련 design_md/W100000/W1_audit_remediation_design.md:354) / 인용: "return bool(dr <= 0.5 * db) if db > 0 else bool(dr <= 0)" / 설명: 기준 모델 하락이 음수(미지 배열에서 오히려 개선)여도 robust 하락이 0 이하면 "halved: true"로 센다. summary_v2의 linear3·square4와 summary_v3의 circular3가 이 경로이고 v1(false) 뒤 대조군을 바꿔 "배열 기준은 충족"으로 결론냈는데, 줄일 하락이 없는 조건은 하락 반감을 입증하지 않는다.
  제안: 기준 하락이 0 이하이면 판정 불가로 기록하고 하락폭의 기준 참조를 요구사항에 명시한다.
  의존: 없음

- ID: EXP-F-10 / 축: 오류 / 심각도: WARN
  위치: reports/experiments/req305/attribution.md:18 (관련 scripts/req305_attribution.py:107, configs/traceability.yaml:55, design:737) / 인용: "혼합 자료(합성+실측 커리큘럼) 요인은 실측 학습 실행이 없어 측정하지 않았다." / 설명: 이후 v3-mix·v3-real·v4 실측 학습이 있었는데 요인표는 v1/v2의 cal−base만 다루며, REQ-305 수용 기준의 "Factor attribution 테이블이 모든 요인 별 영향을 … 도출"은 통과 모델 v4-real에 대해 수행되지 않았다. 설계:737도 "이 차이의 원인 … 은 나누어 시험하지 않았고"라고 적는데 추적표는 REQ-305를 단서 없이 met으로 둔다.
  제안: v3/v4 요인(NOTSOFAR, AMI, 합성, 증강)의 기여표를 만들거나 REQ-305의 요인 귀속 절을 미충족으로 표시한다.
  의존: 없음

- ID: EXP-F-11 / 축: 오류 / 심각도: WARN
  위치: scripts/req305_attribution.py:63-64 (관련 reports/experiments/req305/attribution.md:8) / 인용: "diffs = [100.0 * (wer[(i, a)] - wer[(i, b)]) for i in scenes]" / 설명: "설계 §6.2"를 합격 조건으로 인용하지만 §6.2는 세션별 차이의 부트스트랩을 요구하는데 장면 단위 부트스트랩을 쓴다. AMI dev v1의 "충족"은 장면 CI 상한 −2.2 %p에 의존하며 같은 행을 세션 단위로 재계산하면 CI −25.9~+0.4 %p로 조건을 벗어난다.
  제안: `session_paired`로 세션 단위 CI를 계산해 표와 판정을 다시 만든다.
  의존: 없음

- ID: EXP-F-12 / 축: 오류 / 심각도: WARN
  위치: scripts/run_domain_gap_experiment.py:192 (관련 reports/experiments/ablation_v1/ablation.json:38-39, design_md/W400000/W4_requirements.md:64-66) / 인용: "att = attribution({k: {m: v[m] for m in ("si_sdri_db", "der") if m in v} for k, v in abl_runs.items()})" / 설명: REQ-404는 4종 요인 제거와 SI-SDR·WER 영향을 요구하지만 요인 2개·SI-SDRi·DER만 산출했고, WER을 입력에서 제외한 채 "factors_missing_metrics": []로 누락 없음을 보고한다. 로드맵:99가 완료로 적은 "지표 간 상관"도 "delta_correlation": {}로 비어 있으나 REQ-404는 상태 없이 verified다.
  제안: 필수 지표 목록을 명시해 누락을 보고하게 하고 4요인·WER·상관을 채우거나 REQ-404 상태를 미충족으로 바꾼다.
  의존: 없음

- ID: EXP-F-13 / 축: 오류 / 심각도: WARN
  위치: configs/traceability.yaml:47-50 (관련 design_md/W300000/W3_requirements.md:64-67, design:435) / 인용: "title: Domain adaptation integration" / 설명: REQ-304 수용 기준(합성·실측 각 1,000시간, 적대적 학습 50 에폭, BCE 0.69 횡보)은 실행되지 않았고 CORAL로 대체되었는데 상태 주석 없이 verified다. 증거도 domain_gap_v1은 "adopted": "M0_baseline", real_v1은 세 모델 모두 미채택이며 설계:435는 real_v2 채택조차 "새 회의로 재확인 필요"로 적는다.
  제안: 수용 기준 변경을 승인 기록으로 남기거나 REQ-304 상태를 미충족/보류로 기재한다.
  의존: 없음

- ID: EXP-F-14 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:232 (관련 configs/decision_rules.yaml:26-31, :45) / 인용: "DER·SDR은 진단 지표로 보고하고 합격 조건에는 넣지 않는다." / 설명: 승인된 decision_rules는 `der_vs_unprocessed`(−5.0 %p)를 합격 규칙으로 쓰고, SI-SDRi를 diagnostic_only로 두면서 REQ-303은 규칙 파일 밖 상수(run_real_data_experiments.py:433, CI·최소 세션 없음)로 pass/fail을 낸다. 설계와 규칙이 어느 지표가 합격 조건인지 서로 모순된다.
  제안: §6.2 문장을 개정하고 REQ-303 규칙(지표, CI, 최소 세션)을 decision_rules.yaml에 옮긴다.
  의존: 없음

- ID: EXP-F-15 / 축: 억지 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:488 (관련 configs/decision_rules.yaml:26-31) / 인용: "DER이 좋아지는 것은 스트림이 둘로 나뉘어 화자 구간이 잡히기 때문이다." / 설명: 설계가 인정하듯 DER 조건은 분리가 안 되는 시스템도 통과시킨다(v2-base는 blind3에서 SI-SDRi −0.34 dB인데 원음 대비 DER −19.2 %p, v1-cal은 blind2에서 −0.11 dB인데 −26.2 %p). 동일 사본 두 개인 원음을 스트림 에너지 기반 분할기로 평가한 기준이라 −5 %p 임계값은 변별력이 없는데 REQ-402 근거로 쓰인다.
  제안: 원음에도 작동하는 독립 화자 분할 백엔드를 기준으로 쓰거나 DER 규칙의 한계를 판정에 명시한다.
  의존: 없음

- ID: EXP-F-16 / 축: 억지 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:571 (관련 :594, :600) / 인용: "이 경우 지표가 REQ-402 판정에 맞지 않는다고 결론짓고, cpWER로 바꾸는 안을 제품 책임자에게 낸다." / 설명: 문제는 참조를 "A문장+B문장"으로 잇고 가설은 시간순으로 잇는 불일치인데, 시간순 참조·ORC형 WER 등 화자 귀속을 벌하지 않는 대안을 비교하지 않고 cpWER 하나만 규칙에 고정했다. cpWER에서는 원음이 스트림 하나라는 이유로 0.84까지 높아져(:594) "분리 전 대비 상대 15 %"의 기준선이 구조적으로 나빠진다.
  제안: 화자 귀속 오류와 인식 오류를 분리한 대안 지표로 같은 dev 진단을 수행해 선택 근거를 기록한다.
  의존: 없음

- ID: EXP-F-17 / 축: 억지 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:593 (관련 :742, reports/progress/261124_asr_metric_progress.md:34) / 인용: "blind2·blind3의 REQ-402 WER 미달은 상당 부분 지표 탓이다." / 설명: 진단 자료는 AMI dev 160장면·4세션뿐이고 oracle의 지표 불이익은 +3.8 %p인데 v3-mix는 원음보다 +25.3 %p 나빠 대부분은 분리기 몫이며, blind2·3은 계산조차 하지 않았다. blind5에서도 v4-real의 시간순 WER은 0.410→0.655(+24.6 %p)라 "oracle도 나쁘다"는 단서로는 설명되지 않는 ASR 악화가 남는데 REQ-402 종합은 통과로만 제시된다.
  제안: oracle 대비 잔여 악화량을 함께 적고 "상당 부분 지표 탓", "어떤 분리기도 … 통과할 수 없다" 문장을 dev 범위로 한정한다.
  의존: 없음

- ID: EXP-F-18 / 축: 오류 / 심각도: WARN
  위치: design_md/W400000/W4_requirements.md:36 (관련 design_md/W300000/W3_requirements.md:82) / 인용: "WER 상대 감소율(Relative WER reduction)이 15% 이상이어야 하며, DER은 절대 수치 5.0%p 이상 감소해야 한다" / 설명: 승인 개정(cpWER)은 설계 §6.2와 decision_rules에만 반영되고 요구사항 원문 REQ-305·REQ-402는 여전히 WER이라, 원문대로면 blind5는 원음 대비 WER이 약 60 % 악화해 미달이다. 어느 문서가 수용 기준의 정본인지 문서 간에 어긋난다.
  제안: W3/W4 요구사항 본문에 개정 지표와 승인 기록을 반영한다.
  의존: 없음

- ID: EXP-F-19 / 축: 억지 / 심각도: WARN
  위치: design_md/W400000/W4_requirements.md:34 (관련 src/datatools/ami.py:209, configs/traceability.yaml:65) / 인용: "given "Real-world benchmark suite (SNR 5dB, 30% 혼합발화 환경)"" / 설명: blind5 장면은 SNR을 지정·측정하지 않았고 중첩은 짧은 클립의 20~60 % 균등분포(`overlap: Tuple[float, float] = (0.2, 0.6)`)라 수용 조건의 given과 다르다. 이 차이를 추적표·설계 §19 어디에도 적지 않고 REQ-402를 met으로 판정했다.
  제안: SNR·중첩률을 장면별로 측정해 조건에 맞는 부분집합으로 판정하거나 조건 변경을 승인 기록으로 남긴다.
  의존: 없음

- ID: EXP-F-20 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:213 (관련 src/datatools/ami.py:98, src/datatools/notsofar.py:98, reports/experiments/real_v1/ami_build.json:25-28) / 인용: "비지도/혼합 일관성 손실만 허용, SI-SDRi 보고 제외" / 설명: 승인 규칙은 근접 참조 파형이 없는 세션의 SI-SDRi 보고와 지도 손실을 금지하는데, 등록부의 모든 실측 세션은 has_ref_wave=false(유효 분모 "n_with_labels": 0)이면서 SI-SDRi로 REQ-303을 판정하고 SI-SDR로 v3/v4를 학습했다. 중첩 합성 참조를 규칙의 예외로 승인한 기록이 없다.
  제안: 중첩 합성 참조를 별도 정답 유형으로 등록부와 §6.1에 정의·승인한다.
  의존: 없음

- ID: EXP-F-21 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:213 (관련 configs/real_sessions_blind5_notsofar.csv:2) / 인용: "세션 20개, 검수 10%" / 설명: 승인된 최소 수량은 주석 검수 10 %인데 다섯 등록부의 모든 행이 annotation_qc_sample=false로 검수 세션이 0개다. 검수 없이 정식 판정을 냈고 이 미충족이 한계로도 기록되지 않았다.
  제안: 세션의 10 %를 검수해 등록부에 표시하거나 조건 면제를 승인 기록으로 남긴다.
  의존: 없음

- ID: EXP-F-22 / 축: 오류 / 심각도: WARN
  위치: src/datatools/notsofar.py:94-95 (동일: src/datatools/ami.py:94-95) / 인용: "# consent: NOTSOFAR participants consented to public release (corpus licence); not re-verified here" / 설명: 확인하지 않았다고 적으면서 `consent_verified`를 True로 하드코딩하므로, `validate_rows`의 "split assigned but consent_verified is false" 차단이 모든 실측 행에서 무력하다. 라이선스 근거라는 판단은 설계:375에 있으나 열의 의미(verified)와 모순된다.
  제안: 값을 근거 유형(license/verified/none)으로 구분하고 검증 규칙을 그에 맞춘다.
  의존: 없음

- ID: EXP-F-23 / 축: 오류 / 심각도: WARN
  위치: scripts/run_real_data_experiments.py:355-356 (동일 구조: :524-525, :819-821, :1045-1046, :1100-1101) / 인용: "guard.freeze(sha)" / 설명: BlindTestGuard는 메모리 객체라 매 실행에서 방금 계산한 해시로 freeze와 open을 연달아 호출해 항상 통과하고 실질 보호는 삭제 가능한 access_log.json 존재 검사뿐이다. v1 `stage_ami_eval`에는 그 검사조차 없어 `ami_eval --tag v1` 재실행 시 은퇴한 blind_test가 다시 열리고 ami_eval.json의 접근 기록이 덮어써진다(선언 "다시 열지 않는다"의 미구현).
  제안: 동결 해시·열람 기록을 영속 저장소에 두고 가드가 이를 읽어 재개방을 거부하게 한다.
  의존: 없음

- ID: EXP-F-24 / 축: 오류 / 심각도: WARN
  위치: scripts/run_real_data_experiments.py:1167 (관련 :643, :692, :728, :1171) / 인용: "ap.add_argument("--tag", choices=tuple(TAGS), default="v1")" / 설명: v3 단계(train_v3, ami_v3_dev, asr_diag_dev, ami_train_build)는 출력 폴더를 전역 OUT(=real_<tag>)에 쓰면서 태그를 검사하지 않아, 기본값으로 실행하면 real_v1/agc.json과 real_v1/ami_eval.json·eval_ami_dev 증거를 덮어쓴다. real_v1/agc.json은 이후 v1 모델 평가 AGC 값이므로 결과까지 바뀐다.
  제안: v3/v4 단계는 출력 경로를 고정하거나 태그 불일치 시 중단한다.
  의존: 없음

- ID: EXP-F-25 / 축: 오류 / 심각도: WARN
  위치: src/datatools/ami.py:235-238 (관련 reports/experiments/blind4_notsofar/build.json:60-103, design:621) / 인용: "key = (wa["t0"], wb["t0"])" / 설명: 순서쌍으로 중복을 검사해 같은 두 구간의 (A,B)와 (B,A)가 별개 장면이 되므로 "장면 10개 이상" 기준이 고유 쌍 5개로도 충족되고, 소규모 회의의 장면 수가 2·4·6·8·10·12·18처럼 짝수로 나오는 것과 부합한다. 계수된 세션 중 장면 10~18개인 것이 blind4 24개 중 10개, blind5 26개 중 5개라 고유 쌍 10개를 요구하면 blind4는 20세션 하한을 밑돌 수 있다.
  제안: 무순서 쌍으로 중복을 제거하고 세션 자격을 고유 쌍 수로 다시 센다.
  의존: 세션별 정확한 고유 쌍 수는 data/external/work 색인(매니페스트 밖)

- ID: EXP-F-26 / 축: 억지 / 심각도: WARN
  위치: configs/traceability.yaml:46 (관련 configs/decision_rules.yaml:39-43) / 인용: "26 sessions in 4 rooms (ROOM_10027/31/36/38)" / 설명: 세션 부트스트랩은 26세션을 독립으로 보지만 등록부상 (방, 참가자 집합) 조합은 4개(11·7·5·3세션)뿐이고 화자도 12명이라 실효 표본은 4군집이며 blind4도 방 5개·화자 6명이다. 군집 평균으로 재계산해도 blind5 부호는 유지되나 CI가 넓어져(예: v4-real − 원음 cpWER −24.4~−14.7 → −27.2~−10.3 %p) 20세션 규칙의 불확실성 근거가 과신된다.
  제안: 방·화자 군집 부트스트랩을 규칙에 추가하고 최소 군집 수를 정의한다.
  의존: 없음

- ID: EXP-F-27 / 축: 억지 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:725 (관련 :635, configs/traceability.yaml:65) / 인용: "52회의 중 장면 10개 이상인 26세션" / 설명: 사전 등록 회의의 절반(blind4 26/50, blind5 26/52)이 "0.5 s 안에 다른 사람 발화 없음" 구간 부족으로 제외되어, 발화가 빽빽한 회의가 체계적으로 빠지고 남은 것도 깨끗한 단독 구간의 인공 중첩이다. 실제 중첩 회의로의 일반화를 시험하지 않았는데 추적표는 이 선택 편향을 한계로 적지 않고 "new-site" 정식 판정으로 일반화한다.
  제안: 제외 회의의 특성(중첩률)을 보고하고 자연 중첩 구간의 WER/DER 평가를 추가하거나 주장 범위를 한정한다.
  의존: 없음

- ID: EXP-F-28 / 축: 억지 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:506 (관련 :453, :703, scripts/run_real_data_experiments.py:594) / 인용: "기준 모델: v2 base(합성 방 하나로만 학습, 증강 없음)." / 설명: blind2까지는 같은 버전 base(v1-base)가 기준이었는데 blind2에서 더 약했던 v2-base(−0.23 vs +0.26 dB)로 바꾸면서 선택 이유를 적지 않았다. 기준은 blind3·4에서도 v1-base보다 약하고(−0.34 vs +0.39 dB, blind4 cpWER 0.929 vs 0.877) blind5에서는 v1-base가 참고에서도 빠져 −3.0 %p/+1.5 dB 여유가 부풀려진다.
  제안: 고정 기준의 선정 근거를 기록하고 blind 평가에 가장 강한 기존 기준을 포함한다.
  의존: 없음

- ID: EXP-F-29 / 축: 오류 / 심각도: WARN
  위치: configs/decision_rules.yaml:6 (관련 :11, reports/gate/gate.json:5, reports/experiments/blind5_notsofar/result.json:73) / 인용: "version: 1" / 설명: 상태(proposed→approved)와 지표(wer→cpwer)가 바뀌었는데 버전이 1 그대로라, gate.json(구 지표)과 blind4·5 result.json(신 지표)이 같은 "rules_version": 1을 기록한다. 버전만으로 어떤 규칙으로 판정했는지 식별할 수 없다.
  제안: 개정마다 버전을 올리고 결과에 규칙 파일 sha256을 기록한다.
  의존: 없음

- ID: EXP-F-30 / 축: 오류 / 심각도: WARN
  위치: scripts/run_neural_benchmark.py:109 (관련 :71-77, src/evaluation/benchmark.py:86-97, design_md/W400000/W4_requirements.md:44) / 인용: "shutil.rmtree(work, ignore_errors=True)" / 설명: 버전 고정 벤치마크 synthmeet-2spk-1h의 릴리스를 임시 폴더에 만들고 실행 끝에 삭제하므로 보존된 benchmark_spec.yaml로는 `load_benchmark`를 다시 실행할 수 없다. 잠금과 검증도 같은 프로세스에서 자기 산출물에 대해서만 이뤄져 REQ-401의 8.28 dB를 재검증할 자료가 없다.
  제안: 릴리스를 영구 위치(또는 결정적 재생성 절차와 해시 대조)로 보존한다.
  의존: 없음

- ID: EXP-F-31 / 축: 오류 / 심각도: WARN
  위치: reports/experiments/real_v4/model_real/experiment.json:910 (real_v1~v4·req303·req401·domain_gap의 모든 experiment.json 동일) / 인용: ""dirty": true" / 설명: 모든 학습·평가 기록이 커밋 fd867f9 + dirty이며 diff 해시가 없고, 해당 커밋에는 v1~v4 코드가 없어 실행 코드를 특정할 수 없다. 실측 학습의 data 항목도 코퍼스 이름·회의 목록·장면 수뿐이고 장면 해시가 없으며 environment에 torch/cuDNN 버전이 빠져 있다.
  제안: 실행 시 작업 트리 diff 해시, 장면 목록·매니페스트 해시, torch/CUDA 버전을 기록한다.
  의존: 없음

- ID: EXP-F-32 / 축: 오류 / 심각도: WARN
  위치: scripts/run_real_data_experiments.py:1054 (동일: :832; 관련 src/datatools/ami.py:190, design_md/W400000/W4_requirements.md:44) / 인용: "rep = evaluate_systems([(r["manifest"], None) for r in recs], [tagged_system(n) for n in names], cand," / 설명: 실측 장면은 매니페스트 fingerprint가 None이고 평가도 기대 지문 None으로 호출되어, access_log·result 어디에도 평가 데이터의 해시가 남지 않는다. REQ-403이 요구하는 "Real-world … benchmark 셋트"의 변조 불가·버전 고정이 실측 blind 세트에는 구현되어 있지 않다.
  제안: 빌드 시 장면 매니페스트 해시 목록을 만들어 등록하고 평가 전에 검증·기록한다.
  의존: 없음

- ID: EXP-F-33 / 축: 오류 / 심각도: WARN
  위치: scripts/run_real_data_experiments.py:917 (관련 src/datatools/real_sessions.py:175-180, design_md/W100000/W1_audit_remediation_design.md:700) / 인용: "assign_session_splits(_nsf_rows("train", parts["train"], "dev") + blind, {"dev": 0.5, "blind_test": 0.5})" / 설명: 실측 학습 세션(AMI 16회의, NOTSOFAR 71회의)은 split=train으로 어느 등록부에도 없고 누수 검사 때만 "dev"로 위장해 넣은 뒤 버린다(다섯 CSV의 split은 dev/blind_test뿐). blind 세트마다 등록부가 따로여서 "Each real recording session has exactly one purpose"(src/datatools/splits.py:134) 불변식이 전역으로 검사되지 않는다.
  제안: 학습·dev·모든 blind 세션을 담은 단일 등록부로 통합하고 SessionRegistry 검사를 빌드 단계에서 실행한다.
  의존: 없음

- ID: EXP-F-34 / 축: 오류 / 심각도: WARN
  위치: src/datatools/metrics.py:62-63 (관련 :54, src/evaluation/compare.py:5, :56) / 인용: "``missing_score``), so dropping a speaker cannot raise the score." / 설명: SI-SDRi는 음수가 될 수 있는데 누락 화자는 0.0으로 채워져 나쁜 추정을 빼면 점수가 오른다(실행 확인: 2스트림 51.0 → 1스트림 74.8). 선언된 불변식이 성립하지 않는다(현 시스템은 2스트림을 내므로 기존 수치 영향은 확인되지 않음).
  제안: 누락 점수를 충분히 낮은 값(또는 누락 화자의 혼합음/무음 점수 하한)으로 정의한다.
  의존: 없음

- ID: EXP-F-35 / 축: 오류 / 심각도: WARN
  위치: src/evaluation/asr.py:65 / 인용: "args = [a.replace("{wav}", path) for a in shlex.split(self.command)]" / 설명: POSIX 모드 `shlex.split`은 역슬래시를 이스케이프로 지워 Windows 경로 명령을 망가뜨린다(실행 확인: `C:\whisper\main.exe` → `C:whispermain.exe`). 문서화된 "local whisper.cpp build" 백엔드가 이 프로젝트의 실행 환경(Windows)에서 역슬래시 경로로는 동작하지 않는다.
  제안: 명령을 인자 목록으로 받거나 Windows에서 `posix=False` 처리와 따옴표 제거를 적용한다.
  의존: 없음

- ID: EXP-F-36 / 축: 오류 / 심각도: WARN
  위치: reports/perf/pilot_report.md:20 (관련 scripts/bench_throughput.py:160-161, :181-182) / 인용: ""Audio hours" count rendered scene length (dry duration + reverb tail) per scene." / 설명: 저장량 외삽은 잔향 꼬리를 뺀 scene_duration_s=10으로 나눠 580.1/359.4 TB를 냈지만, 같은 표의 QC 처리량은 꼬리를 포함한 실측 길이(0.05767 h/16장면 = 12.98 s)를 쓴다. 선언된 정의대로면 100k 시간은 약 447/277 TB로 수치가 약 30 % 과대다.
  제안: `audio_hours_rendered`로 나누어 외삽하고 표를 다시 만든다.
  의존: 없음

- ID: EXP-F-37 / 축: 오류 / 심각도: WARN
  위치: reports/experiments/e2e_synthetic_v1/qc_report.json:18 (관련 :24, :2-3) / 인용: ""within_5pct": false" / 설명: 릴리스된 데이터셋의 중첩률이 medium 0.265(목표 0.2), hard 0.413(목표 0.5)으로 두 단계 모두 ±5 % 기준 미달인데 150/150장면이 수용됐고 거부 사유도 비어 있다. 진척 보고의 "easy 0.000 / medium 0.196 / hard 0.489"(261121_stage4_progress.md:23)와 다른 이 결과는 5단계 보고에 언급되지 않는다.
  제안: 단계별 중첩 실패 시 릴리스를 막거나 보충 생성하고, 이 릴리스의 한계를 보고에 적는다.
  의존: 없음

- ID: EXP-F-38 / 축: 억지 / 심각도: WARN
  위치: design_md/W300000/W3_requirements.md:37 (관련 scripts/run_calibration_experiment.py:98-99, design:356) / 인용: "RT60 분포가 측정 분포와 KL-divergence 0.1 이하로 일치해야 한다" / 설명: KL의 구간·범위·표본 수가 요구사항에 없고, 첫 시도(0.22→0.25) 실패 후 n=300·층화 배정으로 바꾼 뒤 0–2 s를 0.2 s 폭 10구간으로 나눈 거친 히스토그램에서 0.059를 얻었다. 보정 목표를 맞춘 바로 그 측정 집합으로 KL을 계산하고 0.1 이하에서 멈추는 표본 내 판정이라 일반화 근거가 되지 않으며, 대상도 실측이 아닌 모의 대리 영역이다.
  제안: KL 추정 방법과 별도 검증 집합을 요구사항에 정의하고 홀드아웃 세션에서 판정한다.
  의존: 없음

- ID: EXP-F-39 / 축: 오류 / 심각도: WARN
  위치: design_md/W400000/W4_requirements.md:77 (관련 :79-81) / 인용: "임의 조건 하락폭 Tolerance는 1% 미만 허용." / 설명: 같은 요구사항의 수용 기준은 0.5 % 악화를 "허용 한도 … 초과"로 Fail 처리하라고 하여 제약(1 % 미만 허용)과 모순되고 %와 %p도 구분되지 않는다. 설계:229가 0.5 %p로 해석을 고정했지만 원문은 고쳐지지 않았다.
  제안: REQ-405 제약과 수용 기준을 0.5 %p로 통일한다.
  의존: 없음

- ID: EXP-F-40 / 축: 오류 / 심각도: WARN
  위치: design_md/W400000/W4_requirements.md:14 (관련 :19, scripts/run_neural_benchmark.py:85, configs/traceability.yaml:57-60) / 인용: "Evaluation Report mapping (SI-SDR, PESQ, STOI 등)." / 설명: 평가 코드(metrics.py, compare.py)와 REQ-401 산출물에는 PESQ·STOI가 없고, 수용 기준의 "Baseline을 초과"도 분리 기준 모델 없이 원음(0 dB)과만 비교했다. CI 하한 7.77 dB가 8 dB 미만이라는 단서(설계:348)도 추적표 REQ-401에는 없다.
  제안: PESQ/STOI와 기준 모델 비교를 추가하거나 출력 목록·수용 기준을 개정한다.
  의존: 없음

- ID: EXP-F-41 / 축: 모호함 / 심각도: WARN
  위치: design_md/W300000/W3_requirements.md:52 (관련 :33, :48, :67, :82) / 인용: "기준 모델에 비해 최소 1.5dB 이상 일관되게 높아야 하며" / 설명: "일관되게", REQ-303 제약 "허용 가능한 범위", REQ-304 "0.69 근방에서 횡보하고 유의미하게", REQ-305 "합리적으로 도출"은 관측 기준이 없고, REQ-303의 SDR 종류와 "성능 하락폭"의 기준점도 정의되지 않았다. 실제로 하락폭 정의가 v1(방 A 기준)→v2(대조군 기준)로 바뀌며 판정이 false에서 true로 달라졌다.
  제안: 지표명, 기준 조건, 불확실성 기준, 허용 범위를 수치로 명시한다.
  의존: 없음

- ID: EXP-F-42 / 축: 모호함 / 심각도: WARN
  위치: configs/decision_rules.yaml:13-15 (관련 src/evaluation/compare.py:100, src/datatools/metrics.py:118) / 인용: "comparisons:                # every rule is evaluated on the same sessions" / 설명: WER/cpWER 집계(장면별 비율의 평균 후 세션 평균 vs 총오류/총단어)가 규칙에 없고 코드는 장면 비율 평균을 쓴다. temperature 0 고정 Whisper의 반복 출력으로 장면 cpWER이 최대 6.81(원음, blind5)까지 나와 이상치가 평균에 그대로 들어가며 행에 오류·단어 수가 없어 총합 기준 재계산도 불가능하다.
  제안: 집계 방식을 규칙 파일에 고정하고 행에 오류 수·참조 단어 수를 저장한다.
  의존: 없음

- ID: EXP-F-43 / 축: 오류 / 심각도: WARN
  위치: reports/progress/261124_asr_metric_progress.md:47 (관련 design_md/W100000/W1_audit_remediation_design.md:698) / 인용: "dev 36회의·eval 137회의" / 설명: 설계는 eval 세트를 blind4 50 + 미개봉 79 = 129회의로 다루고 공식 저장소도 eval-full "129 meetings"로 적어 137과 어긋난다. 검증 URL: https://github.com/microsoft/NOTSOFAR1-Challenge
  제안: 129회의로 고치고 출처를 적는다.
  의존: 없음

- ID: EXP-F-44 / 축: 오류 / 심각도: INFO
  위치: scripts/run_real_data_experiments.py:745 (관련 :14-39, design:612, :615) / 인용: "refuses unless all 30 pre-registered meetings are complete." / 설명: 사전 등록은 50회의로 개정되었고(preregistration.json:65) 코드도 목록 전체를 검사하는데 docstring과 §18 본문은 30회의로 남아 있다. 파일 머리 docstring도 ami_eval까지의 단계만 설명해 blind2~5·v3·v4 단계가 빠져 있다.
  제안: docstring을 현재 단계와 회의 수로 갱신한다.
  의존: 없음

- ID: EXP-F-45 / 축: 오류 / 심각도: INFO
  위치: reports/experiments/blind5_notsofar/eval/comparison.md:5 (관련 src/evaluation/compare.py:135) / 인용: "| System | SI-SDRi (dB) | DER | DOA error (deg) | WER | WER (gated) |" / 설명: 수용 지표가 cpWER로 바뀌었는데 보고서 평균표에는 cpWER 열이 없어 시스템별 cpWER을 Markdown에서 볼 수 없고 짝 차이도 장면 단위 CI뿐이다. blind4·real_v3 진단·dev1 보고서도 같다.
  제안: cpwer·cpwer_gated 열과 세션 단위 CI를 추가한다.
  의존: 없음

- ID: EXP-F-46 / 축: 오류 / 심각도: INFO
  위치: design_md/W300000/W3_requirements.md:22 (W3·W4 전 요구사항 동일; 관련 configs/traceability.yaml:3-4) / 인용: "`evidence_pack/REQ-301_data_mixture_log.json`" / 설명: evidence_pack 폴더와 `unit/test_mixed_dataset_loader.py`, `e2e/…` 시험 경로가 실재하지 않는다. traceability.yaml이 시험 경로의 부재는 밝히지만 Evidence 경로는 언급하지 않고 원문도 그대로다.
  제안: W3/W4의 Tests·Evidence를 실제 경로로 바꾸거나 traceability.yaml을 정본으로 가리킨다.
  의존: 없음

- ID: EXP-F-47 / 축: 오류 / 심각도: INFO
  위치: src/datatools/real_sessions.py:9 (관련 :11-13, design_md/W100000/W1_audit_remediation_design.md:209) / 인용: "Required columns (design §6.1):" / 설명: 코드의 필수 열에는 `speakers`가 있으나 인용한 설계 §6.1 목록에는 없다. 또한 `room_id`·`speakers`가 빈 값이어도 검증을 통과해 화자 누수 검사가 공허하게 통과할 수 있다.
  제안: §6.1 목록에 speakers를 추가하고 split이 있는 행은 room_id·speakers 비어 있음을 거부한다.
  의존: 없음

- ID: EXP-F-48 / 축: 오류 / 심각도: INFO
  위치: design_md/W100000/W1_audit_remediation_design.md:377 (관련 reports/experiments/real_v1/model_base/experiment.json:23, calibration_v1/summary.json:4) / 인용: "모두 LibriSpeech dev-clean 1,200장면" / 설명: v1 base의 실제 학습 장면은 1,199개다. REQ-302 수용 사례도 요구 100개 중 99개만 쓰였는데(추정 실패 1개 제외) 제외 사실이 보고에 없다.
  제안: 실제 수량과 제외 사유를 적는다.
  의존: 없음

- ID: EXP-F-49 / 축: 오류 / 심각도: INFO
  위치: src/evaluation/compare.py:63 / 인용: "row["doa_err_deg"] = float(np.mean([min(_circ(e, t) for e in est_az) for t in true_az]))" / 설명: 각 참값에 가장 가까운 추정을 중복 허용으로 고르므로 추정을 많이 내거나 한 방향만 맞혀도 오차가 작아진다. 같은 파일의 다른 지표가 쓰는 1:1 매칭과 다르다.
  제안: 헝가리안 1:1 매칭으로 바꾸고 초과 추정을 벌점 또는 별도 보고한다.
  의존: 없음

- ID: EXP-F-50 / 축: 모호함 / 심각도: INFO
  위치: reports/experiments/real_v4/build.json:24 (관련 :132, design:704) / 인용: ""MTG_30927"" / 설명: dev1 선택은 장면 1개 이상인 회의를 모두 세션으로 세어 4장면 회의가 40장면 회의와 같은 가중치를 갖는데, blind 세트의 10장면 기준과 다른 이 규칙이 사전 등록에 정의되어 있지 않다. 선택 결과(v4-real)는 격차가 커 바뀌지 않는 것으로 보인다.
  제안: 선택 세트의 세션 자격도 사전 등록에 명시한다.
  의존: 없음

- ID: EXP-F-51 / 축: 오류 / 심각도: INFO
  위치: reports/progress/implementation_roadmap.md:8 (관련 reports/progress/261124_v4_blind5_progress.md:63) / 인용: "57/57 (커밋 `fd867f9` 이후 작업 트리)" / 설명: 이 내용은 이미 커밋 df00595에 포함되어 있어 기준 커밋 표기가 낡았다. 정본 로드맵이 실제 상태와 다른 커밋을 가리킨다.
  제안: 기준 커밋을 갱신한다.
  의존: 없음

### UNVERIFIABLE

- ID: EXP-U-01 / 위치: reports/experiments/ami_blind3/preregistration.json:2, blind4_notsofar/preregistration.json:2, blind5_notsofar/preregistration.json:2 ("registered_at": "2026-11-24", 시각 없음) / 확인에 필요한 정보: 사전 등록이 학습·평가보다 앞섰다는 독립 증거. 사전 등록 파일과 결과가 같은 단일 커밋 df00595(2026-11-24T20:45:19+09:00)에 처음 들어갔고 access_log.json에는 시각이 없어 순서를 파일만으로 확인할 수 없다(외부 타임스탬프·채팅 기록 필요). blind2는 preregistration.json이 없고 설계 본문뿐이다.
- ID: EXP-U-02 / 위치: configs/decision_rules.yaml:8-11 ("chat approval") / 확인에 필요한 정보: 제품 책임자 승인·cpWER 개정 승인·blind4 20회의 추가 승인의 원본 채팅 기록. 저장소에는 자기 기술만 있다.
- ID: EXP-U-03 / 위치: src/datatools/notsofar.py:10-12 ("the public material gives neither radius nor channel order") / 확인에 필요한 정보: 반지름·채널 순서의 공개 여부. 논문(https://arxiv.org/html/2401.08887v1: "one central and six surrounding microphones"), CHiME-8 task2 자료 페이지(https://www.chimechallenge.org/challenges/chime8/task2/data), 저장소·HF 카드에서는 반지름 4.25 cm나 채널 순서를 찾지 못해 주장과 모순되지 않았으나, 함께 배포된 devices.json 내용과 공식 코드(채널 처리부)는 열람하지 못했다.
- ID: EXP-U-04 / 위치: src/datatools/notsofar.py:97, src/datatools/ami.py:97 ("device_dsp": "off") / 확인에 필요한 정보: mc_plaza_0 및 AMI Array1 녹음에 장치 DSP가 꺼져 있었다는 코퍼스 문서. 근거 필드가 없다(CHiME 자료 페이지에는 DSP 설명 없음).
- ID: EXP-U-05 / 위치: design_md/W100000/W1_audit_remediation_design.md:214-215 (ASR·DER 최소 수량 "2시간") / 확인에 필요한 정보: blind4·blind5 장면의 총 길이와 고유 발화 길이. comparison.json·build.json에 길이가 없고 장면 색인은 매니페스트 밖이다.
- ID: EXP-U-06 / 위치: reports/progress/implementation_roadmap.md:97 ("서버 3곳 텐서 해시 일치") / 확인에 필요한 정보: tests/integration/test_stage8.py 내용과 실제 서버 3대의 실행 로그. REQ-403은 "서로 다른 3개의 서버"를 요구하나 로그 증거가 없다(매니페스트 밖 시험 파일에 의존).
- ID: EXP-U-07 / 위치: design_md/W100000/W1_audit_remediation_design.md:497, :552, :620 및 사전 등록의 "화자·방 분리" / 확인에 필요한 정보: 학습 세션(AMI 16회의, NOTSOFAR 71회의)의 방·화자 메타데이터. 등록부에 학습 행이 없어 학습↔blind 분리는 재계산할 수 없었다(dev↔blind는 CSV로 겹침 0 확인).
- ID: EXP-U-08 / 위치: design_md/W100000/W1_audit_remediation_design.md:552 (내려받기 손상 6개 재수신), reports/progress의 시험 통과 수(506~618) / 확인에 필요한 정보: 내려받기 로그와 시험 실행 로그.

### 감사 커버리지

- 읽은 파일(전체 열람): configs/decision_rules.yaml, scenario_prior.yaml, traceability.yaml; design_md/W300000/W3_requirements.md, design_md/W400000/W4_requirements.md; src/evaluation/{gate,compare,benchmark,asr}.py; src/datatools/{ami,notsofar,real_sessions,metrics,vad,splits}.py; scripts/ 매니페스트 13개 전부(run_real_data_experiments.py 1–1227행 포함); reports/gate/*, reports/traceability.md, reports/perf/*, reports/progress/*(매니페스트 18개 전부); ami_blind2/3·blind4/5의 access_log·build·preregistration·result·comparison.md; real_v1~v4의 ami_eval·ami_adapt·ami_build·ami_calibration_profile·asr_gate·heldout_arrays·agc·asr_diag_dev.json·ami_train_build·dev1_select·build.json; req303_neural/summary·summary_v1·v2·v3(v3는 summary.json과 동일 확인), req401_summary.json·eval/experiment.json·comparison.md, calibration_v1/summary.json, ablation_v1/*.json·md, domain_gap_v1/summary.json·experiment.json·comparison.md 3종, e2e_synthetic_v1/qc_report.json·eval/comparison.md, req305/attribution.md.
- 일부만 읽은 파일: design_md/W100000/W1_audit_remediation_design.md(205–264행, 299–743행 전문; 1–204행과 265–298행은 제목만 확인 — 담당 범위(실험·판정) 밖 절); configs/real_sessions_*.csv 5개(전 행을 스크립트로 파싱해 분할·방·화자·플래그 집계, 육안은 앞부분); 모든 eval*/comparison.json(전 행을 스크립트로 파싱해 시스템 평균 재계산, comparison.md의 평균·짝 차이 수치와 대조 — 불일치 0, blind2~5와 dev1은 세션 평균·CI·방별 재계산 포함); 모든 experiment.json(설정·데이터·코드·환경·마지막 학습 로그 추출, train_log 중간 행은 미열람); real_v1·v2 comparison.md(평균표 부분); req303_neural/eval_*/comparison.md(스크립트 대조만); req401 benchmark_spec.yaml(앞 20행); req305/attribution.json(기준·합계 값 대조, md와 일치).
- 대조 결과 이상 없음: 고정 체크포인트 해시(v1-cal b4cf6161…, v3-mix 39e9a93e…, v4-real 5554f37d…, v2-base 63ab7317…, req401 9ced3aae…)는 masknet.pt 실제 sha256과 일치; blind2~5 result.json 평균과 설계 §15~§19 표 수치 일치; blind4∩blind5 화자 6명, dev↔blind 방·화자 겹침 0.
- 웹 대조: NOTSOFAR-1 데이터 CC BY 4.0(https://huggingface.co/datasets/microsoft/NOTSOFAR), 7마이크 중앙+6 배열(https://arxiv.org/html/2401.08887v1), eval-full 129회의(https://github.com/microsoft/NOTSOFAR1-Challenge), DEMAND CC BY-SA 3.0(https://zenodo.org/records/1227121) — EXP-F-43 외 모순 없음.
- 못 읽은 파일과 사유: ablation_v1/ablation.pdf, masknet.pt 내용, data/external/work 색인, tests/ 내용(매니페스트 밖). 실행 확인은 보고 폴더의 재계산 스크립트와 저장소 모듈의 읽기 전용 호출로만 했고 저장소 파일은 변경하지 않았다.
