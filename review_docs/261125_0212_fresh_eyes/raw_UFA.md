### 발견
- ID: UFA-F-01 / 축: 환각 / 심각도: CRITICAL
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:453 / 인용: "abbreviated here for brevity — full I/O contracts in uf_detail_motion.md" / 설명: 계약 생략의 근거로 든 uf_detail_motion.md가 저장소 파일시스템과 git 전체 이력(`git log --all`) 어디에도 없다. 그 결과 IF-W132·W133·W134의 UF 계약은 uf.md에도 없다(존재하지 않는 근거의 인용). / 제안: 해당 문서를 작성하거나, 인용을 지우고 W131~W134 UF 계약을 uf.md에 직접 적는다.
  의존: 없음
- ID: UFA-F-02 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w123_occlusion.py:378 / 인용: "band_loss = max(0.0, occ_loss + diff_gain)  # diff_gain is negative" / 설명: Maekawa 감쇠를 차폐 손실에서 빼므로 주파수가 높을수록 손실이 작아져 Maekawa(10log10(3+20N), N∝f)와 추세가 반대다. 실측: 벽 중심이 0.6 m 벗어난 경우 125 Hz 12.95 dB → 4 kHz 1.60 dB (웹 대조: https://strutt.arup.com/help/Environmental_Noise/EnviroBarrierAtten.htm, N_F=2δ/λ로 감쇠가 주파수에 따라 증가). / 제안: 대역 손실을 -maekawa_gain(상한 20 dB)으로 정의하거나 회절·투과 경로의 에너지 합으로 결합식을 다시 세운다.
  의존: 없음
- ID: UFA-F-03 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w123_occlusion.py:374 / 인용: "edge_pos = np.asarray(obj.position, dtype=np.float64)" / 설명: 회절 모서리 대신 물체 중심을 쓰므로 물체가 가시선 정중앙을 막으면 N=0, gain 0이 되어 전 대역 20 dB 평탄(실측 [20,20,20,20,20,20])이 되고 주파수 의존성이 사라진다. REQ-W13의 '해석적 Maekawa ±3 dB' 기준을 이 경로로는 검증할 수 없다. / 제안: 가시선을 막는 AABB의 실제 모서리 중 최소 우회 경로를 edge로 사용한다.
  의존: 없음
- ID: UFA-F-04 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w123_occlusion.py:379 / 인용: "loss_db_per_band[bi] += band_loss" / 설명: 물체별 손실을 상한 없이 누적하여 설계의 loss ∈ [0, 20] dB(if_list.md:100, requirements.md:200)를 위반한다. 실측: 벽 3개에서 대역별·총 손실 60 dB. / 제안: 누적 후 대역별로 0~20 dB 클램프를 적용한다.
  의존: 없음
- ID: UFA-F-05 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w123_occlusion.py:196 / 인용: "fraction = min(shadow_area / ref_area, 1.0)" / 설명: 비율이 물체 자신의 투영면적/자신의 최대면적이라 가시선과의 상대 위치를 전혀 쓰지 않아 uf.md:370의 '부분 차폐→비례, 무차폐→0 dB'가 구현되지 않았다. 실측: 경로에서 수십 m 떨어진 물체도 20 dB, 0.5 m와 3 m 정사각 패널이 모두 20 dB. / 제안: 가시선(또는 프레넬대) 단면에 대한 차폐 비율로 다시 정의하고 비교차 시 0을 반환한다.
  의존: 없음
- ID: UFA-F-06 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:369 / 인용: "Compute geometric shadow depth (fraction of obstacle cross-section in line of sight); map to dB loss 0–20 dB linear interpolation." / 설명: 선분은 단면적이 0이라 '가시선 내 물체 단면 비율'의 분모·분자가 정의되지 않으며, 이 손실과 UF-W123-03 Maekawa 손실의 결합 규칙도 문서에 없다. 또 AM-03 'Maekawa knife-edge approximation only (V1)'과 다른 주파수 무관 모델을 추가한다. / 제안: 비율의 기하 정의와 두 모델의 결합식을 명시하고 AM-03과 맞춘다.
  의존: 없음
- ID: UFA-F-07 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w123_occlusion.py:299 / 인용: "if max_disp <= threshold_m:" / 설명: uf.md:394의 'threshold=0 → always re-evaluate'를 위반한다(실측: 변위 0, threshold 0 → updated=False). 'First call → always evaluate'도 prev_result=None에서 AttributeError로 실패하며 두 엣지 케이스 모두 테스트가 없다. / 제안: threshold 0과 prev_result None을 강제 재평가로 분기하고 테스트를 추가한다.
  의존: 없음
- ID: UFA-F-08 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:382 / 인용: "N < 0 (source in diffraction shadow) → gain = 0 dB" / 설명: 관례상 N<0은 그림자 영역이 아니라 조명 영역이므로 설명이 반대다. 또 코드의 delta=d1+d2-d는 삼각부등식상 음수가 될 수 없어 이 분기가 도달 불가이고 N→0+에서 −4.8 dB, N=0에서 0 dB로 불연속이다. / 제안: 부호 규약(가시선 통과 여부)을 정의하고 N=0 근방 처리를 명시한다.
  의존: 없음
- ID: UFA-F-09 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w123_occlusion.py:289 / 인용: "assert occ.loss_db >= 0.0" / 설명: docstring은 'loss_db > 0'을 검증한다고 하나 단언은 0도 통과시키는 공허 조건이다. test_large_obstacle_more_loss(:133, `>=`)도 실제로는 두 물체 모두 20 dB라 '큰 물체가 더 큰 손실'을 검증하지 못한다. / 제안: 엄격 부등식과 서로 다른 기대값으로 바꾼다.
  의존: 없음
- ID: UFA-F-10 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:393 / 인용: "right_delay = max(0.0,  itd_samples)   # lead when positive az (source right)" / 설명: 양의 방위(오른쪽 음원)에서 오른쪽 귀 필터를 '지연'시켜 ITD가 반대다(실측 az=+90°, fs=16k: 피크 L=63, R=74 표본). 같은 함수의 ILD는 오른쪽을 키우므로(L 0.50, R 1.86) ITD와 ILD가 서로 모순된다. / 제안: left_delay와 right_delay의 부호를 교환하고 근접 귀 선행 테스트를 추가한다.
  의존: 없음
- ID: UFA-F-11 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w121_direct_path.py:227 / 인용: "az = math.atan2(float(direction[0]), float(direction[2]))" / 설명: 오른손 Y-up에서 +Z를 바라보면 오른쪽은 forward×up = z×y = −x인데 코드와 테스트는 +X를 '오른쪽(+90°)'으로 정의해 IF-W114 'Right-hand coordinate system, Y-up'과 손잡이가 모순되고 좌우가 거울상이 된다. requirements.md:44와 uf.md:277에는 방위각 0축·부호가 아예 정의되지 않았다. / 제안: 전방을 −Z로 하거나 az=atan2(−x, z)로 바꾸고 0축·양의 방향을 설계에 명시한다.
  의존: 없음
- ID: UFA-F-12 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:208 / 인용: "tail_onset_amp = 0.1 * level_scale * direct_amplitude * math.exp(-6.9 * t_mix_s / rt60_estimate)" / 설명: direct_amplitude가 차폐 이득을 포함하므로 잔향 꼬리까지 감쇠되어 uf.md:409 'apply occlusion loss to direct path'를 위반한다. 실측: 20 dB 차폐에서 꼬리 에너지 0.830→0.0083, DRR은 −5.21 dB로 불변. / 제안: 꼬리 기준 진폭을 차폐 전 값(또는 확산장 레벨)으로 분리한다.
  의존: 없음
- ID: UFA-F-13 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:91 / 인용: "anchored so that it would have started at ``0.1 * direct amplitude`` at" / 설명: 계수 0.1의 근거·출처가 없고 직접음에 비례시켜 확산장이 거리 불변이라는 물리와 달리 1~16 m 전 구간에서 DRR이 −5.21 dB로 고정된다(실측). 설계(uf.md)에도 이 규칙이 없다. / 제안: 방 체적·흡음 기반 확산장 에너지로 꼬리 레벨을 산정하고 근거를 설계에 기록한다.
  의존: 없음
- ID: UFA-F-14 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w122_reverberation.py:251 / 인용: "noise = rng.standard_normal(tail_len, dtype=np.float32)" / 설명: 표본당 분산이 fs와 무관하게 고정되어 꼬리 총에너지가 fs에 비례한다. 동일 장면의 실측 DRR이 8k −2.15, 16k −5.21, 48k −10.10 dB로 달라진다. / 제안: 꼬리 진폭을 1/sqrt(fs)로 정규화하거나 에너지 목표로 스케일한다.
  의존: 없음
- ID: UFA-F-15 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:224 / 인용: "except Exception: ⏎         rt60_measured = rt60_estimate" / 설명: 측정 실패·비유한 시 목표(추정)값을 표시 없이 rt60_measured_s에 기록하므로 '측정값' 필드가 측정이 아닌 값이 될 수 있다(REQ-W11의 measured RT60 대조 무력화). / 제안: NaN/플래그를 기록하거나 예외를 전파한다.
  의존: 없음
- ID: UFA-F-16 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:228 / 인용: "hw = FRACTIONAL_HALF_WIDTH if fractional_delay else 1" / 설명: path_response가 FIR을 반환하면 직접음이 수십~백여 탭에 퍼지는데 창은 ±1표본이라 직접음 에너지가 잔향으로 집계된다. 실측: 무향·반사 없음 + 합성 HRTF FIR(129탭)에서 DRR −24.9 dB. / 제안: 직접음 기여를 별도 누산하거나 FIR 길이만큼 창을 넓힌다.
  의존: 없음
- ID: UFA-F-17 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:298 / 인용: "sos.append(sp_signal.butter(order // 2, [lo / nyq, hi / nyq], btype="bandpass", output="sos"))" / 설명: 대역 합이 전대역 통과가 아니어서 6대역이 동일해도 합 응답이 교차점에서 깊은 노치를 가진다(실측 최소 −24.9 dB @342 Hz, 354 Hz −19.0, 707 Hz −16.5, 1414 Hz −19.2 dB; 16k/48k 공통). compose_band_rir의 잔향 스펙트럼이 왜곡되며 설계 계약도 매니페스트 단위 테스트도 없다. / 제안: 완전복원(Linkwitz-Riley 위상 보정 또는 상보 FIR) 필터뱅크로 바꾸고 합 응답 테스트를 둔다.
  의존: 없음
- ID: UFA-F-18 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:622 / 인용: "out = sp_signal.fftconvolve(x, h_d, mode="same")" / 설명: scipy 'same'은 full 결과의 중앙을 잘라 인과 RIR에서 앞 (N_rir−1)/2 표본(직접음 포함)을 잃고 시간이 앞당겨진다. 실측: 500탭 Dirac RIR의 출력이 source[249]부터 시작하며 테스트는 길이만 확인한다. / 제안: full[:len(source)]로 정의하고 Dirac 항등 테스트를 추가한다.
  의존: 없음
- ID: UFA-F-19 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:494 / 인용: "use_synthetic: ⏎         # STUB: replace with CIPIC database loader" / 설명: AM-04/UF-W124-02가 요구하는 CIPIC DB, 구면 보간, subject_id 미존재 KeyError, 격자 밖 DOA 경고가 모두 미구현이다(합성 HRTF·bilinear·무음 clip, subject_id는 메타데이터로만 저장). 실제로는 합성값인데 BRIR.subject_id가 피험자 번호처럼 기록된다. / 제안: 설계를 합성 HRTF로 명시하거나 로더·KeyError·경고를 구현하고 합성 여부를 기록한다.
  의존: 없음
- ID: UFA-F-20 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:433 / 인용: "For large phase differences, apply time-warped interpolation." / 설명: interpolate_rir_segment(w124:565)는 선형 보간만 수행하며 시간 왜곡 경로가 없다. '큰 위상차'의 임계값도 정의되지 않았다. / 제안: 구현하거나 문장을 삭제하고, 남긴다면 임계값을 수치화한다.
  의존: 없음
- ID: UFA-F-21 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:410 / 인용: "All image sources outside RIR window → ISM order may be too low; warn if DRR < −10 dB" / 설명: generate_static_rir에 두 경고가 모두 없고 테스트도 없다(실측 DRR −13.2, −17.5 dB에서도 설계된 경고 경로 부재). / 제안: 경고를 구현하고 테스트하거나 엣지 케이스를 제거한다.
  의존: 없음
- ID: UFA-F-22 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:407 / 인용: "Input: `direct`: DirectPath; `reflections`: ImageSources; `late_tail`: float[N]; `occlusion`: OcclusionResult; `Fs`: int" / 설명: ImageSource에는 절대 위치만 있어 mic_pos·c 없이는 지연을 계산할 수 없으므로 계약이 불충분하고, 코드는 late_tail 대신 ReflectionData/LateReverbSpec과 13개 인자를 받는다. fractional_delay·path_response·tail_gain·include_direct·compose_band_rir·level_scale은 설계에 전혀 없다. / 제안: UF-W124-01 계약을 실제 시그니처로 갱신하고 추가 함수의 UF를 등재한다.
  의존: 없음
- ID: UFA-F-23 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:135 / 인용: "direct_amplitude = float(direct_path.attenuation_linear) * occ_gain" / 설명: DirectPath.air_atten_db·doppler_factor와 OcclusionResult.loss_db_per_band가 RIR 합성(w124) 어디에도 쓰이지 않아 AM-05(주파수별 공기 흡음)와 REQ-W13(옥타브 대역별 차폐)이 파형에 반영되지 않는다. 차폐는 6대역 평균 스칼라로만 적용된다. / 제안: 대역별 손실·공기 흡음을 경로 필터로 적용하거나 V1 제외를 설계에 명시한다.
  의존: 매니페스트 밖 렌더러의 추가 적용 여부는 판정 전제가 아님(함수 자체 기준)
- ID: UFA-F-24 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w124_rir_rendering.py:169 / 인용: "assert rir.drr_db > 30.0, (" / 설명: REQ-W04 수락 기준은 DRR > 40 dB인데 30 dB로 완화했고 α=1.0 무향 설정도 쓰지 않는다. mixing_time 500 ms로 꼬리가 RIR 길이 밖이 되어 실측 비영 표본 1개·DRR 상한 60 dB로 항상 통과하는 공허 테스트다. / 제안: anechoic 재질+ISM+꼬리로 구성한 RIR에 >40 dB를 단언한다.
  의존: 없음
- ID: UFA-F-25 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w124_rir_rendering.py:401 / 인용: "source = np.random.default_rng(3).standard_normal(512).astype(np.float32)" / 설명: OLA 블록은 2048(w124:46)인데 입력이 512라 블록이 한 번만 돌아 overlap-add 경로가 검증되지 않는다. 다른 OLA 테스트(:394, 1000표본)도 동일하다. / 제안: 입력을 2048의 2배 이상으로 늘린다.
  의존: 없음
- ID: UFA-F-26 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w121_direct_path.py:134 / 인용: "return float(min(max(attenuation, 0.0), 1.0))" / 설명: 유효 거리 0.1~1 m(AC-08)에서 감쇠를 1.0으로 잘라 REQ-W03 역거리 법칙과 어긋난다(0.1 m에서 10 대신 1, −20 dB). 반사 경로는 gain/dist로 미클램프라(w122:197) 한 RIR 안에서 실측 직접음 0.3 m=1.0 < 1차 반사 1.414로 역전된다. / 제안: 근접 하한을 0.1 m로 두고 1.0 상한을 없애 직접·반사를 같은 식으로 맞춘다.
  의존: 없음
- ID: UFA-F-27 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:265 / 인용: "A = ref_distance / max(distance, 0.01). Clamped to [0,1] for near-field safety." / 설명: 기본 ref=1 m에서 [0,1] 클램프가 1 m 이내를 모두 1로 만들어 0.01 m 하한과 'distance=0 → clamp to 0.01 m' 엣지 케이스가 사문이다. / 제안: 두 규칙 중 하나만 남긴다.
  의존: 없음
- ID: UFA-F-28 / 축: 환각 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w121_direct_path.py:35 / 인용: "# ISO 9613-1 air absorption coefficients (dB/m) at octave band centres" / 설명: 온·습도 조건 없이 ISO 값이라 하지만 250 Hz 0.6·500 Hz 1.4 dB/km는 공개 값(10°C/70% 1.0·1.9, 20°C/70% 1.1·2.8, 15°C/50% 1.2·2.2)과 약 2배 차이다. ISO 9613-1 식을 −20~50°C, RH 10~100%로 전수 계산해도 일치 조건이 없고(최선 −1.5°C/99%에서도 최대 약 20% 오차), 대조 URL: https://www.sciencedirect.com/topics/engineering/atmospheric-absorption , https://webstore.ansi.org/preview-pages/ISO/preview_ISO+9613-1-1993.pdf / 제안: T·RH를 명시하고 식으로 재계산한 값으로 교체한다.
  의존: 없음
- ID: UFA-F-29 / 축: 억지 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w121_direct_path.py:192 / 인용: "d=10 m, f=1000 Hz → air_atten_db ≈ 0.038 dB (ISO 9613-1)." / 설명: 기대값이 구현 상수표(0.0038 dB/m)를 되풀이한 순환 검증이라 ISO 값과의 일치를 증명하지 못한다. / 제안: 독립 출처의 T·RH 명시 값으로 대조한다.
  의존: 없음
- ID: UFA-F-30 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:44 / 인용: "delay quantized to 1/Fs resolution" / 설명: 같은 REQ의 '2-mic TDOA angular error < 1°'(:48)와 모순된다: 16 kHz 1표본=2.14 cm 경로차로 5 cm 간격 정면 부근에서 약 25°에 해당하며 w124:110도 'one sample is several degrees'라고 인정한다. 또 코드 delay_s는 양자화되지 않는다(IF-W121 'delay quantized to 1/Fs'와 불일치). / 제안: 분수 지연을 기본으로 하거나 각도 기준에 간격·Fs·양자화 조건을 명시한다.
  의존: 없음
- ID: UFA-F-31 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:48 / 인용: "Given 10,000 random source-mic pairs, When TDOA computed for 2-mic array, Then angular error < 1° at SNR ≥ 20 dB" / 설명: 마이크 간격·Fs·추정기·신호·끝방향 제외 여부·통계량(최대/평균)이 없어 판정할 수 없고, 직접경로 UF에는 SNR을 만드는 잡음 입력이 없다. 매니페스트 단위 테스트에도 이 기준이 없다. / 제안: 조건과 통계량을 명시하고 테스트를 연결한다.
  의존: 없음
- ID: UFA-F-32 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:289 / 인용: "Doppler = (c+v_obs)/(c−v_src)" / 설명: 입력 계약은 음원 방사속도 하나뿐이라 v_obs가 정의되지 않으며 코드는 c/(c−v_r)이다(w121:300). v>c이면 실측 doppler −6.0으로 docstring의 '> 0'과 'equals or exceeds' 예외 설명을 위반한다. / 제안: 식을 코드와 맞추고 v_r>=c를 예외로 처리한다.
  의존: 없음
- ID: UFA-F-33 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:278 / 인용: "src and mic co-located → raise PositionError" / 설명: 코드는 ValueError를 던지고(w121:213) PositionError 타입은 정의되지 않았다. 범위 표기 (−π/2, π/2]·(−π, π]도 asin/atan2의 폐구간 반환(−π/2, −π 포함)과 다르다. / 제안: 예외 타입과 범위 표기를 일치시킨다.
  의존: 없음
- ID: UFA-F-34 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w122_reverberation.py:334 / 인용: "band_sig_shaped = band_sig * decay" / 설명: 이미 감쇠 중인 RIR에 목표 감쇠를 다시 곱해 1/T=1/T_base+1/T_target이 되므로 docstring 'each band has the requested RT60'이 거짓이다(실측: base 0.5 s·target 0.5 s → 0.251 s). 테스트는 길이·유한성만 본다. / 제안: 감쇠비 exp(−6.9t(1/T_target−1/T_base))로 보정하고 대역 RT60 테스트를 둔다.
  의존: 없음
- ID: UFA-F-35 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w122_reverberation.py:341 / 인용: "output /= peak" / 설명: 피크를 항상 1로 정규화해 절대 레벨(1/r, DRR 기준)이 소실된다(실측: 입력을 1e−3배 해도 출력 피크 1.0). I/O 계약의 octave_centers 입력도 없고 5.66 kHz 초과·88 Hz 미만 성분이 제거된다. / 제안: 정규화를 제거하고 계약·대역 범위를 일치시킨다.
  의존: 없음
- ID: UFA-F-36 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w122_reverberation.py:398 / 인용: "idx_60 = np.searchsorted(-edc_db, 60.0)  # first index where edc_db <= -60" / 설명: 절단된 RIR의 EDC는 끝에서 인위적으로 −60 dB 아래로 떨어져 '짧으면 T20 외삽'(uf.md:342)이 발동하지 않고 RT60이 RIR 길이로 포화된다. 실측: RT60=5 s, 4 s RIR(16k·48k) → 3.98 s, 경고 0건. / 제안: −5~−25/−35 dB 구간 회귀와 절단 보상을 기본으로 사용한다.
  의존: 없음
- ID: UFA-F-37 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w122_reverberation.py:415 / 인용: "# RIR too short: extrapolate from −5 to −20 dB (T20 method)" / 설명: T20은 −5~−25 dB 구간(×3)인데 코드는 −5~−20 dB(×4, 즉 T15)이고 docstring은 'slope * 3'이라 서로 다르다. idx_20>=N 분기에서는 전체 구간을 실제 감쇠량과 무관하게 15 dB로 가정해 ×4 한다. / 제안: 구간·배수·명칭을 일치시키고 실제 dB 차로 외삽한다.
  의존: 없음
- ID: UFA-F-38 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:337 / 인용: "Adjust ISM/tail parameters so the final RIR matches a target RT60." / 설명: Goal은 '조정'이지만 Algorithm과 fit_rt60은 측정·편차 보고만 하며, 엣지 케이스 'Energy decays faster than target → adjust late tail amplitude'(:342)는 미구현이다. / 제안: Goal을 측정으로 고치거나 적합 루프를 구현한다.
  의존: 없음
- ID: UFA-F-39 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:318 / 인용: "RT60=0 → empty tail; mixing_time > RIR duration → warn" / 설명: rt60_s=0, mixing_time 0에서 ZeroDivisionError가 나고(실측, w122:256) 아니면 길이 1 배열을 반환하며, mixing_time이 RIR보다 길어도 경고가 없다(실측 0건). 두 경우 모두 테스트가 없다. / 제안: rt60<=0 조기 반환과 경고를 구현·테스트한다.
  의존: 없음
- ID: UFA-F-40 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:306 / 인용: "ISM_order > 7 for large room → warn about runtime; degenerate room (zero-size wall) → error" / 설명: 실측: 30×30×5 m·order 10에서 경고 0건, L=0인 방에서 오류 없이 이미지 6개를 반환한다. 범위 밖 order도 무음 clip된다(w122:117). / 제안: 입력 검증과 경고를 추가한다.
  의존: 없음
- ID: UFA-F-41 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:41 / 인용: "Image Source Method (ISM) for shoebox; ray tracing for custom mesh" / 설명: w122에는 ray tracing이 없고 MeshRoom에는 surfaces/surface_ids가 없어(types.py:61-68) 재질 할당·반사 계산이 불가능하다. IF-W111 출력 'RoomGeometry {surfaces, bounding_box, volume}'과 REQ-W01 room type 'mesh'도 충족되지 않는다. / 제안: mesh를 V1 범위에서 제외하거나 표면 모델·반사 경로를 구현한다.
  의존: 없음
- ID: UFA-F-42 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:13 / 인용: "| AC-04 | RT60 range | 0.05 s – 5.0 s |" / 설명: RIR 상한 4.0 s(AC-05)로 RT60 5 s는 끝에서 −48 dB에 그쳐 REQ-W04 'energy must decay ≥ 60 dB'와 IF-W122 'energy < −60 dB at RIR end'를 동시에 만족할 수 없다. / 제안: RT60 상한을 4 s 이하로 낮추거나 감쇠 요건을 조건부로 바꾼다.
  의존: 없음
- ID: UFA-F-43 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:14 / 인용: "max(3×RT60, 0.5 s), capped 4.0 s | Energy cutoff at −60 dB" / 설명: 3×RT60은 −180 dB 지점이라 근거 'Energy cutoff at −60 dB'가 규칙을 설명하지 못한다. / 제안: 배수의 실제 근거를 적는다.
  의존: 없음
- ID: UFA-F-44 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:62 / 인용: "Given shoebox with known Sabine RT60 = 0.5 s, When RIR is generated (ISM order 7), Then measured RT60 (from energy decay) is within ±10% of 0.5 s" / 설명: 5×4×3 m에서 Sabine 0.5 s(α≈0.206)이면 Eyring 예측은 0.447 s(−10.7%)라 물리적으로 타당한 ISM이 기준을 벗어날 수 있고, REQ-W02는 'Sabine/Eyring ±15%'로 기준도 다르다. 측정법(T20/T30/EDC 구간)도 미정이며 order 7+꼬리(mixing 30 ms, level_scale=√(1−α)) 실측은 0.438 s(−12.3%)였다. / 제안: 기준 모델과 측정 구간을 하나로 고정하고 허용오차를 재산정한다.
  의존: 없음
- ID: UFA-F-45 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w122_reverberation.py:253 / 인용: "# Energy decays as exp(-6.9 * t / RT60) → amplitude as exp(-3.45 * t / RT60)" / 설명: 코드(:256)는 진폭에 exp(−6.9t/RT60)을 적용하며 그것이 60 dB 정의에 맞으므로 주석이 틀렸다(다음 줄의 e^(−ln10^6·t/T)와도 모순). / 제안: 주석을 '진폭 exp(−6.9t/RT60)'로 고친다.
  의존: 없음
- ID: UFA-F-46 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w122_reverberation.py:55 / 인용: "This matches ``_wall_hits`` (n > 0 hits the" / 설명: _wall_hits는 존재하지 않고(실제 중첩 함수 _hits) _reflect_coord 자체도 호출되지 않는 중복 구현이다. / 제안: 사문 함수를 제거하고 참조를 고친다.
  의존: 없음
- ID: UFA-F-47 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w122_reverberation.py:58 / 인용: "The Allen-Berkley enumeration for order=1 iterates (nx,ny,nz) in" / 설명: '26개까지 가능'이라는 docstring은 order<=ism_order로 거르는 현재 코드(w122:165, 정확히 6개)와 맞지 않는 낡은 설명이다. test_uniform_alpha_equals_none(:113)은 이득이 아닌 개수만 비교해 α 동일성을 검증하지 못한다. / 제안: docstring을 갱신하고 path_gain을 비교한다.
  의존: 없음
- ID: UFA-F-48 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:541 / 인용: "All surfaces fully absorbing (α=1) → RT60=0 (anechoic, valid)" / 설명: Algorithm의 Sabine 식은 α=1에서 0.161V/S>0(5×4×3 m면 0.103 s)이며 0이 되는 것은 Eyring이다. AC-04 하한 0.05 s와 비교하면 RT60=0은 '범위 밖'이기도 하다. / 제안: Eyring을 쓰거나 무향 특례를 명시한다.
  의존: 없음
- ID: UFA-F-49 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:31 / 인용: "Given a concrete material (α ≈ 0.02 at 500 Hz)" / 설명: 코드 기본 concrete의 500 Hz α는 0.03(w112:36)이고 테스트도 0.03을 쓴다. Sabine RT60이 1.5배 달라지는 수치 표류다. / 제안: 한쪽으로 통일한다.
  의존: 없음
- ID: UFA-F-50 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:27 / 인용: "scattering coefficients σ[6] (float, 0–1)" / 설명: σ는 저장·직렬화만 되고 w122/w124 어디에서도 쓰이지 않으며 수락 기준도 없다. / 제안: 효과와 수락 기준을 정의하거나 V1 제외로 명시한다.
  의존: 없음
- ID: UFA-F-51 / 축: 환각 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:19 / 인용: "Standard ISO 354 measurement bands" / 설명: ISO 354:2003은 1/3옥타브 100~5000 Hz 대역을 규정하므로 '옥타브 125–4000 Hz'를 ISO 354 측정 대역이라 한 것은 공개 내용과 다르다(https://webstore.ansi.org/preview-pages/ISO/preview_ISO+354-2003.pdf 검색 결과). / 제안: 1/3옥타브에서 옥타브로 집계한 관례(예: ISO 11654)로 근거를 바로잡는다.
  의존: 없음
- ID: UFA-F-52 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w111_room_geometry.py:363 / 인용: "min_corner = np.min(room.vertices, axis=0).astype(np.float64)" / 설명: uf.md:53은 mesh 체적을 발산정리로 구하라 하지만 코드는 AABB 부피로 10/5000 m³를 판정한다(실측 사면체 27.0 vs 참값 4.5 m³). 테스트는 모서리만 확인한다. / 제안: 부호 있는 사면체 합으로 체적을 계산해 별도 필드로 반환한다.
  의존: 없음
- ID: UFA-F-53 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w111_room_geometry.py:95 / 인용: "surfaces = _build_shoebox_surfaces(L, W, H)" / 설명: hall의 arch_height는 dict에 저장만 되고 표면·체적·AABB에 반영되지 않는다(15×8×5, arch 9 → 체적 600 m³, 높이 5). 설계에도 corridor/hall 기하가 없다. / 제안: arch를 구현하거나 파라미터를 거부한다.
  의존: 없음
- ID: UFA-F-54 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:30 / 인용: "empty file → raise IOError; non-triangulated → auto-triangulate with warning" / 설명: import_mesh_geometry에는 빈 파일 검사와 삼각화 경고가 없고 선언 테스트 test_mesh_import도 없다. 매니페스트 단위 테스트는 이 함수를 import조차 하지 않아 REQ-W01 '비폐쇄 mesh 차단' 기준이 미검증이다. / 제안: 엣지 케이스 구현과 mesh 테스트를 추가한다.
  의존: 없음
- ID: UFA-F-55 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w111_room_geometry.py:77 / 인용: "if val < 0.5:" / 설명: AC-03은 각 변 1–30 m인데 하한 0.5 m, 상한 없음이라(테스트는 L=50 m를 정상 생성) 설계 문서 간(uf.md:18 vs AC-03)·코드 간 범위가 표류한다. / 제안: 범위와 위반 처리(경고/오류)를 하나로 정한다.
  의존: 없음
- ID: UFA-F-56 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:54 / 인용: "Volume < 10 m³ → warning; volume > 5000 m³ → warning" / 설명: REQ-W01/AC-02는 10–5000 m³를 제약이라 하고 IF-W111은 Constraint로 적지만 UF와 코드는 경고만 하므로 위반 시 차단 여부의 책임 소재가 불명확하다. / 제안: 차단 주체(W111/W151/W155)를 명시한다.
  의존: 없음
- ID: UFA-F-57 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:70 / 인용: "any α > 1 → clamp and warn" / 설명: register()는 무음 clip이며(w112:145) 실측 경고 0건이다. 테스트도 경고를 확인하지 않는다. / 제안: 클램프 시 UserWarning을 추가하고 테스트한다.
  의존: 없음
- ID: UFA-F-58 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:82 / 인용: "Unknown surface_id → KeyError" / 설명: 코드는 미할당 surface를 경고 없이 default로 채우고 material_assignments의 오타 surface_id는 무시한다(실측 {'flor':'carpet'} → floor=default, 경고 0). 테스트(test_w112:280)가 설계와 반대 동작을 고정한다. / 제안: KeyError를 구현하거나 설계를 default 폴백+경고로 바꾼다.
  의존: 없음
- ID: UFA-F-59 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:92 / 인용: "MaterialSpec with α_i ∈ [max(0, α_i−3σ), min(1, α_i+3σ)]" / 설명: 코드는 [0,1]만 clip하고 3σ 절단을 하지 않아 계약을 어긴다(실측 1000시드×6대역 중 13건 초과). σ=0에서 'unchanged'도 이름이 _varied로 바뀌고 seed 기본값 42가 명시 요구를 우회한다. / 제안: 3σ clip을 적용하고 seed를 필수 인자로 한다.
  의존: 없음
- ID: UFA-F-60 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w112_material.py:180 / 인용: "def test_whitespace_only_name_raises(self, db):" / 설명: 이름은 공백 이름 거부 검증이지만 실제 입력은 빈 문자열 ""이라 앞 테스트의 중복이며 공백 이름은 검증되지 않는다(본문 주석에 자인). / 제안: "   "를 넣어 동작을 확정하거나 테스트를 삭제한다.
  의존: 없음
- ID: UFA-F-61 / 축: 억지 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w112_material.py:35 / 인용: "_STANDARD_MATERIALS: dict = {" / 설명: 재질 흡음계수 8종의 출처·측정 조건이 코드와 설계 어디에도 없고 σ 0.05도 근거가 없다. / 제안: 출처를 주석에 기록한다.
  의존: 없음
- ID: UFA-F-62 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:58 / 인용: "6 ISO octave bands minimum" / 설명: '최소 6'이지만 MaterialSpec은 정확히 6개만 허용한다(types.py:106). 검증도 assert라 -O에서 사라지고 α 범위는 생성자에서 검사하지 않는다. / 제안: '정확히 6'으로 고치고 ValueError로 검증한다.
  의존: 없음
- ID: UFA-F-63 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w113_obstacle.py:128 / 인용: "candidate_pos = rng.uniform(lo, hi)" / 설명: Y축도 벽 여유 0.3 m 안에서 균등 추출해 의자·탁자가 공중에 뜬다(실측 바닥면 높이 0.30~1.94 m, 평균 1.06 m). 바닥에 서는 경우는 너무 큰 물체뿐이다. / 제안: 기본을 바닥 거치로 하고 천장·벽걸이는 타입으로 구분한다.
  의존: 없음
- ID: UFA-F-64 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w113_obstacle.py:140 / 인용: "if not _overlaps_any(candidate, layout):" / 설명: 배치는 여유 0으로 겹침만 보지만 check_collisions 기본은 물체 간 0.3 m라 배치 결과가 자체 검증을 위반한다(실측 7물체 200시드 중 81시드, 테스트 fixture 3물체도 19시드). 테스트는 통과하는 seed=0만 쓴다. / 제안: 배치에 동일 여유를 적용하고 다중 시드로 검증한다.
  의존: 없음
- ID: UFA-F-65 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:145 / 인용: "return AABB(self.position - half, self.position + half)" / 설명: rotation_y를 무작위로 부여하면서(w113:129) AABB는 회전을 무시하므로 충돌·벽 여유·가시선 판정이 실제 자세와 다르다. / 제안: 회전 포함 외접 AABB 또는 OBB를 사용하거나 회전을 제거한다.
  의존: 없음
- ID: UFA-F-66 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w113_obstacle.py:85 / 인용: "if spec.position is not None:" / 설명: 명시 위치는 방 안·충돌·여유 검사를 모두 건너뛴다(실측 10 m 방에 x=50 m 배치, 경고 0). IF-W113 'No inter-object collision; min 0.3 m clearance'를 무력화하고 이 입력은 설계 ObjectSpec에 없다. / 제안: 명시 위치에도 검사를 적용하고 계약에 등재한다.
  의존: 없음
- ID: UFA-F-67 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:122 / 인용: "size > room dimension → error" / 설명: 코드는 경고 후 skip하고(w113:117-124) 테스트도 경고를 고정한다(test_w113:126). 설계와 반대 동작이다. / 제안: 오류/skip 중 하나로 통일한다.
  의존: 없음
- ID: UFA-F-68 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:129 / 인용: "Assign acoustic role (reflective, absorptive, occluding) to each placed object." / 설명: visibility_test와 ISM이 acoustic_role을 전혀 읽지 않아 모든 물체가 차폐체로 동작하며 role의 효과가 문서에도 없다. / 제안: role별 음향 효과를 정의하거나 사문으로 표시한다.
  의존: 없음
- ID: UFA-F-69 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:138 / 인용: "size: np.ndarray            # float[3], bounding box half-extents (m)" / 설명: aabb는 size/2를 쓰므로 size는 전체 치수이고 ObjectSpec 주석(:126)과도 모순된다. / 제안: 'full dimensions'로 고친다.
  의존: 없음
- ID: UFA-F-70 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w113_obstacle.py:193 / 인용: "Defaults to {"partition": "occluding", "chair": "absorptive"," / 설명: 실제 기본 맵은 7종(tv, monitor 등 포함)이다. serialize_obstacle_layout도 파일에는 list, 반환은 {'objects': list}라 docstring '(also written to file)'과 다르다. / 제안: docstring을 갱신한다.
  의존: 없음
- ID: UFA-F-71 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w114_transforms.py:198 / 인용: "clamped = min(tick_id, len(seq) - 1)" / 설명: uf.md:198의 'clamp + warning'과 :197의 'linear interpolation for sub-tick query'가 미구현이다(실측 경고 0건). 음수 tick은 Python 음수 인덱스로 마지막 변환을 반환하며(실측 tick −1 → 마지막) types.py:197·209의 at()도 같다. / 제안: 하한 clamp·경고를 넣고 보간은 구현하거나 삭제한다.
  의존: 없음
- ID: UFA-F-72 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:210 / 인용: "max_speed=None → skip velocity check" / 설명: 실측 TypeError(None/float)이며 테스트가 없다. 또 계약에 tick_duration(코드 tick_rate_hz)이 없어 알고리즘을 계산할 수 없고 Goal의 'unit correctness' 검사도 없다. / 제안: None 분기와 tick_rate 입력을 반영한다.
  의존: 없음
- ID: UFA-F-73 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w114_transforms.py:121 / 인용: "Used for documentation/validation only; not applied as additional transform." / 설명: uf.md:185 'apply convention alignment if needed'와 달리 WorldFrame의 origin·Z-up이 전혀 적용되지 않는다. 또 IF-W114는 Y-up만 허용하는데 UF-W114-01은 Z-up-RH도 허용한다. / 제안: 정렬을 구현하거나 Z-up·origin을 계약에서 제거한다.
  의존: 없음
- ID: UFA-F-74 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w114_transforms.py:32 / 인용: "sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))" / 설명: src가 아닌 저장소 루트를 넣어 자체 스모크(`python w114_transforms.py`)가 ModuleNotFoundError: simulator로 실패한다(실측). 다른 UF는 '..','..'를 쓴다. / 제안: '..','..'로 고친다.
  의존: 없음
- ID: UFA-F-75 / 축: 환각 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w114_transforms.py:22 / 인용: "This is consistent with OpenGL / DirectX "row-major" matrix layout." / 설명: OpenGL 관례는 열벡터·열우선(M·v)이라 '행벡터 규약이 OpenGL과 일치'라는 서술은 부정확하다. / 제안: DirectX 관례로만 한정하거나 삭제한다.
  의존: 없음
- ID: UFA-F-76 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:71 / 인용: "**Outputs:** WorldTransformGraph {entity_id → Transform4x4}" / 설명: WorldTransformGraph 생성 함수가 w114에 없고 입력 LocalFrame(types.py:167)도 쓰이지 않는다. UF 4개 어디에도 이 산출물이 없다. / 제안: UF를 추가하거나 IF 출력을 수정한다.
  의존: 없음
- ID: UFA-F-77 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:239 / 인용: "serialize → deserialize → assert equal" / 설명: 역직렬화 함수가 없고 _serialize_room은 표면·정점을 버려 왕복 동등이 불가능하다. test_serialize_roundtrip 군은 일부 필드만 비교한다. / 제안: 역직렬화를 구현하거나 검증 계획을 로그용 요약으로 낮춘다.
  의존: 없음
- ID: UFA-F-78 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:79 / 인용: "Must be serializable; tick_id must be monotonically increasing" / 설명: 단조 증가를 검사하는 코드·테스트가 없다(assemble_scene_state는 무상태). clamp 시에도 tick_id=999인 채 tick 1 데이터를 담아 시각과 내용이 어긋난다. / 제안: 상태 관리자에서 검사하거나 제약을 호출자로 옮긴다.
  의존: 없음
- ID: UFA-F-79 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w115_scene_state.py:128 / 인용: "array_config=None, ⏎             is_binaural=False," / 설명: 모든 수신기를 비배열·비바이노럴로 고정해 SceneState에 배열/바이노럴 정보를 실을 수 없고 입력 계약에도 통로가 없다. REQ-W05·IF-W142 소비 경로가 끊긴다. / 제안: ReceiverSpec 입력을 추가해 전달한다.
  의존: 없음
- ID: UFA-F-80 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:19 / 인용: "`pytest test_room_geometry.py::test_shoebox_dimensions`" / 설명: uf.md가 선언한 테스트 파일(test_room_geometry, test_material_db, test_obstacle, test_transforms, test_scene_state, test_direct_path, test_rir_generation, test_occlusion, test_brir, test_dynamic_render, test_scene_validation)이 저장소에 하나도 없고 실제는 tests/unit/test_w1xx_*.py로 함수 노드 ID도 다르다. requirements.md의 Tests 항목도 같으며 BRIR은 test_brir.py(uf) vs test_brir_generation.py(req)로 서로도 다르다. / 제안: 실제 경로·노드 ID로 갱신한다.
  의존: 없음
- ID: UFA-F-81 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:423 / 인용: "`pytest test_brir.py::test_brir_ild_itd`" / 설명: REQ-W05 수락 기준(ILD>5 dB@2 kHz, 정면 ITD<50 µs)을 검사하는 테스트가 없고 test_w124의 BRIR 테스트는 좌우가 '다르다'만 본다(:267). 그래서 ITD 반전 결함이 통과한다. / 제안: ILD·ITD 부호와 수치 테스트를 추가한다.
  의존: 없음
- ID: UFA-F-82 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:148 / 인용: "**Outputs:** EffectiveArrayGeometry {positions: N×3 float, clock_skew_samples: N int}" / 설명: W142가 렌더링(W134)·마이크 응답(W141) 뒤에 놓이고 W143의 입력은 mic_filtered_signal뿐이라 유효 위치·clock skew가 전파 계산에 들어갈 데이터 경로가 없다. / 제안: W142를 W121/W122 앞으로 옮기고 소비 IF를 명시한다.
  의존: 없음
- ID: UFA-F-83 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:127 / 인용: "**Outputs:** SceneState sequence, temporal alignment log" / 설명: W115와 W133이 모두 SceneState를 산출하고 W133은 W115를 하류로 지정하지만 W115 입력에는 W133 출력이 없어 생성 책임과 순서가 불명확하다. / 제안: 한 IF만 SceneState를 생성하도록 정리한다.
  의존: 없음
- ID: UFA-F-84 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:198 / 인용: "Must run before any rendering; acoustic plausibility checks (RT60 bounds, DRR range)" / 설명: '모든 렌더링 전'이라면서 하류 차단은 IF-W122만 적었고(:200) 'DRR range'의 수치가 어느 문서에도 없다. / 제안: W121/W124 차단과 DRR 수치 범위를 명시한다.
  의존: 없음
- ID: UFA-F-85 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:233 / 인용: "~50±10 segments zeroed (Bernoulli p=0.1)" / 설명: 500회 Bernoulli(0.1)의 P(40≤X≤60)=0.883이라 올바른 구현도 약 11.7% 확률로 실패한다(σ=6.7). / 제안: 시드 고정 또는 ±3σ(±20) 기준으로 바꾼다.
  의존: 없음
- ID: UFA-F-86 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:111 / 인용: "per-element displacement follows N(0, σ²) within KS-test p > 0.05" / 설명: 변위가 축별 성분인지 노름인지 미정(노름이면 정규분포가 아님)이며 p>0.05는 귀무가설 참에서도 5% 실패한다. / 제안: 축별 성분·시드·유의수준을 명시한다.
  의존: 없음
- ID: UFA-F-87 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:81 / 인용: "Then localization error (Rayleigh model) < 5° RMS" / 설명: 'Rayleigh model' 정위 추정기와 'perceived direction'(:77) 측정법이 정의·인용되지 않아 관측 불가능한 기준이다. / 제안: 추정기(ITD/ILD 역산 등)를 식으로 정의한다.
  의존: 없음
- ID: UFA-F-88 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:95 / 인용: "energy discontinuity < −60 dB at segment boundaries" / 설명: 기준(0 dB 레퍼런스: 풀스케일/국소 에너지)과 측정 창이 없어 판정이 갈린다. / 제안: 기준량과 창 길이를 명시한다.
  의존: 없음
- ID: UFA-F-89 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:46 / 인용: "OLA/OLS with segment length = 20 ms" / 설명: 코드 OLA 블록은 fs와 무관한 2048표본(16 kHz 128 ms, w124:46)이다. / 제안: 정적 OLA와 동적 세그먼트를 구분해 기술하거나 값을 맞춘다.
  의존: 없음
- ID: UFA-F-90 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:18 / 인용: "343 m/s at 20°C (configurable 330–350 m/s)" / 설명: compute_full_occlusion은 c를 받지 않아 maekawa 기본 343을 쓰고(w123:376), ISM 최대거리(w122:159)와 합성 HRTF(w124:361)도 상수 343이라 설정 음속이 일관되게 적용되지 않는다. 330–350 범위 검사도 매니페스트 코드에 없다. / 제안: c를 인자로 관통시키고 범위를 검증한다.
  의존: 없음
- ID: UFA-F-91 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:480 / 인용: "## IF-W141–W144: Capture Device Realism" / 설명: UF 번호가 W141-01/-03, W143-01/-03으로 건너뛰고 IF-W142·W144·W153·W154에는 UF가 하나도 없어 IF→UF 추적이 끊긴다. / 제안: 누락 UF를 등재하거나 매핑표에 N/A 사유를 적는다.
  의존: 없음
### UNVERIFIABLE
- ID: UFA-U-01 / 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:16, :42 / 확인에 필요한 정보: '[NEW — see R-03]', '[NEW — see R-02]'가 가리키는 R-항목 정의 문서(매니페스트 밖)
- ID: UFA-U-02 / 위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w112_material.py:101 / C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:403 / C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:110 / C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w124_rir_rendering.py:462 / 확인에 필요한 정보: 'design doc §8', 'design §4.5, F-08, F-11', 'audit F-09', 'Audit F-01'의 원문(매니페스트 밖)
- ID: UFA-U-03 / 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:64-65, :157 / C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:107 / 확인에 필요한 정보: 비트 동일 재현·1000 RIRs/s·1000 scenes/hour의 실측 증적(로그·벤치 원본이 매니페스트 밖)
- ID: UFA-U-04 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w121_direct_path.py:37-44 / 확인에 필요한 정보: 이 계수표를 만든 온도·습도·기압 조건과 원 출처 (ISO 9613-1 본문 표는 유료로 미열람; 식 계산과 2차 공개표로만 대조)
- ID: UFA-U-05 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py:173 / 확인에 필요한 정보: mic_pos=None 레거시 경로, level_scale·mixing_time을 실제로 어떤 값으로 호출하는지(오케스트레이터가 매니페스트 밖)
- ID: UFA-U-06 / 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:44 / 확인에 필요한 정보: CIPIC 45명은 공개 정보와 일치(https://escholarship.org/uc/item/3d10j9jw 검색 결과)하나, 'subject selected by seed' 구현 위치는 매니페스트 밖 확인 필요
### 감사 커버리지
- 읽은 파일(23, 전문): C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md, C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md, C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md, C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md, C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w111_room_geometry.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w112_material.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w113_obstacle.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w114_transforms.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w115_scene_state.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w121_direct_path.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w122_reverberation.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w123_occlusion.py, C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w124_rir_rendering.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w111_room_geometry.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w112_material.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w113_obstacle.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w114_transforms.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w115_scene_state.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w121_direct_path.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w122_reverberation.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w123_occlusion.py, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w124_rir_rendering.py
- 못 읽은 파일과 사유: 없음 (매니페스트 전부 열람). ISO 9613-1/ISO 354 본문은 유료, iso.org 직접 조회는 403이라 검색 결과·2차 공개표로 대조
- 실측 조건: 저장소 .venv로 읽기 전용 실행(바이트코드·pytest 캐시 비활성), 대상 단위 테스트 9파일 272 passed; 이 환경에 trimesh 미설치라 import_mesh_geometry는 정적 검토만 수행. 매니페스트 밖은 선언된 테스트·참조 파일의 존재 여부만 확인
- 웹 검증 URL: https://www.sciencedirect.com/topics/engineering/atmospheric-absorption , https://webstore.ansi.org/preview-pages/ISO/preview_ISO+9613-1-1993.pdf , https://webstore.ansi.org/preview-pages/ISO/preview_ISO+354-2003.pdf , https://strutt.arup.com/help/Environmental_Noise/EnviroBarrierAtten.htm , https://escholarship.org/uc/item/3d10j9jw
