### 발견
- ID: ML-F-01 / 축: 오류 / 심각도: CRITICAL
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/ami.py:198 / 인용: ""qc": {"passed": True, "checks": {"real_recording": True}}," / 설명: 실측 중첩 장면(AMI·NOTSOFAR) 매니페스트에 QC 검사를 한 번도 실행하지 않고 통과 기록을 고정값으로 쓴다. loader.py:67은 이 값을 품질 관문으로 사용하므로 클리핑·무음·라벨 범위 초과 장면이 검증된 것으로 통과한다. / 제안: write_superposition_scene에서 피크·무음·유한값·VAD 범위를 실제로 검사한 결과를 passed/checks에 기록한다.
  의존: 없음
- ID: ML-F-02 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/metrics.py:62 / 인용: "``missing_score``), so dropping a speaker cannot raise the score." / 설명: missing_score가 0 dB 고정이라 추정의 SI-SDR(i)가 음수이면 그 화자를 버릴 때 평균이 올라가 선언된 불변식이 깨진다(재현: 추정 2개 −5.07 dB, 1개만 제출 +5.23 dB). compare.py:56도 같은 0.0을 쓰고, test_datatools.py:126-132는 완전 일치 추정만 시험해 이 경우를 놓친다. / 제안: 누락 화자 점수를 명시적 하한(예: −30 dB 또는 관측 최저값 이하)으로 바꾸고 음수 추정 사례를 시험한다.
  의존: 없음
- ID: ML-F-03 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/metrics.py:42 / 인용: "return 10.0 * math.log10((float(np.dot(target, target)) + EPS) / (float(np.dot(err, err)) + EPS))" / 설명: 무음 추정은 target·err가 모두 0이라 SI-SDR이 0 dB가 되고, 혼합 SI-SDR이 음수인 화자에서는 무음 출력만으로 큰 SI-SDRi를 얻는다(재현: 0.3배 화자에 무음 출력 → SI-SDRi +10.6 dB). REQ-303·401 판정 지표가 무음 출력으로 부풀 수 있다. / 제안: 추정 에너지가 하한 미만이면 −inf 또는 정한 하한 점수를 반환하고 골든 시험을 추가한다.
  의존: 없음
- ID: ML-F-04 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/gate.py:108 / 인용: "overall = "fail" if "fail" in verdicts else ("inconclusive" if "inconclusive" in verdicts else "pass")" / 설명: 규칙·회귀가 비어 verdicts가 빈 목록이면 기본값이 pass가 된다(재현: decide({}, {}, "c") → pass). 잘못된 규칙 파일이나 키 이름 오류가 출시 통과로 이어진다. / 제안: 평가된 규칙이 0건이면 inconclusive 또는 예외로 처리한다.
  의존: 없음
- ID: ML-F-05 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/gate.py:94 / 인용: "failed = deg >= thr" / 설명: 세션 WER이 NaN이거나 양쪽이 inf(빈 참조, metrics.py:155)이면 deg가 NaN이 되어 비교가 False, 즉 회귀 통과로 판정된다(재현: NaN 및 inf−inf 모두 pass). / 제안: 비유한 값은 fail 또는 inconclusive로 처리한다.
  의존: 없음
- ID: ML-F-06 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/gate.py:55 / 인용: "if r == 0:" / 설명: 기준 평균이 0이면 min_sessions 검사(68행) 전에 pass를 반환해 1세션만으로 통과한다(재현 확인). 이는 decision_rules.yaml:42 "fewer sessions -> verdict "inconclusive""와 모순된다. / 제안: min_sessions 검사를 zero-reference 분기보다 먼저 수행한다.
  의존: 없음
- ID: ML-F-07 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/gate.py:87 / 인용: "if candidate in v and ref_sys in v and metric in v[candidate] and metric in v[ref_sys]:" / 설명: 후보 결과가 없는 세션을 조용히 제외하고 회귀 검사에는 최소 세션 수도 없어, 30세션 중 1세션만 평가돼도 pass가 된다(재현 확인). 비교 규칙도 규칙별로 common 집합을 따로 만들어(46행) decision_rules.yaml:13 "every rule is evaluated on the same sessions"가 구현되지 않았다. / 제안: 전 규칙 공통 세션 집합을 강제하고 누락 세션이 있으면 inconclusive로 처리한다.
  의존: 없음
- ID: ML-F-08 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/gate.py:88 / 인용: "by_cond.setdefault(conditions.get(s, "all"), []).append(" / 설명: 조건 라벨이 없으면 모든 세션을 "all" 하나로 합쳐 조건별 회귀 규칙이 전체 평균 검사로 축소되는데도 pass를 낸다. 어떤 조건 축이 필수인지 decision_rules.yaml:33-36에 정의가 없다. / 제안: 필수 조건 축을 규칙 파일에 명시하고 라벨이 없으면 inconclusive로 처리한다.
  의존: 없음
- ID: ML-F-09 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/decision_rules.yaml:21 / 인용: "metric: cpwer             # 2026-11-24 amendment (was wer)" / 설명: cpWER은 부족한 스트림을 빈 문자열로 채우므로(metrics.py:101-103) 단일 스트림인 무처리 혼합은 완벽히 인식해도 약 100 % 오류가 되어(재현: 4단어+4단어, 완전 전사 → cpWER 1.0) "무처리 대비 15 % 감소" 비교가 분리 시스템에 구조적으로 유리하다. 근거로 기록된 "시간순 결합 WER이 오라클도 벌한다"(traceability.yaml:65)는 무처리 기준선의 불리함을 설명하지 못한다. / 제안: 무처리 비교에는 혼합과 분리를 공정하게 다루는 지표(예: ORC-WER, 혼합 전사의 화자 배정 하한)를 병기·비교하고 그 근거를 기록한다.
  의존: 없음
- ID: ML-F-10 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/compare.py:57 / 인용: "hyp = diarize_streams(est, b.fs)" / 설명: 무처리 시스템은 동일 혼합을 K번 복제해(systems.py:35) 모든 스트림이 항상 활성으로 잡혀 DER이 오경보로 부풀지만, ASR 경로는 asr.py:121-128에서 동일 스트림을 제거한다(재현: 같은 신호 복제 DER 0.714, 단일 0.500). 이 기준선으로 DER −53.5 %p "met"을 주장해 REQ-402의 무처리 기준이 일관되지 않다. / 제안: 동일 스트림은 다이어라이저에서도 1개로 합치거나 실제 무처리 다이어라이저를 기준선으로 쓴다.
  의존: 없음
- ID: ML-F-11 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/traceability.yaml:65 / 인용: "Caveat: plain time-ordered joined WER is still higher than unprocessed (0.655 vs 0.410)" / 설명: REQ-402 수락 기준(W4_requirements.md:36)은 WER 상대 감소 15 % 이상인데 기록상 WER은 악화됐고, 지표를 cpWER로 바꾼 뒤 "met"으로 표시했다. W4_requirements.md와 W3_requirements.md:82(REQ-305)는 여전히 WER로 남아 문서 간 기준이 다르다. / 제안: 요구사항 문서를 개정 지표·승인일과 함께 갱신하고, 개정 전 기준으로는 not_met임을 상태에 병기한다.
  의존: 없음
- ID: ML-F-12 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/traceability.yaml:46 / 인용: "status: "met: judged on the pre-registered new-site blind5 test (design 19)" / 설명: REQ-303 수락 기준(W3_requirements.md:52)은 SDR +1.5 dB 외에 "학습 시 본 적이 없는 3종 이상의 마이크 배열 환경 모두에서 성능 하락폭이 기준 모델 대비 절반 이하"를 요구하나 상태에는 이 항목의 판정이 없고 단일 7마이크 장치만 시험했다. 비교 대상도 "방 A 기준 모델 대 증강 모델"이 아니라 실측 재학습 모델 대 v2 base라 기준과 다른 개입이다. / 제안: 3종 배열 조항을 최종 후보로 측정하거나 해당 조항을 미검증으로 표시해 met을 부분 충족으로 낮춘다.
  의존: reports/experiments/real_v1·real_v2 heldout_arrays.json(매니페스트 외; v4 후보의 배열 결과는 근거 목록에 없음)
- ID: ML-F-13 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/traceability.yaml:55 / 인용: "frozen v4-real vs v2 base cpWER 0.642 vs 0.866" / 설명: 기준 v2 base(0.866)는 같은 세트의 무처리(0.837, 65행)보다 나쁘므로 REQ-305의 −22.4 %p에는 기준선 자체의 열화가 포함된다. 또 AC가 요구하는 "Factor attribution 테이블"의 v4 요인 분리 판정이 상태에 없다. / 제안: 무처리 이상인 기준선 대비 결과를 함께 판정하고 v4의 요인별 기여표를 근거로 연결한다.
  의존: 없음
- ID: ML-F-14 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/decision_rules.yaml:16 / 인용: "reference: fixed_baseline" / 설명: fixed_baseline이 systems.py:39의 "Fixed (untrained) baseline"(이름 baseline_ds)인지 traceability.yaml:55의 학습 모델 v2 base인지 정의가 없고, 코드의 어느 system.name과도 일치하지 않는다. 같은 규칙이 호출자 선택에 따라 다른 기준으로 판정된다. / 제안: 규칙 파일에 기준 시스템의 이름·체크포인트 해시를 고정한다.
  의존: 없음
- ID: ML-F-15 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/decision_rules.yaml:35 / 인용: "reference: fixed_baseline" / 설명: REQ-405 수락 기준은 "기존 SOTA 모델 대비"(W4_requirements.md:79) 회귀인데 규칙은 fixed_baseline 대비로 검사한다. 이전 출시 모델보다 나빠져도 약한 기준선보다 좋으면 통과한다. / 제안: 회귀 기준을 직전 승인 모델로 지정한다.
  의존: 없음
- ID: ML-F-16 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/compare.py:63 / 인용: "row["doa_err_deg"] = float(np.mean([min(_circ(e, t) for e in est_az) for t in true_az]))" / 설명: 각 참 방위마다 가장 가까운 추정을 중복 허용으로 골라 두 화자가 같은 추정을 공유해도 벌점이 없다(train.py:38은 일대일 Hungarian). DOA 오차가 체계적으로 낙관적이다. / 제안: 일대일 배정으로 오차를 계산하고 미배정 화자에 벌점을 준다.
  의존: 없음
- ID: ML-F-17 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/dsp.py:58 / 인용: "grid = np.arange(0.0, 360.0, grid_deg)" / 설명: 2마이크 pair10(scenario_prior.yaml:7)에서도 360° 방위를 추정해 compare.py:61의 DOA 오차와 train.py:74의 화자 배정에 쓰지만, localization.py:4-9는 한 쌍으로는 원뿔각만 알 수 있다고 명시한다. 선형 배열의 앞뒤 모호성으로 학습 라벨 배정과 지표가 오염된다. / 제안: 선형 배열은 원뿔각으로 비교·배정하거나 DOA 평가와 방위 기반 학습에서 제외한다.
  의존: 없음
- ID: ML-F-18 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/ami.py:272 / 인용: "texts equal the scene's single transcript (checked)." / 설명: 함수 본문(274-284행)에는 결합 텍스트와 장면 전사를 비교하는 코드가 없다. 로컬 AMI 데이터가 없으면 건너뛰는 시험(test_cpwer.py:50)에서만 확인한다. / 제안: 함수 안에서 전사 일치를 검사하거나 "(checked)"를 삭제한다.
  의존: 없음
- ID: ML-F-19 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/ami.py:133 / 인용: "a, b = int(round(t0 * FS)), int(round(t1 * FS))" / 설명: build_scenes가 t0 − lead_s로 호출하므로 단어가 0.1초 이전에 시작하면 a가 음수가 되어 배열 끝 기준 슬라이스(대개 빈 구간)를 읽는다. NOTSOFAR 판(notsofar.py:68)은 0으로 자르지만 단어 시각에는 lead_s 0.1초를 그대로 더해(ami.py:245) VAD가 최대 100 ms 어긋난다. / 제안: 창 시작이 lead_s보다 이르면 창을 버리거나 실제 잘린 길이로 시각을 보정한다.
  의존: 없음
- ID: ML-F-20 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/ami.py:200 / 인용: ""method": "superposition of single-speaker Array1 segments of one session"}," / 설명: NOTSOFAR 장면도 같은 작성기를 쓰므로 mc_plaza_0 녹음의 출처 기록에 AMI 장치 "Array1"이 기록된다. 근거 추적용 provenance가 사실과 다르다. / 제안: method 문구를 호출자 인자로 받아 코퍼스·장치별로 기록한다.
  의존: 없음
- ID: ML-F-21 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/notsofar.py:95 / 인용: ""consent_verified": True, "room_id": f"nsf-{m['Room']}", "device_id": f"nsf-{DEVICE}"," / 설명: 바로 윗줄 주석은 "not re-verified here"인데 확인 필드를 True로 고정한다(ami.py:94-95 동일). real_sessions.py:88의 동의 관문이 이 두 코퍼스에서는 무의미해진다. / 제안: 값을 "corpus_license" 같은 별도 상태로 구분하거나 확인 근거(문서·일자)를 함께 기록한다.
  의존: 없음
- ID: ML-F-22 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/real_sessions.py:212 / 인용: "def open(self, purpose: str, checkpoint_sha256: Optional[str] = None) -> List[str]:" / 설명: 동결 해시와 접근 기록이 인스턴스 메모리에만 있고 해시는 호출자가 준 문자열이라, 새 인스턴스를 만들면 다른 후보로 다시 열 수 있다. "opened only for a frozen candidate … logs every access"(195-199행)가 프로세스 밖에서는 보장되지 않는다. / 제안: 동결 해시·접근 로그를 추가 전용 파일에 저장하고 체크포인트 파일에서 해시를 직접 계산한다.
  의존: 없음
- ID: ML-F-23 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/loader.py:109 / 인용: "raise SceneContractError(f"{mpath}: {name} incomplete or non-finite")" / 설명: 참조 파형이 없으면 예외로 끝나 W4_assumptions_and_constraints.md:19의 "자동 폴백해야 함"(참조 없는 실측셋은 ASR/DER 지표로)이 구현되지 않았다. compare.py:56의 permutation_match도 참조가 없거나 무음이면 ValueError로 전체 평가를 중단한다. / 제안: 참조 부재 시 분리 지표를 건너뛰고 ASR/DER만 산출하는 경로와 시험을 추가한다.
  의존: 없음
- ID: ML-F-24 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/diarization.py:56 / 인용: ""der": (miss + fa + conf) / total if total else 0.0," / 설명: 참조 발화가 없으면 오경보가 얼마나 많아도 DER 0.0(만점)을 반환한다(재현 확인). 빈 참조에 inf를 주는 WER 규칙(metrics.py:126)과 다르다. / 제안: total=0이고 fa>0이면 inf 또는 별도 상태를 반환하고 게이트에서 처리한다.
  의존: 없음
- ID: ML-F-25 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/ablation.py:60 / 인용: "missing = [f for f in impact if any(m not in impact[f] for m in metrics)]" / 설명: REQ-404는 영향 계수가 "누락 없이" PDF로 출력될 것을 요구하나(W4_requirements.md:66), 누락 목록은 반환값·JSON에만 있고 Markdown/PDF에는 표시되지 않으며 실패 처리도 없다. / 제안: 누락 요인·지표가 있으면 보고서에 명시하고 생성 결과를 실패로 처리한다.
  의존: 없음
- ID: ML-F-26 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/compare.py:135 / 인용: ""| System | SI-SDRi (dB) | DER | DOA error (deg) | WER | WER (gated) |"" / 설명: 승인된 판정 지표인 cpWER 열이 요약표에 없다. 사람이 읽는 comparison.md 평균표만으로는 게이트 결과를 확인할 수 없다. / 제안: cpWER 열을 추가한다.
  의존: 없음
- ID: ML-F-27 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/asr.py:145 / 인용: "``pad_s``.  With fewer than two distinct transcribed streams nothing is gated," / 설명: 구현(149행)은 전사된 스트림이 아니라 단어가 나온 스트림 수를 센다. 분리 스트림 하나가 빈 전사를 내면 나머지 스트림의 누설어가 게이트되지 않는다. / 제안: 중복 제거 후 전사된 스트림 수를 전달해 판정한다.
  의존: 없음
- ID: ML-F-28 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/localization.py:98 / 인용: "``fragmentations`` counts truth tracks whose matched run is interrupted." / 설명: 구현(125-126행)은 중단된 트랙 수가 아니라 재연결 사건 수를 누적한다. truth_tracks의 +0.05 s(186·191행)도 frame_s=0.1 고정 가정이다. / 제안: 정의를 사건 수로 고치고 frame_s/2를 인자로 받는다.
  의존: 없음
- ID: ML-F-29 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/traceability.yaml:2 / 인용: "# status (optional): blocked: <reason> | not_met: <measured vs target>" / 설명: 실제로는 "met: …"이 쓰이지만 허용 어휘에 없고, status가 없는 REQ-304·401·404 등이 충족인지 미판정인지 정의가 없다. / 제안: 상태 어휘에 met·unjudged를 정의하고 모든 항목에 기입한다.
  의존: 없음
- ID: ML-F-30 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/traceability.yaml:47 / 인용: "REQ-304:" / 설명: 상태 없이 CORAL·BCE 단위 시험만 연결했으나 REQ-304 AC는 "적대적 학습 50 에폭 가동"과 1,000시간+1,000시간 데이터(W3_requirements.md:65-66)를 요구하고 코드에 적대적 학습이 없다. adaptation.py:11-12는 AC의 BCE 기준이 상수 예측기로도 충족된다고 스스로 밝힌다. / 제안: REQ-304를 미충족/범위 변경으로 표시하고 AC를 dev 과제 이득 기준으로 개정한다.
  의존: 없음
- ID: ML-F-31 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/decision_rules.yaml:45 / 인용: "diagnostic_only: [sdr, si_sdr, bce_discriminator, rt60_distribution_distance]" / 설명: 여기서 진단 전용으로 선언한 지표가 REQ-303(SDR 1.5 dB), REQ-304(BCE 0.69), REQ-401(SI-SDRi 8 dB), REQ-302(KL 0.1)의 수락 기준으로 그대로 남아 있고, traceability는 SI-SDRi로 REQ-303을 met 판정한다. 두 문서의 지위가 모순된다. / 제안: 출시 규칙과 요구사항 수락 지표의 관계를 명시하고 한쪽을 개정한다.
  의존: 없음
- ID: ML-F-32 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/configs/traceability.yaml:69 / 인용: "REQ-406:" / 설명: REQ-406은 W4_requirements.md(REQ-401~405)에 존재하지 않는 ID이며 수치 수락 기준이 없다. / 제안: W4_requirements.md에 기준과 함께 추가하거나 매핑에서 제거한다.
  의존: 없음
- ID: ML-F-33 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_requirements.md:20 / 인용: "- **Tests:** `unit/test_scenario_sampling.py`" / 설명: W2·W3·W4 요구사항 16건의 Tests·Evidence 경로 32개 전부가 실재하지 않는다(evidence_pack 폴더 자체가 없음, 경로 대조 확인). traceability.yaml:3-4가 이를 인정하지만 요구사항 문서는 고쳐지지 않았다. / 제안: 요구사항 문서의 경로를 traceability.yaml 참조로 바꾼다.
  의존: 없음
- ID: ML-F-34 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_assumptions_and_constraints.md:8 / 인용: "1000 코어 클러스터 기준 1주일 내 완료되어야 함(Generation Speedup > 50x per core)" / 설명: 100,000시간 ÷ (1,000코어 × 168시간) ≈ 코어당 0.6배속이므로 병기한 50배속과 약 84배 차이가 난다. 어느 쪽이 요구인지 결정할 수 없다. / 제안: 목표 기간·코어 수·코어당 배속 중 하나를 기준으로 나머지를 다시 계산한다.
  의존: 없음
- ID: ML-F-35 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_requirements.md:19 / 인용: ""1시간 내 연산이 완료되며, 출력된 SI-SDRi(개선율) 결과값이 최소 8.0dB 이상" / 설명: 1시간 분량을 1시간에 처리하면 RTF 1.0인데 같은 요구의 제약(15행)은 RTF 0.5 미만(30분)이다. / 제안: AC를 30분 이내로 고친다.
  의존: 없음
- ID: ML-F-36 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_requirements.md:77 / 인용: "임의 조건 하락폭 Tolerance는 1% 미만 허용." / 설명: 1 % 미만 허용이라면 0.5 % 악화는 통과여야 하는데 AC(79-81행)는 0.5 % 악화를 Fail로 요구한다. 상대 %인지 %p인지도 없어 decision_rules.yaml:33-36이 임의로 0.5 %p로 정했다. / 제안: 허용치를 0.5 %p 미만으로 통일하고 단위를 명시한다.
  의존: 없음
- ID: ML-F-37 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_stage_diagnosis.md:13 / 인용: "(e.g., WER reduction > 15%, No Leakage, CI timeout limits)" / 설명: REQ-402는 "15% 이상"(W4_requirements.md:36)이고 decision_rules는 등호를 통과로 하므로 경계가 다르다. / 제안: "≥ 15 %"로 고친다.
  의존: 없음
- ID: ML-F-38 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_assumptions_and_constraints.md:6 / 인용: "12시간 내에 전체 벤치마크 스위트(SI-SDR, WER, DER 통합) 평가를 끝내야 함." / 설명: REQ-405는 같은 벤치마크 스위트를 쓰는 CI 게이트를 최대 4시간으로 제한한다(W4_requirements.md:77). 12시간 걸리는 평가로는 4시간 게이트를 채울 수 없고 부분집합 정의도 없다. / 제안: 게이트용 부분 스위트를 정의하거나 두 제한을 통일한다.
  의존: 없음
- ID: ML-F-39 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_assumptions_and_constraints.md:24 / 인용: "향상이 ASR(WER)과 Diarization(DER) 성능의 향상으로 비례적 연결성을 띄는 합당한 워터마크임(Proxy)을 가정함." / 설명: 저장소 기록상 SI-SDRi가 무처리보다 +4.48 dB 좋은 모델의 WER이 무처리보다 나쁘다(traceability.yaml:46·65, 0.655 대 0.410). 자체 증거로 반증된 가정이 W3_assumptions_and_constraints.md:28과 함께 유지되고 있다. / 제안: 가정을 철회하거나 성립 조건(cpWER 등)으로 한정한다.
  의존: 없음
- ID: ML-F-40 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_assumptions_and_constraints.md:28 / 인용: "절대적으로 일치하며, 지연 오차가 발생하지 않음을 가정함." / 설명: REQ-204가 검증해야 할 명제(동기 오차 < 1 ms)를 가정으로 미리 채택해 순환한다. / 제안: 가정에서 삭제하고 검증 대상으로만 둔다.
  의존: 없음
- ID: ML-F-41 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/integration/test_datagen.py:149 / 인용: "truth = segments_to_mask(shift_segments(vad_segments(dry, fs)," / 설명: 정답을 라벨 생성기와 같은 vad_segments(dry)와 같은 매니페스트 직접 지연으로 만들어(vad.py:5-6의 라벨 정의와 동일) 지연·VAD 오류가 양쪽에 똑같이 들어간다. REQ-204가 요구한 렌더링된 Clean Stem 오디오와의 동기는 검증되지 않는다. / 제안: 렌더된 reference(또는 RIR 피크)에서 독립적으로 온셋을 구해 비교한다.
  의존: 없음
- ID: ML-F-42 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/integration/test_datagen.py:165 / 인용: "assert abs(r["cumulative_overlap"] - r["target"]) < 0.08, (tier, r)" / 설명: REQ-203은 렌더된 1,000건 VAD 누적 50 % ± 5 %를 요구하나 시험은 4장면 ±8 %이고, ±5 % 시험(80행)은 렌더 없이 계획값만 300건 본다. 수락 기준 자체를 확인한 시험·증거가 traceability에 없다. / 제안: 1,000건 렌더 결과의 qc_report를 증거로 연결하거나 상태를 미검증으로 표시한다.
  의존: 없음
- ID: ML-F-43 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/integration/test_datagen.py:172 / 인용: "# force clipping in 1 of 24 scenes" / 설명: REQ-205의 "정확하게 5%" 배치와 다른 1/24(4.2 %) 조건이고, 보충 시험은 if deficits:(193행)라 부족이 없으면 아무것도 검사하지 않는다. / 제안: 20건 중 1건으로 맞추고 부족 상황을 강제한다.
  의존: 없음
- ID: ML-F-44 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datagen/planner.py:194 / 인용: "body = {k: v for k, v in cfg.items() if k not in ("scene_id", "output_dir")}" / 설명: 해시 본문에 31비트 난수 cfg["seed"](348행)가 포함되어 음향적으로 같은 장면도 거의 항상 다른 해시가 된다. 따라서 REQ-201의 중복률 < 0.1 % 시험(test_datagen.py:59)은 실질적으로 항상 통과한다. / 제안: 해시에서 seed를 제외하고 의도적 중복을 넣은 실패 시험을 추가한다.
  의존: 없음
- ID: ML-F-45 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datagen/planner.py:265 / 인용: "# Below target (cumulative): add speakers while the prior allows." / 설명: 주석은 누적 기준이라 하지만 조건(267행)은 장면 단위 achieved를 쓴다. schedule_onsets는 누적 오차를 최소화하므로 보정 장면에서 불필요한 화자 추가·제거가 생길 수 있다. / 제안: 누적 비율로 비교하거나 주석을 고친다.
  의존: 없음
- ID: ML-F-46 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datagen/planner.py:303 / 인용: "if np.linalg.norm(np.subtract(p, center)) > 0.6:" / 설명: 50회 안에 조건을 못 맞추면 마지막 좌표를 그대로 사용해 0.6 m 최소 거리 제약이 조용히 깨진다. check_plan_constraints도 L과 화자 수만 검사한다. / 제안: 실패 시 예외·재추출하고 제약 검사에 거리·W·H를 추가한다.
  의존: 없음
- ID: ML-F-47 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/splits.py:126 / 인용: "split = max(ratios, key=lambda s: (target[s] - count[s], s))" / 설명: 작은 풀에서는 비율이 있는 분할이 자산 0개를 받을 수 있고(재현: 기본 합성 노이즈 6종, 800/100/100 → train 5·val 1·test 0), planner.py:312는 노이즈 없는 분할을 조용히 생략한다. make_dataset.py 기본 경로의 test 분할이 noise_prob 0.8을 무시한 무잡음 세트가 된다. / 제안: 비율 > 0인 분할이 비면 오류를 내거나 최소 1그룹을 보장한다.
  의존: 없음
- ID: ML-F-48 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_assumptions_and_constraints.md:17 / 인용: "QC 플래그를 통해 'Extreme' Difficulty로 자동 태깅해야 함." / 설명: qc_gate(publish.py:58-108)에는 SNR −20 dB 미만 태깅이 없고 scenario_prior.yaml:8의 등급은 easy/medium/hard뿐이라 W200000 UF-W213-02의 extreme 등급도 구현되지 않았다. / 제안: extreme 등급과 태깅을 구현하거나 요구를 범위 외로 표시한다.
  의존: 없음
- ID: ML-F-49 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datagen/assets.py:92 / 인용: "vad=[list(s) for s in vad_segments(x, fs, min_gap_ms=0.0)] if kind == "speech" else []," / 설명: 0초·완전 무음 음성도 vad=[]로 정상 등록되어 "조기 실패(Fail-fast)하고 매니페스트에 원인 코드"(W2_assumptions_and_constraints.md:15)와 UF-W221-04(저품질·클리핑 자산 필터)가 구현되지 않았다. / 제안: 등록 시 길이·에너지·클리핑을 검사해 사유 코드와 함께 거부한다.
  의존: 없음
- ID: ML-F-50 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/scripts/make_dataset.py:54 / 인용: "rel = publish_release(a.out, acc, rej, a.name, a.version, extra={" / 설명: 릴리스 meta에 코드 리비전과 seed가 없어 UF-W243-02("Link version to simulator/config/code revision")와 재현성 요구가 릴리스 수준에서 충족되지 않는다. 데이터셋 카드(UF-W234-04)도 발행하지 않는다. / 제안: git_state, seed, 분할 비율을 meta에 넣고 데이터셋 카드를 생성한다.
  의존: 없음
- ID: ML-F-51 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datagen/publish.py:96 / 인용: "accepted.append({" / 설명: QC는 클리핑·무음·SNR만 보고 UF-W241-02(라벨-오디오 정렬)와 UF-W241-04(중복 표시)를 검사하지 않는다. 정렬 검사 함수 loader.check_label_alignment는 단위 시험에서만 호출된다. / 제안: qc_gate에 정렬·중복 검사를 추가한다.
  의존: 없음
- ID: ML-F-52 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/datagen/publish.py:240 / 인용: "p["config"]["scene_id"] = f"{split}_{id_prefix}{j}_{i:05d}"" / 설명: 같은 분할에 보충을 두 번 호출하면 기본 접두어 때문에 scene_id가 겹쳐 이전 렌더를 덮거나 재사용한다. / 제안: 시드나 회차를 ID에 포함한다.
  의존: 없음
- ID: ML-F-53 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/neural.py:262 / 인용: "idx = draw(rng, batch) if draw else rng.integers(0, len(data), size=batch)" / 설명: 실제 학습기는 도메인을 독립 난수로 뽑아 REQ-301의 배치 비율 50 ± 5 %를 보장하지 않으며, 그 요구의 시험 대상인 MixedDomainSampler·Curriculum·Prefetcher는 src·scripts 어디에서도 쓰이지 않는다(단위 시험에서만 호출). 따라서 test_domain_gap.py의 REQ-301 시험은 사용되지 않는 부품을 검증한다. / 제안: train_net이 MixedDomainSampler/Curriculum을 사용하게 하거나 실제 경로의 비율·대기 시간을 시험한다.
  의존: 없음
- ID: ML-F-54 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_domain_gap.py:26 / 인용: "worst = max(worst, abs(s.ratios()["real"] - 0.5))" / 설명: AC는 "배치 내" 비율 50 ± 5 %인데 시험은 누적 비율을 보고 처음 10스텝도 제외하며 loss 계산·GPU 대기도 없다. / 제안: 배치별 비율과 실제 학습 루프의 대기율을 측정한다.
  의존: 없음
- ID: ML-F-55 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/curriculum.py:131 / 인용: "loaded = [(d, i, self._load((d, i))) for d, i in batch]" / 설명: 로드 예외가 나면 작업 스레드가 종료되고 get()의 무한 대기 q.get()(144행)은 영원히 멈춘다(재현: 전 스레드 종료 확인). 다중 작업자라 배치 순서도 실행마다 달라져 UF-W314-03 "Resume/reproduce experiments exactly"와 어긋난다. / 제안: 예외를 큐로 전달하고 순서를 스텝 번호로 고정한다.
  의존: 없음
- ID: ML-F-56 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/curriculum.py:86 / 인용: "t = avail[int(self._rng.choice(len(avail), p=p / p.sum()))]" / 설명: 현재 단계에서 가중치가 있는 등급의 항목이 없으면 p.sum()=0으로 NaN이 되어 예외가 난다(재현: easy 100 %로 시작, hard 항목만 존재). UF-W312-04와 W3 경계조건(Curriculum Stagnation) 처리도 없다. / 제안: 가용 등급으로 재정규화하고 합이 0이면 균등 또는 명시적 오류로 처리한다.
  의존: 없음
- ID: ML-F-57 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/systems.py:7 / 인용: "sessions the count comes from the session registry)." / 설명: 구현(20-22행)은 항상 매니페스트의 정답 화자 수를 쓰며 레지스트리에는 화자 수 필드를 읽는 경로가 없다. 실측 blind 평가도 정답 화자 수를 받는 조건인데 판정문(traceability)에 밝히지 않았다. / 제안: 문서를 고치고 정답 화자 수 사용을 결과에 명시하거나 추정 화자 수로 평가한다.
  의존: 없음
- ID: ML-F-58 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/systems.py:5 / 인용: "All systems return K estimates on the reference-channel time grid, where K is" / 설명: NeuralSeparator는 cfg.n_spk(기본 2)개를 항상 반환하고(neural.py:349-351) 마이크 1개면 예외를 던져(321행) 이 계약과 W4 경계조건(예외 없이 폴백)을 어긴다. 기본 prior는 화자 1~4명·single 배열을 만든다. / 제안: K≠n_spk와 단일 마이크에 대한 폴백을 구현하거나 계약을 2화자·2마이크로 제한한다.
  의존: 없음
- ID: ML-F-59 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/neural.py:97 / 인용: "b = si_sdr_t(est.flip(1), refs).mean(1)" / 설명: NetConfig.n_spk는 설정 가능하지만 PIT는 정순·역순 두 경우만 비교해 n_spk ≥ 3이면 잘못된 순열로 학습한다(검사 없음). / 제안: 모든 순열을 평가하거나 n_spk=2를 강제한다.
  의존: 없음
- ID: ML-F-60 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/neural.py:91 / 인용: "return 10 * torch.log10((t ** 2).sum(-1) / (((est - t) ** 2).sum(-1) + eps) + eps)" / 설명: 무작위 구간에서 한 화자가 무음이면 t=0으로 값이 −80 dB 상수, 기울기 0이 된다. 부분 중첩 장면에서는 흔한 경우로, 무음 화자 억제가 학습되지 않고 기록되는 train_log si_sdr_db가 왜곡된다. / 제안: 무음 타깃 구간을 제외하거나 무음용 손실을 쓴다.
  의존: 없음
- ID: ML-F-61 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/neural.py:165 / 인용: "mix, aug_refs = augment_scene(mix.astype(np.float64), all_refs.astype(np.float64), 16000, p)" / 설명: 표본율 16 kHz를 고정하지만 load_training_set은 장면 fs를 확인하지 않아 다른 표본율 장면이 오류 없이 잘못 증강된다. / 제안: 로드 시 fs==16000을 검사하거나 fs를 전달한다.
  의존: 없음
- ID: ML-F-62 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/experiment.py:33 / 인용: "return {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__," / 설명: 신경망 학습(neural.py)의 실험 기록에도 torch·CUDA 버전이 없고 git_state는 --untracked-files=no라 추적되지 않은 소스를 dirty로 보지 않는다. 3-4행이 주장하는 재추적이 불가능하다. / 제안: torch·장치 정보를 기록하고 src의 미추적 파일을 dirty 판정에 포함한다.
  의존: 없음
- ID: ML-F-63 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/models.py:4 / 인용: "statistics (XᵀX, Xᵀy), so training is deterministic and resumable." / 설명: to_bytes/load(100-118행)는 W·config·n_frames만 저장하고 _xtx/_xty를 저장하지 않아 이어서 학습할 수 없다. / 제안: 누적 통계를 저장하거나 "resumable"을 삭제한다.
  의존: 없음
- ID: ML-F-64 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/__init__.py:5 / 인용: "numpy/scipy only (no deep-learning framework is available in this environment)." / 설명: 같은 패키지의 neural.py:25가 torch를 사용하므로 낡은 설명이다. / 제안: 설명을 갱신한다.
  의존: 없음
- ID: ML-F-65 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/calibration.py:115 / 인용: "hp, _ = np.histogram(p, bins=bins)" / 설명: 지정 구간 밖 표본이 버려져 재생성 분포의 큰 이탈이 KL에 반영되지 않는다(재현: 재생성 표본 90 %가 범위 밖이어도 KL=0.0). closed_loop_calibrate는 실측 최댓값 기준 구간을 쓰므로 수렴 판정이 거짓이 될 수 있다. / 제안: 양끝을 ±inf 구간으로 열거나 범위 밖 표본을 마지막 구간에 합산한다.
  의존: 없음
- ID: ML-F-66 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W300000/W3_requirements.md:37 / 인용: "RT60 분포가 측정 분포와 KL-divergence 0.1 이하로 일치해야 한다"" / 설명: KL 방향·구간 폭·평활화가 정의되지 않았고 코드도 8구간 자동 범위(calibration.py:114)와 0.2 s 폭 10구간(138행)을 섞어 쓴다. 0.2 s 구간에서는 한 구간 안의 서로 다른 분포도 KL=0.0이 되어(재현) 기준이 무의미하다. / 제안: 구간 경계·평활화·방향을 요구사항에 고정한다.
  의존: 없음
- ID: ML-F-67 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/calibration.py:104 / 인용: "return float(np.clip(0.161 * V / (S * rt60_s), 0.01, 0.99))" / 설명: 흡음률이 잘리면 실현 RT60이 목표와 달라지는데 planner.py:368은 자르기 전 목표값을 라벨로 기록한다. / 제안: 클리핑 여부와 실현 Sabine RT60을 함께 기록한다.
  의존: 없음
- ID: ML-F-68 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/adaptation.py:9 / 인용: "reports its BCE.  A value near ln 2 ≈ 0.693 means the domains are not" / 설명: 두 도메인 표본 수가 다르면 무정보 기준 BCE가 ln 2보다 작아 해석이 틀린다. 또 표준화 통계를 평가 절반까지 포함해 계산하고(76행) 행 단위 무작위 분할이라 "held-out"이 독립이 아니다. / 제안: 균형 표본·장면 단위 분할·학습 절반 통계로 계산한다.
  의존: 없음
- ID: ML-F-69 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W300000/W3_requirements.md:67 / 인용: "손실이 0.69 근방에서 횡보하고 유의미하게 0으로 떨어지지 않아야 한다"" / 설명: "근방"·"횡보"·"유의미"의 범위와 관측 구간이 없어 판정할 수 없다. / 제안: 수치 구간과 관측 에폭을 정한다.
  의존: 없음
- ID: ML-F-70 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W300000/W3_requirements.md:82 / 인용: "Factor attribution 테이블이 모든 요인 별 영향을 합리적으로 도출해야 한다"" / 설명: "합리적으로"는 검증할 수 없고, 같은 문서 48행의 "허용 가능한 범위"와 52행의 "일관되게"도 수치가 없다. / 제안: 요인 목록·신뢰구간·허용 왜곡의 수치 기준을 정한다.
  의존: 없음
- ID: ML-F-71 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_requirements.md:72 / 인용: "Clean Stem 오디오의 $>-40dB$ RMS 에너지 영역과" / 설명: −40 dB의 기준(절대 dBFS인지 최대 프레임 대비인지)과 프레임 길이가 없다. vad.py:4-5가 최대 프레임 RMS 대비 1 ms로 임의로 정했다. / 제안: 기준과 프레임 길이를 요구사항에 명시한다.
  의존: 없음
- ID: ML-F-72 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_requirements.md:50 / 인용: "목표(Target ratio)와의 오차범위 5% 미만 유지." / 설명: %p인지 상대 %인지, 장면별인지 누적인지 불명확하고 AC(54행)의 ± 5 %와 등호 처리도 다르다. 코드는 누적 5 %p 미만(publish.py:143)으로 해석했다. / 제안: "누적 5 %p 미만"으로 명시한다.
  의존: 없음
- ID: ML-F-73 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W300000/W3_assumptions_and_constraints.md:6 / 인용: "전체 학습 데이터의 5% 미만으로 극히 제한된다고 제약함." / 설명: 정답이 있는 실측 데이터 5 % 미만 제약과 REQ-301의 50/50 합성·실측 학습(W3_requirements.md:18), 참조가 있는 실측 장면으로 학습한 v3/v4-real 후보(traceability.yaml:37·46)가 충돌한다. 제약 변경 기록이 없다. / 제안: 제약을 갱신하거나 실측 비중별 결과를 구분해 판정한다.
  의존: reports/experiments/real_v4/model_real/experiment.json(학습 도메인 구성)
- ID: ML-F-74 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_requirements.md:34 / 인용: "given "Real-world benchmark suite (SNR 5dB, 30% 혼합발화 환경)"" / 설명: 판정에 쓴 실측 장면은 단일 화자 구간 두 개를 짧은 쪽 길이의 20~60 %로 겹쳐 만든 것(ami.py:209·242)이며 SNR 5 dB·30 % 조건을 만들거나 측정하지 않는다. 그런데도 traceability는 조건 차이 언급 없이 REQ-402를 met으로 기록한다. / 제안: 조건별 하위 집합을 구성해 판정하거나 조건 이탈을 상태에 명시한다.
  의존: 없음
- ID: ML-F-75 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_requirements.md:14 / 인용: "- **Outputs:** Evaluation Report mapping (SI-SDR, PESQ, STOI 등)." / 설명: PESQ·STOI 구현이 저장소 파이썬 코드에 없고, RTF 시험(test_evaluation.py:96-107)도 SI-SDR만 측정하면서 REQ-401 제약의 근거로 쓰인다. / 제안: PESQ/STOI를 구현해 RTF에 포함하거나 출력 목록에서 제외한다.
  의존: 없음
- ID: ML-F-76 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/training/neural.py:296 / 인용: "ck = torch.load(path, map_location="cpu", weights_only=False)" / 설명: 임의 코드 실행이 가능한 pickle 로드이며 experiment.json의 sha256과 대조하지 않는다. 저장 내용은 텐서와 기본형뿐이라 weights_only=True로 충분하다. / 제안: weights_only=True와 해시 검증을 적용한다.
  의존: 없음
### UNVERIFIABLE
- ID: ML-U-01 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/notsofar.py:94 / 확인에 필요한 정보: "NOTSOFAR participants consented to public release (corpus licence)" — 공개 논문(https://arxiv.org/html/2401.08887v1)과 GitHub README(https://github.com/microsoft/NOTSOFAR1-Challenge)에는 참가자 동의 서술이 없다. Microsoft의 동의 문서가 필요하다. (데이터 라이선스 CC BY 4.0은 README로 확인, CHiME-8 페이지 https://www.chimechallenge.org/challenges/chime8/task2/data 는 챌린지 전용이라고 적혀 있어 다운로드 시점 라이선스도 확인 필요)
- ID: ML-U-02 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/datatools/notsofar.py:10-12 / 확인에 필요한 정보: 중심 ch0, 반경 4.25 cm 가정. 파일이 "assumed"로 밝혔고 위 세 공개 출처에도 반경·채널 순서가 없어 값의 참·거짓을 확인할 수 없다. Yealink SmartVision 60 배열 규격이 필요하다.
- ID: ML-U-03 / 위치: C:/Users/user/AI_workspace/audioSeparation/configs/decision_rules.yaml:8-9 / 확인에 필요한 정보: "product owner (project user, chat approval)" 승인 및 2026-11-24 개정 승인. 승인 대화 기록이 필요하다.
- ID: ML-U-04 / 위치: C:/Users/user/AI_workspace/audioSeparation/configs/decision_rules.yaml:4 / 확인에 필요한 정보: "design 17" — cpWER 개정의 판단 근거 문서(매니페스트 외)가 필요하다.
- ID: ML-U-05 / 위치: C:/Users/user/AI_workspace/audioSeparation/configs/traceability.yaml:46 / 확인에 필요한 정보: blind5의 사전 등록 순서(선택·동결이 blind5 개봉보다 먼저였는지). preregistration.json·access_log.json의 작성 시각을 보증할 커밋 이력이 필요하다. (보고 수치 자체는 result.json과 일치함을 확인)
- ID: ML-U-06 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/training/calibration.py:9-10 / 확인에 필요한 정보: "medians 0.305 / 0.468 / 0.871 s" 튜닝 결과. 해당 실행 기록이 필요하다.
- ID: ML-U-07 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/training/train.py:4-6 / 확인에 필요한 정보: "a run is tied to an exact data version" — load_scene은 매니페스트의 fingerprint만 대조하고 release_manifest의 shard 해시는 보지 않는다. fingerprint가 파일 내용 해시를 포함하는지 W1 렌더러 설계가 필요하다.
- ID: ML-U-08 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/evaluation/asr.py:147 / 확인에 필요한 정보: "Rule fixed before evaluation (2026-11-22)" — 규칙 고정 시점을 보증할 커밋 또는 기록이 필요하다.
### 감사 커버리지
- 읽은 파일: 매니페스트 62개 전부(설정 3, 설계·요구 12, scripts 2, src 33, tests 12)
  - C:/Users/user/AI_workspace/audioSeparation/configs/decision_rules.yaml
  - C:/Users/user/AI_workspace/audioSeparation/configs/scenario_prior.yaml
  - C:/Users/user/AI_workspace/audioSeparation/configs/traceability.yaml
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W200000_Synthetic_Data_Generation_Design.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_assumptions_and_constraints.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_requirements.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W200000/W2_stage_diagnosis.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W300000/W300000_Synthetic_to_Real_Training_Design.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W300000/W3_assumptions_and_constraints.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W300000/W3_requirements.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W300000/W3_stage_diagnosis.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W400000_Downstream_Validation_Design.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_assumptions_and_constraints.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_requirements.md
  - C:/Users/user/AI_workspace/audioSeparation/design_md/W400000/W4_stage_diagnosis.md
  - C:/Users/user/AI_workspace/audioSeparation/scripts/import_external.py
  - C:/Users/user/AI_workspace/audioSeparation/scripts/make_dataset.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datagen/__init__.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datagen/assets.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datagen/external.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datagen/planner.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datagen/publish.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datatools/__init__.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datatools/ami.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datatools/loader.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datatools/metrics.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datatools/notsofar.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datatools/real_sessions.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datatools/splits.py
  - C:/Users/user/AI_workspace/audioSeparation/src/datatools/vad.py
  - C:/Users/user/AI_workspace/audioSeparation/src/evaluation/__init__.py
  - C:/Users/user/AI_workspace/audioSeparation/src/evaluation/ablation.py
  - C:/Users/user/AI_workspace/audioSeparation/src/evaluation/asr.py
  - C:/Users/user/AI_workspace/audioSeparation/src/evaluation/benchmark.py
  - C:/Users/user/AI_workspace/audioSeparation/src/evaluation/compare.py
  - C:/Users/user/AI_workspace/audioSeparation/src/evaluation/diarization.py
  - C:/Users/user/AI_workspace/audioSeparation/src/evaluation/gate.py
  - C:/Users/user/AI_workspace/audioSeparation/src/evaluation/localization.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/__init__.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/adaptation.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/augment.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/bss.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/calibration.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/curriculum.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/dsp.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/experiment.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/models.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/neural.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/systems.py
  - C:/Users/user/AI_workspace/audioSeparation/src/training/train.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/integration/test_datagen.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/integration/test_training_pipeline.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_blind2.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_cpwer.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_datatools.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_domain_gap.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_evaluation.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_external_data.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_neural.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_notsofar.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_real_sessions.py
  - C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_v3.py
- 못 읽은 파일과 사유: 없음
- 매니페스트 외 보조 확인(참조 실재·인용 수치 대조, 읽기 전용): traceability.yaml의 시험·증거 경로 전수 존재 확인(누락 0), 요구사항 문서의 Tests/Evidence 경로 32개(존재 0), reports/experiments/blind5_notsofar/result.json 수치 대조, src/simulator의 vad_segments 사용 위치, scripts/run_real_data_experiments.py의 호출 관계
- "재현" 표기는 저장소를 바꾸지 않는 읽기 전용 파이썬 호출로 확인한 값이다. 전체 시험 모음은 실행하지 않았다.
- 웹 대조(불일치 없음): DEMAND CC BY-SA 3.0 https://zenodo.org/records/1227121 · HUTUBS CC BY 4.0/DOI https://core.ac.uk/download/199376956.pdf (검색 결과 기준) · AMI 8채널 원형 10 cm 배열(에든버러·Idiap; TNO는 8채널 원형이나 반경은 출처에 없음) https://groups.inf.ed.ac.uk/ami/corpus/meetingrooms.shtml · NOTSOFAR-1 화자 별칭의 회의 간 동일성 https://www.chimechallenge.org/challenges/chime8/task2/data
