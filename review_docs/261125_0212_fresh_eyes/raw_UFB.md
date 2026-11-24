### 발견

- ID: UFB-F-01 / 축: 오류 / 심각도: CRITICAL
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:453 / 인용: "full I/O contracts in uf_detail_motion.md" / 설명: IF-W131~W134의 전체 I/O 계약 근거로 인용된 uf_detail_motion.md가 저장소 어디에도 없다(git ls-files 및 find 결과 0건). W132/W133/W134 설계 계약이 통째로 부재하다. / 제안: 파일을 작성·복원하거나 해당 계약을 uf.md에 직접 기재한다.
  의존: 없음

- ID: UFB-F-02 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w132_receiver_trajectory.py:3 / 인용: "Implements UF-W132-01 through UF-W132-04." / 설명: uf.md에는 UF-W132-*, W133-*, W134-*, W142-*, W144-*, W153-*, W154-* 블록이 하나도 없고 W141은 01·03, W143은 01·03, W151은 01·02, W152는 01·02만 있다. 코드가 구현했다고 선언한 UF ID의 다수가 설계에 정의되지 않아 설계-코드 대조가 불가능하다. / 제안: 누락 UF 블록(Goal/I-O/Edge/Verification)을 uf.md에 추가하거나 코드 docstring의 UF ID를 실재 ID로 한정한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:3 / 인용: "Implements UF-W133-01 through UF-W133-04."
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:3 / 인용: "Implements UF-W134-01 through UF-W134-04."
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w142_array_geometry.py:3 / 인용: "Implements UF-W142-01 through UF-W142-04."
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:3 / 인용: "Implements UF-W144-01 through UF-W144-04."
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:4 / 인용: "Implements UF-W151-01 through UF-W151-05:"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:4 / 인용: "Implements UF-W153-01 through UF-W153-04:"
  의존: 없음

- ID: UFB-F-03 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:542 / 인용: "pytest test_scene_validation.py::test_acoustic_plausibility" / 설명: 선언된 테스트 파일이 저장소에 없다(실제는 tests/unit/test_w155_validation.py이며 해당 이름의 테스트도 없음). REQ의 test_trajectory_gen·test_dynamic_render·test_moving_source·test_array_geometry·test_sensor_noise·test_codec_impairment·test_config_schema·test_reproducibility·test_batch_runner·bench_batch_throughput·test_manifest_export·test_dataset_builder_interface·test_visualization도 모두 부재하다. / 제안: Tests/Verification Plan 필드를 실제 경로로 갱신하고 없는 테스트는 '미작성'으로 표시한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:97 / 인용: "unit: test_dynamic_render.py; integration: test_moving_source.py"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:143 / 인용: "unit: test_config_schema.py; integration: test_reproducibility.py"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:158 / 인용: "integration: test_batch_runner.py; perf: bench_batch_throughput.py"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:174 / 인용: "unit: test_manifest_export.py; integration: test_dataset_builder_interface.py"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:219 / 인용: "unit: test_trajectory_gen.py"
  의존: 없음

- ID: UFB-F-04 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:157 / 인용: "Overlap-add (OLA) with 50% overlap and raised-cosine crossfade at boundaries" / 설명: W132/W133/W134/W152에는 대응 단위 테스트(tests/unit/test_w132*·w133*·w134*·w152*)가 없다. REQ-W06 수락 기준(클릭 < −60 dB, 정적 등가 −80 dB)과 IF-W132 쿼터니언 축을 직접 검증하는 단위 테스트가 없다. / 제안: W132·W133·W134·W152 단위 테스트를 추가하고 REQ-W06 두 수락 기준을 직접 단언한다.
  의존: tests/integration 내용은 열람 대상 아님

- ID: UFB-F-05 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:13 / 인용: "| AC-04 | RT60 range | 0.05 s – 5.0 s |" / 설명: RT60 5.0 s를 허용하면서 RIR 길이는 4.0 s로 제한하고(AC-05, REQ-W04) 동시에 RIR 끝까지 60 dB 이상 감쇠를 요구해, RT60 > 4 s에서는 두 제약을 동시에 만족할 수 없다. AC-05 근거 'Energy cutoff at −60 dB'도 3×RT60(= −180 dB)과 맞지 않는다. / 제안: RT60 상한을 4.0 s로 낮추거나 감쇠 요건을 길이 제한에 맞게 조건화한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:60 / 인용: "RIR duration ≤ 4.0 s; energy must decay ≥ 60 dB from peak to end"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:14 / 인용: "max(3×RT60, 0.5 s), capped 4.0 s"
  의존: 없음

- ID: UFB-F-06 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:137 / 인용: "IF-W141 (microphone response applied post-render)" / 설명: 어레이 위치 오차(W142)가 렌더링(W134) 이후 단계로 배치되어 EffectiveArrayGeometry가 RIR 계산에 반영될 수 없고, 다음 IF-W143의 입력에도 geometry가 없다. 위치 섭동이 신호에 영향을 주지 못하는 데이터 흐름이다. / 제안: IF-W142를 렌더링(IF-W121/W124) 상류로 옮기고 clock_skew 적용 IF를 명시한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:151 / 인용: "**Downstream IFs:** IF-W143"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:154 / 인용: "mic_filtered_signal (ndarray[C×N, float32]), noise_floor_dbfs (float)"
  의존: 없음

- ID: UFB-F-07 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:493 / 인용: "pattern_gain = pattern_fn(az, el); signal × pattern_gain" / 설명: 마이크 응답이 렌더 후 신호(직접음+반사+다중 화자 혼합)에 적용되는데 단일 DOA 이득 하나만 곱하므로, 반사음·타 화자의 입사각별 지향성이 표현되지 않는다. 다중 소스 혼합 신호에서 DOA가 무엇인지도 정의되지 않았다. / 제안: 지향성 이득을 이미지 소스/경로별로 렌더링 단계에서 적용하거나 적용 범위를 단일 소스 직접음으로 한정한다.
  의존: 없음

- ID: UFB-F-08 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:382 / 인용: "N < 0 (source in diffraction shadow) → gain = 0 dB" / 설명: Maekawa 관례에서 N>0이 음영(가시선 차단), N<0이 조명 영역이므로 괄호 설명이 반대이다. 381행(N>0에서 손실)과도 모순된다(검증: https://www.firgelliauto.com/blogs/calculators/noise-reduction-barrier-calculator). / 제안: 'N < 0 (illuminated zone)'으로 정정한다.
  의존: 없음

- ID: UFB-F-09 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:265 / 인용: "A = ref_distance / max(distance, 0.01). Clamped to [0,1] for near-field safety." / 설명: [0,1] 클램프 때문에 허용 거리 0.1~1.0 m(AC-08) 전 구간에서 감쇠가 1.0으로 고정되어 같은 블록의 inverse-distance law 목표와 모순되고, 0.01 m 하한은 사문이 된다. w134 _stub_rir은 클램프 없이 1/r을 쓰므로 구현 간 이득도 다르다. / 제안: 클램프를 제거하거나 상한을 ref/0.1로 바꾸고 1/r 구현을 통일한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:128 / 인용: "attenuation = 1.0 / dist  # 1/r amplitude attenuation"
  의존: 없음

- ID: UFB-F-10 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:18 / 인용: "any dimension < 0.5 m → error" / 설명: AC-03은 각 변 1–30 m를 제약으로 두는데 UF는 0.5 m 미만만 오류로 하고 30 m 상한은 검사하지 않는다. / 제안: AC-03 범위(1–30 m)와 일치시킨다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:12 / 인용: "| AC-03 | Room dimensions (shoebox) | Each side 1–30 m |"
  의존: 없음

- ID: UFB-F-11 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:92 / 인용: "MaterialSpec with α_i ∈ [max(0, α_i−3σ), min(1, α_i+3σ)]" / 설명: 출력 계약은 ±3σ 한정을 보장하지만 Algorithm Summary는 [0,1] 클립만 하므로 가우시안 표본이 ±3σ를 넘을 수 있다. / 제안: ±3σ 클립을 알고리즘에 추가하거나 출력 범위를 [0,1]로 고친다.
  의존: 없음

- ID: UFB-F-12 / 축: 모호함 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:81 / 인용: "localization error (Rayleigh model) < 5° RMS" / 설명: 'Rayleigh model'에 의한 정위 오차 산출식·참조가 정의되지 않아 5° RMS를 측정할 수 없다. / 제안: 정위 추정 절차(ITD/ILD→각도 매핑식)와 기준 문헌을 명시한다.
  의존: 없음

- ID: UFB-F-13 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:95 / 인용: "energy discontinuity < −60 dB at segment boundaries" / 설명: −60 dB의 기준 레벨(풀스케일/인접 세그먼트 RMS)과 측정 창이 정의되지 않았다. / 제안: 기준 레벨과 측정 창 길이를 명시한다.
  의존: 없음

- ID: UFB-F-14 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:233 / 인용: "Then ~50±10 segments zeroed (Bernoulli p=0.1)" / 설명: 500개 독립 Bernoulli(0.1)의 표준편차는 6.7이라 ±10은 약 1.5σ이며 올바른 구현도 시드의 약 12%에서 벗어난다. 테스트는 10 s/50±10이 아니라 2 s(100 세그먼트)/5~25로 다르게 검증한다. / 제안: 시드를 고정하거나 ±3σ(±20)로 정하고 테스트 조건을 REQ와 일치시킨다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w144_codec.py:89 / 인용: "assert 5 <= n_dropped <= 25"
  의존: 없음

- ID: UFB-F-15 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:217 / 인용: "Then all 500 tick positions (Fs=50Hz tick) are inside room bounds" / 설명: 코드는 양 끝점을 포함해 10 s·50 Hz에서 501틱을 생성한다(재현: 501). / 제안: REQ를 501틱으로 정정하거나 생성 틱 수를 맞춘다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w131_trajectory.py:326 / 인용: "n_ticks = round(duration_s * tick_rate_hz) + 1"
  의존: 없음

- ID: UFB-F-16 / 축: 환각 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:19 / 인용: "Standard ISO 354 measurement bands" / 설명: ISO 354 측정은 1/3 옥타브 대역(100–5000 Hz)으로 수행되는 것으로 확인되어 125–4000 Hz 옥타브 6대역을 'ISO 354 measurement bands'라 한 근거가 맞지 않는다(2차 출처: https://taylorandfrancis.com/knowledge/Engineering_and_technology/Mechanical_engineering/Reverberation_room). / 제안: 'ISO 354 결과를 옥타브로 집계한 대역' 등으로 근거를 정정한다.
  의존: ISO 354 원문 미열람(2차 출처 대조)

- ID: UFB-F-17 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:127 / 인용: "**Outputs:** SceneState sequence, temporal alignment log" / 설명: IF-W115와 IF-W133이 모두 SceneState 생성을 출력으로 가지며 W133은 W115의 상류로 적혀 있어 조립 책임이 불명하다. w133은 자체 _assemble_scene_state를 구현한다. / 제안: SceneState 조립 책임을 한 IF로 단일화한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:78 / 인용: "**Outputs:** SceneState {tick_id, room, sources: List[SourceState]"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:40 / 인용: "def _assemble_scene_state("
  의존: 없음

- ID: UFB-F-18 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:138 / 인용: "size: np.ndarray            # float[3], bounding box half-extents (m)" / 설명: 주석은 half-extents라 하지만 aabb는 size/2를 반폭으로 사용(=전체 크기)하므로 주석을 믿는 호출자의 장애물은 절반 크기로 처리된다. / 제안: 주석을 'full dimensions'로 정정한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:144 / 인용: "half = self.size / 2.0"
  의존: 없음

- ID: UFB-F-19 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:232 / 인용: "nominal_positions: np.ndarray  # float[N×3], relative to array center (m)" / 설명: 타입 계약은 어레이 중심 상대 좌표인데 create_array_template은 center_pos를 더한 월드 좌표를 저장한다(재현: center [1,2,3] → [0.975,2,3]). 소비자가 수신기 위치를 다시 더하면 이중 오프셋이 된다. / 제안: 상대 좌표로 통일하거나 타입 주석을 바꾼다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w142_array_geometry.py:75 / 인용: "positions[:, 0] = center_pos[0] + offsets"
  의존: 없음

- ID: UFB-F-20 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:197 / 인용: "idx = min(tick_id, len(self.ticks) - 1)" / 설명: UF-W115-01의 'clamp + warning'과 달리 경고가 없고 음수 tick_id는 뒤에서부터의 틱을 조용히 반환한다. / 제안: 음수 검사와 범위 초과 경고를 추가한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:226 / 인용: "tick_id beyond trajectory length → clamp + warning"
  의존: 없음

- ID: UFB-F-21 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w131_trajectory.py:108 / 인용: ""Clamping velocities."," / 설명: 속도 상한 초과 시 velocity 필드만 자르고 위치는 그대로 두어 궤적이 2 m/s를 위반하고 위치-속도가 불일치한다(재현: linear 2 s → 실제 19.8 m/s·기록 2.0, conversational 205.7 m/s, waypoint 28 m/s). REQ-W14/IF-W131의 speed ≤ 2.0 m/s가 구현되지 않았다. / 제안: 위치를 시간 재매개화하거나 초과 시 ValueError를 내고 conversational은 화자별 궤적으로 분리한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:215 / 인용: "max speed ≤ 2.0 m/s (walking)"
  의존: 없음

- ID: UFB-F-22 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w131_trajectory.py:388 / 인용: "if not room_bbox.contains(positions[0]):" / 설명: 명시적 static 위치는 방 안이면 margin 0으로 통과해 REQ-W14의 벽 이격 ≥ 0.5 m가 강제되지 않는다(재현: [0.01,0.01,0.01] 통과). W132의 명시 위치도 동일하다. / 제안: margin=min_wall_dist로 검사하거나 REQ에 명시 위치 예외를 기록한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:215 / 인용: "min distance to wall ≥ 0.5 m"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w132_receiver_trajectory.py:366 / 인용: "if not room_bbox.contains(positions[0]):"
  의존: 없음

- ID: UFB-F-23 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w131_trajectory.py:176 / 인용: "# Velocity step std: target ~0.3 m/s RMS" / 설명: 감쇠 0.85와 step_std=0.3√dt의 정상상태는 50 Hz에서 3축 RMS 0.138 m/s, 1 kHz에서 0.031 m/s로(재현) 목표 0.3과 다르고 tick rate에 의존한다. / 제안: 연속시간 OU 과정으로 감쇠·잡음을 dt에 맞춰 유도한다.
  의존: 없음

- ID: UFB-F-24 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:458 / 인용: "Output: `MotionPrimitive`: callable(t) → position[3]" / 설명: 구현은 callable이 아니라 SourceTrajectory를 반환하며 uf의 params dict 입력도 **kwargs이다. / 제안: UF-W131-01 계약을 generate_source_trajectory 시그니처로 갱신한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w131_trajectory.py:284 / 인용: ") -> SourceTrajectory:"
  의존: 없음

- ID: UFB-F-25 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w131_trajectory.py:196 / 인용: "assert dist_to_mid_wp < 1.5" / 설명: 주석은 '~1 m'인데 허용치가 1.5 m이고 정답 거리는 해석적으로 0이라 보간 오류를 검출하지 못한다. / 제안: 허용치를 1e-6 수준으로 강화한다.
  의존: 없음

- ID: UFB-F-26 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w132_receiver_trajectory.py:40 / 인용: "Rotation order: yaw (Y-axis), pitch (X-axis), roll (Z-axis)." / 설명: 실제 식은 yaw를 Z축, pitch를 Y축, roll을 X축에 적용하는 ZYX 공식이라 Y-up 규약과 다르다(재현: yaw=90° → [0,0,0.707,0.707], Y축 기대값 [0,0.707,0,0.707]). handheld/wearable의 고개 yaw가 Z축 회전으로 기록된다. / 제안: Y(yaw)·X(pitch)·Z(roll) 축 쿼터니언 곱으로 다시 구현하고 축별 테스트를 추가한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w132_receiver_trajectory.py:52 / 인용: "z = cr * cp * sy - sr * sp * cy"
  의존: 없음

- ID: UFB-F-27 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w132_receiver_trajectory.py:91 / 인용: "Per-tick yaw perturbation std (degrees)." / 설명: 틱(50 Hz)마다 σ=15° 증분을 누적하므로 각속도 RMS가 약 800°/s(재현 800.3)로 고개 운동으로 성립하지 않고 tick rate에 따라 물리량이 변하며 σ의 근거도 없다. / 제안: σ를 deg/√s 단위로 정의해 √dt로 스케일하고 근거·복원력을 추가한다.
  의존: 없음

- ID: UFB-F-28 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w132_receiver_trajectory.py:262 / 인용: "x = lo[0] + (hi[0] - lo[0]) * (0.5 + 0.5 * np.sin(2.0 * math.pi * 2.0 * t))" / 설명: robot 스윕 주기가 duration에 고정되어 짧은 장면에서 속도 제한이 없다(재현: 6×5 m 방, 5 s → 6.33 m/s). W132에는 REQ-W14 속도 상한 검사·경고가 없다. / 제안: 최대 속도로 진행량을 제한하고 W131과 동일한 속도 검사를 적용한다.
  의존: 없음

- ID: UFB-F-29 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w132_receiver_trajectory.py:307 / 인용: "add_jitter = False" / 설명: add_jitter는 설정만 되고 읽히지 않으며 UF-W132-03 add_pose_estimation_error도 궤적 생성 경로에서 호출되지 않아 포즈 오차 모델이 사문이다. / 제안: 사용하거나 제거한다.
  의존: 없음

- ID: UFB-F-30 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:95 / 인용: "tick_rate_hz: float = 50.0," / 설명: tick_rate_hz를 사용하지 않고 궤적 간 rate 일치도 검사하지 않아 100 Hz 소스와 50 Hz 수신기가 인덱스로 묶인다(재현: 101 상태, 경고 없음). IF-W133의 동일 tick grid 불변식 미구현이며 길이 불일치도 조용히 절단된다. / 제안: rate 불일치 시 재표본화 또는 ValueError를 내고 절단은 경고한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:128 / 인용: "All entities time-aligned to same tick grid; event timing (speech start/stop) synchronized"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:128 / 인용: "max_ticks = min(all_lengths) if all_lengths else 0"
  의존: 없음

- ID: UFB-F-31 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:61 / 인용: "active=True," / 설명: 모든 소스가 항상 active이고 이벤트 타임라인을 SceneState에 반영하는 함수가 없어 일부 구간만 발화하는 정상 타임라인은 validate_temporal_alignment에서 항상 실패한다(재현: 0.5–1.0 s → passed False). IF-W133의 event timing 동기화가 미구현이다. / 제안: 타임라인을 SourceState.active에 적용하는 단계를 추가한다.
  의존: 없음

- ID: UFB-F-32 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:213 / 인용: "for src_id, t_start, t_end in zip(source_ids, speech_start_times, speech_end_times):" / 설명: 길이가 다른 입력은 zip으로 조용히 잘리고, 종료<시작이나 장면 밖 시작은 경고 없이 start_tick > end_tick인 빈 구간을 만든다(재현: 500/100, 50/25). / 제안: 길이·순서·범위를 검사해 ValueError를 낸다.
  의존: 없음

- ID: UFB-F-33 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:70 / 인용: "receivers.append(ReceiverState(" / 설명: array_config/is_binaural을 채우지 않아 조립된 SceneState에서 어레이·바이노럴 정보가 항상 기본값(None/False)이 된다. / 제안: 수신기별 array_config·is_binaural을 입력으로 받아 전달한다.
  의존: 없음

- ID: UFB-F-34 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:354 / 인용: "# validate_temporal_alignment (all active → should mismatch since sources default active=True)" / 설명: 스모크의 타임라인은 전 구간 active이므로 mismatch가 아니라 일치하며 결과를 assert하지도 않는다. / 제안: 주석을 고치고 기대 결과를 assert한다.
  의존: 없음

- ID: UFB-F-35 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:288 / 인용: "last_rir = _stub_rir(curr_src_pos, curr_mic_pos, fs, rir_len)" / 설명: 동적 렌더가 직접음 임펄스 스텁만 써 room·materials·obstacles를 무시하므로 반사·잔향·차폐가 없고 IF-W134/REQ-W06 동적 렌더를 구현하지 않는다. 설정된 speed_of_sound도 무시한다. / 제안: w124 RIR 체인을 주입받고 스텁 사용 시 결과에 명시 플래그를 남긴다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:127 / 인용: "delay_samples = int(round(dist / SPEED_OF_SOUND * fs))"
  의존: 없음

- ID: UFB-F-36 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:193 / 인용: "window = np.hanning(segment_length_samples).astype(np.float32)" / 설명: 대칭 Hann과 50% hop은 COLA를 만족하지 않고 첫·끝 half-hop이 페이드된다. 정적 장면에서 정적 컨볼루션 대비 오차가 전체 −19.3 dB, 내부 −59.3 dB(재현)로 REQ-W06의 −80 dB를 위반한다. / 제안: 주기형 Hann, 선행 half-segment 패딩, 윈도 합 정규화를 추가한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:96 / 인용: "output = static convolution output within −80 dB RMS error"
  의존: 없음

- ID: UFB-F-37 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:134 / 인용: "h[-1] = float(attenuation)" / 설명: 스텁 RIR 길이(2×segment)를 넘는 지연은 마지막 샘플로 잘못 놓인다(재현: 1024탭·48 kHz·20 m → 1023, 실제 2799 샘플). AC-08 최대 25 m에서 조용히 틀린 지연을 낸다. / 제안: rir_len을 최대 거리 지연 이상으로 잡고 초과 시 오류를 낸다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:190 / 인용: "rir_len = segment_length_samples * 2  # stub RIR length"
  의존: 없음

- ID: UFB-F-38 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:187 / 인용: "tick_rate_hz = 50.0  # assume default; refine from scene states if possible" / 설명: tick rate가 하드코딩되고 인자도 없어 다른 rate의 scene_states를 주면 샘플-틱 매핑이 틀린다. / 제안: tick_rate_hz를 인자 또는 SceneState에서 받는다.
  의존: 없음

- ID: UFB-F-39 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:175 / 인용: ""rendered_signals" : {receiver_id: float32[C×N_out]}" / 설명: 실제 반환은 소스를 합산한 1차원 [N]이다(재현 shape (16000,)). IF-W134의 다채널 출력과도 다르며 어레이 채널 개념이 없다. / 제안: 채널별 렌더를 구현하거나 문서를 [N]으로 정정한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:134 / 인용: "Rendered multichannel waveform (ndarray[C×N_samples, float32])"
  의존: 없음

- ID: UFB-F-40 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:86 / 인용: ""accurate" → 2048 samples" / 설명: 세그먼트가 길수록 이동 추적이 거칠어지는데 accurate가 가장 길고, 샘플 수 고정이라 16 kHz에서 128 ms·8 kHz에서 256 ms로 REQ-W06의 10–100 ms를 벗어나며 AM-06의 20 ms와도 다르다. / 제안: 세그먼트를 ms로 정의해 fs로 환산하고 모드 의미를 재정의한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:93 / 인용: "Segment length 10–100 ms"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:46 / 인용: "OLA/OLS with segment length = 20 ms"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:133 / 인용: "segment_length_ms (float)"
  의존: 없음

- ID: UFB-F-41 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:357 / 인용: "elapsed_ms per segment, and all other stats in render_stats." / 설명: 실제 통계에는 세그먼트별 시간이 없고 avg_elapsed_ms_per_pair만 있다. / 제안: docstring 또는 통계 키를 맞춘다.
  의존: 없음

- ID: UFB-F-42 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:121 / 인용: "filtered = filtered[:N].astype(np.float32)" / 설명: 선형위상 FIR의 군지연(255샘플, 16 kHz에서 15.9 ms)을 보상하지 않고 앞을 남겨 잘라 출력이 지연되고 끝이 손실된다(재현: 지연 255, N=200 신호의 출력 에너지 ≈0; w144 저역통과는 64). 정답 신호와의 정렬이 깨진다. / 제안: fftconvolve 후 [M//2 : M//2+N]으로 잘라 지연을 보상한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:72 / 인용: "filtered = fftconvolve(signal, h)[:N].astype(np.float32)"
  의존: 없음

- ID: UFB-F-43 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:181 / 인용: ""supercardioid": gain = 0.25 + 0.75*cos(az)" / 설명: 0.25+0.75cosθ는 hypercardioid 계수이고 supercardioid는 약 0.37+0.63cosθ이다(검증: https://ougfc.montana.edu/rmaher/ee417/MIC%20HANDOUT.pdf, https://www.dpamicrophones.com/dictionary/0-9/1st-order-pattern/ 검색 결과). 이름과 다른 패턴이 적용된다. / 제안: 계수를 0.37/0.63으로 고치거나 이름을 hypercardioid로 바꾼다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:205 / 인용: "gain = 0.25 + 0.75 * math.cos(az)"
  의존: 없음

- ID: UFB-F-44 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:215 / 인용: "gain = max(0.0, gain)" / 설명: 1차 지향성의 후방 로브(역위상)를 0으로 잘라 supercardioid 후방 로브가 사라지고 figure8은 abs로 극성이 소실된다(재현: 180° → 0.0, 같은 식의 원값 −0.5). / 제안: 부호 있는 이득을 그대로 적용한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:207 / 인용: "gain = abs(math.cos(az))"
  의존: 없음

- ID: UFB-F-45 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:190 / 인용: "Direction-of-arrival elevation in radians (not used in 2D patterns)." / 설명: UF-W141-03은 pattern_fn(az, el)을 계약으로 하나 구현은 el을 무시해 el=90° 카디오이드 이득이 0.5가 아니라 1.0이 된다(재현). / 제안: cosθ = cos(az)cos(el)로 계산한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:493 / 인용: "pattern_gain = pattern_fn(az, el)"
  의존: 없음

- ID: UFB-F-46 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:92 / 인용: "freqs_full = np.clip(freqs_full, 0.0, 1.0)" / 설명: Nyquist 초과 빈을 Nyquist로 접어 그 이득을 Nyquist 값으로 쓴다(재현: fs=8 kHz, 8 kHz 빈 −40 dB → 3.9 kHz에서 −19 dB, 경고 없음). / 제안: Nyquist 값은 보간으로 구하고 초과 빈은 버린다.
  의존: 없음

- ID: UFB-F-47 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:109 / 인용: ""Falling back to identity filter."," / 설명: 필터 설계 실패 시 예외 대신 항등 필터로 진행해 설정과 다른 데이터가 경고만 남기고 생성된다. / 제안: ValueError로 실패시킨다.
  의존: 없음

- ID: UFB-F-48 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:485 / 인용: "`freq_response`: float[F] (dB at F frequency bins); `Fs`: int" / 설명: 구현이 필수로 요구하는 freq_bins_hz가 I/O Contract에 없어 빈 주파수가 정의되지 않는다. / 제안: 입력에 freq_bins_hz(Hz)를 추가한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w141_mic_response.py:34 / 인용: "freq_bins_hz: np.ndarray,"
  의존: 없음

- ID: UFB-F-49 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w141_mic_response.py:110 / 인용: "assert abs(ratio_db) < 6.0" / 설명: 평탄 응답 테스트가 전력 ±6 dB만 보아 255샘플 지연·파형 오차를 검출하지 못하고 supercardioid·비평탄 응답 테스트가 없다. / 제안: 파형 정렬 오차와 지정 dB 응답을 직접 단언한다.
  의존: 없음

- ID: UFB-F-50 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w142_array_geometry.py:91 / 인용: "# All co-located at center; user sets effective_positions manually" / 설명: custom 토폴로지는 nominal 좌표를 받을 방법이 없어(IF-W142·REQ-W07 입력 미지원) 전 소자가 한 점이 되고, 사용자가 넣은 effective_positions는 perturb_array_positions가 nominal+noise로 덮어쓴다(재현: 사용자 값 소실). / 제안: custom에 nominal_positions 인자를 추가하고 섭동 기준으로 사용한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:147 / 인용: "array_template (str), nominal_positions (N×3, float, m)"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w142_array_geometry.py:152 / 인용: "effective = nominal + noise"
  의존: 없음

- ID: UFB-F-51 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w142_array_geometry.py:59 / 인용: "assert np.all(displacements <= 3 * sigma + 1e-9)" / 설명: 축별 ±3σ 클립이므로 3D 변위 상한은 3√3σ인데 테스트는 노름 ≤3σ를 불변식으로 단언한다. 시드 200개 중 38개에서 위반(최대 7.57 mm, 재현)되어 시드 42에 의존해 통과한다. / 제안: 축별 |Δ| ≤ 3σ로 단언하거나 구현을 노름 클립으로 바꾼다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w142_array_geometry.py:309 / 인용: "assert np.all(displacements < 3 * 0.002 + 1e-9)"
  의존: 없음

- ID: UFB-F-52 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w142_array_geometry.py:64 / 인용: "σ=2 mm, N=100 arrays of 1 element" / 설명: REQ-W07은 1000개 어레이의 KS 검정을 요구하나 100개·x축만 검정한다. / 제안: 1000개·3축으로 맞춘다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:111 / 인용: "When 1000 arrays generated, Then per-element displacement follows N(0, σ²)"
  의존: 없음

- ID: UFB-F-53 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w142_array_geometry.py:176 / 인용: "Assign random integer clock skew per channel." / 설명: 'clock skew'(통상 주파수 편차)라는 용어로 정수 고정 오프셋만 생성하며 이를 신호에 적용하는 함수가 W14x에 없다. / 제안: 용어를 clock offset으로 바꾸거나 드리프트를 모델링하고 적용 지점을 명시한다.
  의존: 렌더러 쪽 적용 여부는 매니페스트 밖

- ID: UFB-F-54 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:499 / 인용: "Gaussian noise with power = 10^(noise_floor_dbfs/10) × full-scale" / 설명: 코드는 AES17 기준으로 이를 2로 나누므로(3.01 dB 차) 설계와 불일치하며 설계에는 dBFS 기준 정의가 없다. / 제안: UF/REQ-W08에 dBFS 기준을 명시하고 식을 통일한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w143_noise_gain.py:78 / 인용: "noise_power = 10.0 ** (noise_floor_dbfs / 10.0) / 2.0"
  의존: 없음

- ID: UFB-F-55 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w143_noise_gain.py:144 / 인용: "target_amplitude = 10.0 ** (agc_target_dbfs / 20.0)" / 설명: 같은 모듈에서 add_self_noise는 AES17(풀스케일 사인=0 dBFS), AGC는 RMS 1.0=0 dBFS를 써 3.01 dB 다르다(재현: target −20 → AES17 −16.99 dBFS). 테스트 허용치 3.0 dB와 자체 RMS 정의가 이를 가린다(AES17 정의: https://www.aes.org/standards/blog/2020/12/aes17-revision-to-clarify-0dbfs). / 제안: AGC 목표를 10^(x/20)/√2로 바꾸고 테스트를 AES17 기준으로 강화한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w143_noise_gain.py:42 / 인용: "dBFS follows AES17: a full-scale sine (peak 1.0, RMS 1/sqrt(2)) is 0 dBFS."
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w143_noise_gain.py:74 / 인용: "assert abs(rms_out_dbfs - (-20.0)) < 3.0"
  의존: 없음

- ID: UFB-F-56 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w143_noise_gain.py:64 / 인용: "if noise_floor_dbfs < NOISE_FLOOR_MIN_DBFS or noise_floor_dbfs > NOISE_FLOOR_MAX_DBFS:" / 설명: NaN noise_floor는 두 비교가 모두 False라 범위 검증을 통과해 출력 전체가 NaN이 된다(재현). / 제안: math.isfinite 검사를 추가한다.
  의존: 없음

- ID: UFB-F-57 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w143_noise_gain.py:122 / 인용: "def test_channel_snr_adds_noise():" / 설명: model_channel_snr의 기능인 채널별 목표 SNR 달성을 어떤 테스트도 측정하지 않는다(모양·변화 여부만 확인). / 제안: 출력-입력 차이로 채널별 SNR을 측정해 ±0.5 dB를 단언한다.
  의존: 없음

- ID: UFB-F-58 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:230 / 인용: "lossy codec: MP3-like spectral hole simulation" / 설명: apply_codec_artifacts는 저역통과와 잡음 가산만 하고 spectral hole을 만들지 않아 REQ-W15가 미구현이다. / 제안: 대역별 임계 이하 STFT 빈 제거를 구현하거나 REQ를 수정한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:90 / 인용: "1. Modest lowpass (bandwidth based on bitrate)."
  의존: 없음

- ID: UFB-F-59 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:140 / 인용: "quant_noise_shaped = quant_noise + high_freq_noise * 1.0  # total = flat + high (+6dB above cross)" / 설명: HPF 잡음이 32샘플 지연된 채 원 잡음과 합산되어 +6 dB 선반이 아니라 500 Hz 간격 콤필터가 된다(재현: 3.5 kHz 이상 이득 −59.6~+6.0 dB, RMS +2.9 dB). / 제안: HPF 지연을 보상하거나 firwin2로 선반 필터를 직접 설계한다.
  의존: 없음

- ID: UFB-F-60 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:113 / 인용: "# 8 kbps → 4 kHz, 32 kbps → 8 kHz (telephony band), 64 kbps → 16 kHz" / 설명: 식 bitrate×250에서 8 kbps는 4 kHz가 아니라 2 kHz이며, telephony를 8 kHz라 한 것도 REQ-W15의 '4 kHz (telephone)'과 다르다. / 제안: 식 또는 주석을 정정한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:114 / 인용: "bandwidth_hz = min(float(bitrate_kbps) * 250.0, fs / 2.0 * 0.95)"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:232 / 인용: "Given bandwidth limit to 4 kHz (telephone)"
  의존: 없음

- ID: UFB-F-61 / 축: 억지 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:95 / 인용: "Quantization level ≈ signal_rms * 10^(-bitrate_kbps/20) * 0.01" / 설명: kbps를 dB처럼 지수에 넣고 0.01을 곱한 식으로 근거·출처가 없으며 32 kbps에서 −72 dB, 64 kbps에서 −104 dB라 실질적 열화가 없다. / 제안: 실측 코덱 SNR 등에 근거한 식과 출처를 기록한다.
  의존: 없음

- ID: UFB-F-62 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:127 / 인용: "rng = np.random.default_rng(seed=int(bitrate_kbps * 1000) % (2**31))" / 설명: 잡음 시드가 bitrate로만 정해져 같은 bitrate의 모든 장면·채널이 동일 잡음열을 공유한다. derive_subsystem_seeds의 'codec' 시드를 받을 인자가 없다. / 제안: seed 인자를 추가해 장면·채널별로 파생한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:55 / 인용: ""codec","
  의존: 없음

- ID: UFB-F-63 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:255 / 인용: "metadata["parameters"]["packet_error_rate"] = impairment_spec.packet_error_rate" / 설명: codec 손상의 메타데이터에 bitrate 대신 패킷 손실 파라미터를 기록하며(재현: None/None) ImpairmentSpec에 bitrate 필드가 없다. / 제안: ImpairmentSpec에 bitrate_kbps를 추가하고 codec 태그에 기록한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:353 / 인용: "impairment_type: str            # "bandwidth"|"codec"|"packet_loss"|"none""
  의존: 없음

- ID: UFB-F-64 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:163 / 인용: "Bandwidth filter order ≤ 256; PER ∈ [0, 0.2]" / 설명: apply_bandwidth_limit은 filter_order 상한을 검사하지 않으며(재현: 1024 통과), 기본 128은 48 kHz의 4.5–4.6 kHz에서 감쇠가 −37 dB(재현)로 REQ-W15의 −40 dB에 못 미치는 구간이 있다. 테스트는 16 kHz만 확인한다. / 제안: 상한 검사를 넣고 fs에 따라 탭 수를 스케일하며 전 샘플레이트를 테스트한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w144_codec.py:38 / 인용: "filter_order: int = 128,"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:232 / 인용: "spectral energy above 4.5 kHz < −40 dB"
  의존: 없음

- ID: UFB-F-65 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:343 / 인용: "if not (math.isfinite(sig) and 0.0 <= sig <= 0.1):" / 설명: 스키마는 position_sigma_m ≤ 100 mm, clock skew ≤ 64샘플을 허용하나(재현: 0.1/64 통과) REQ-W07/IF-W142는 5 mm·1샘플이고 w142는 경고 후 클램프한다. 검증을 통과한 설정값과 w142 적용값이 어긋난다. / 제안: 검증 한계를 0.005 m·1샘플로 맞추거나 stress 플래그를 둔다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:348 / 인용: "not (0 <= skew <= 64)"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:108 / 인용: "Position perturbation σ ≤ 5 mm; clock skew ≤ 1 sample at Fs=16kHz"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w142_array_geometry.py:30 / 인용: "MAX_ARRAY_PERTURBATION_SIGMA_M: float = 0.005  # 5 mm"
  의존: 없음

- ID: UFB-F-66 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:142 / 인용: "unknown fields trigger warning only" / 설명: validate()는 알 수 없는 최상위 필드를 경고 없이 버린다(재현: foo_bar → 경고 0). 오타 필드가 조용히 기본값으로 대체된다. / 제안: 허용 키 집합과 비교해 UserWarning을 낸다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:402 / 인용: "extras={k: raw_config[k] for k in EXTRA_TOP_LEVEL_KEYS if k in raw_config}"
  의존: 없음

- ID: UFB-F-67 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:244 / 인용: "if not scene_id.strip():" / 설명: source/receiver ID는 파일시스템 안전성을 검증하지만 scene_id는 공백만 검사해 '../../evil'이 통과한다(재현). w153은 이를 그대로 경로에 결합하므로 output_dir 밖에 쓸 수 있다. / 제안: scene_id에도 ENTITY_ID_PATTERN과 길이 제한을 적용한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:304 / 인용: "manifest_path = Path(output_dir) / scene_id / "scene_manifest.json""
  의존: 없음

- ID: UFB-F-68 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:386 / 인용: "speed_of_sound: float = float(raw_config.get("speed_of_sound", 343.0))" / 설명: AC-09 범위(330–350 m/s)를 검사하지 않아 NaN·음수가 통과한다(재현). / 제안: 유한성과 330–350 범위를 검증한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:18 / 인용: "343 m/s at 20°C (configurable 330–350 m/s)"
  의존: 없음

- ID: UFB-F-69 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:324 / 인용: "if room_type == "shoebox":" / 설명: corridor/hall은 동일한 L/W/H를 요구받으면서 위치 포함 검사가 빠지고(재현: x=999 통과), room.type 값 자체도 검증되지 않는다(재현: 'banana' 통과). / 제안: room.type을 열거로 검증하고 모든 직육면체형에 위치 검사를 적용한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:310 / 인용: "if room_type in ("shoebox", "corridor", "hall"):"
  의존: 없음

- ID: UFB-F-70 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:278 / 인용: "if "position" not in src and "motion" not in src:" / 설명: 키 존재만 보므로 position: None 소스가 통과하고(재현) 위치·motion이 모두 없는 장면이 만들어진다. / 제안: 값이 None이면 누락으로 처리한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:322 / 인용: "if "position" in ent and ent["position"] is not None:"
  의존: 없음

- ID: UFB-F-71 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:267 / 인용: "if len(sources_raw) < 1:" / 설명: AC-06(소스 ≤8), AC-07(채널 ≤64), AC-02/03(부피·치수) 상한을 검증하지 않아 20개 소스나 L=6000 m 방이 통과한다(재현). / 제안: 상한 검사를 추가하거나 W155 담당임을 명시하고 거기서 구현한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:15 / 인용: "| AC-06 | Maximum active sources | 8 simultaneous speech sources |"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:25 / 인용: "MAX_SOURCES: int = 8"
  의존: 없음

- ID: UFB-F-72 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:332 / 인용: "if per is not None and not (0.0 <= float(per) <=" / 설명: 숫자가 아닌 packet_error_rate는 field path 없는 일반 ValueError로 터져(재현) 'ValidationError with field path' 계약을 어긴다. / 제안: float 변환을 감싸 ValidationError로 변환한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:520 / 인용: "raises `ValidationError` on failure with field path in message"
  의존: 없음

- ID: UFB-F-73 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:514 / 인용: "`SceneConfigSchema`: versioned Pydantic model v{MAJOR}.{MINOR}.{PATCH}" / 설명: 구현은 Pydantic이 아닌 수동 검증기+dataclass이며 IF-W151이 요구하는 ValidationReport도 반환하지 않는다. / 제안: 설계를 구현에 맞추거나 스키마 모델·보고서를 도입한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:169 / 인용: "SceneConfig (validated, typed dataclass), ValidationReport"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:223 / 인용: "def validate(self, raw_config: dict) -> SceneConfig:"
  의존: 없음

- ID: UFB-F-74 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:248 / 인용: "if not isinstance(seed, int):" / 설명: bool이 int의 하위형이라 seed=True, ism_order=True가 통과한다(재현). skew 검사에는 bool 제외가 있어 일관성이 없다. / 제안: bool을 명시적으로 배제한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:370 / 인용: "if not isinstance(ism_order, int):"
  의존: 없음

- ID: UFB-F-75 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:492 / 인용: "Formula: seed_i = hash(str(global_seed) + name) & 0x7FFFFFFF" / 설명: docstring 식은 내장 hash()이고 이를 쓴다고 서술하지만 실제 구현은 sha256이라 자기모순이다. / 제안: 식을 sha256 기준으로 정정한다.
  의존: 없음

- ID: UFB-F-76 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:573 / 인용: "``extras`` (render / qc / reference_receiver) are flattened" / 설명: EXTRA_TOP_LEVEL_KEYS에는 mix도 포함되어 docstring·types.py 주석과 불일치한다. / 제안: mix를 주석에 추가한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:46 / 인용: "EXTRA_TOP_LEVEL_KEYS = ("render", "qc", "reference_receiver", "mix")"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:379 / 인용: "# render / qc / reference_receiver"
  의존: 없음

- ID: UFB-F-77 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:410 / 인용: "for item in pool.imap_unordered(_worker_fn, pending):" / 설명: 워커가 비정상 종료(os._exit, OOM-kill 등)하거나 SystemExit를 내면 결과가 유실되어 배치가 무한 대기한다(재현: 4작업 중 1개 종료 → 25 s 시한까지 미종료, 정상 실행은 0.8 s). REQ-W10의 '0 silent failures'를 위반한다. / 제안: ProcessPoolExecutor(BrokenProcessPool 감지)나 작업별 timeout을 쓰고 _worker_fn에서 SystemExit도 처리한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:308 / 인용: "except Exception as exc:  # pylint: disable=broad-except"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:156 / 인용: "all 1000 complete in ≤ 3600 s with 0 silent failures"
  의존: 없음

- ID: UFB-F-78 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:353 / 인용: "Per-job exceptions are recorded with a reason and do NOT halt the batch." / 설명: 한 작업의 결과가 pickle 불가하면 MaybeEncodingError가 imap에서 전파되어 배치 전체가 중단된다(재현: ABORT MaybeEncodingError). 해당 실패는 checkpoint에 기록되지 않는다. / 제안: 워커에서 요약만 반환하고 imap 반복을 try로 감싸 작업 실패로 기록한다.
  의존: 없음

- ID: UFB-F-79 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:295 / 인용: "# can call it without pickling the callable directly (lambdas aren't picklable)." / 설명: spawn 환경(Windows)에서는 Pool initargs도 pickle되므로 lambda simulate_fn은 워커 시작 단계에서 실패한다(재현). 주석의 우회 근거가 성립하지 않는다. / 제안: 주석을 정정하고 simulate_fn이 모듈 수준 함수여야 함을 검사한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:408 / 인용: "initargs=(self._simulate_fn,),"
  의존: 없음

- ID: UFB-F-80 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:457 / 인용: "output_dir:      Directory where outputs will be written." / 설명: output_dir는 mkdir에만 쓰이고 워커·검증은 cfg.output_dir를 사용한다(재현: 워커가 받은 값은 SOMEWHERE_ELSE). 호출자가 지정한 위치에 출력되지 않을 수 있다. / 제안: cfg.output_dir를 덮어쓰거나 불일치 시 오류를 낸다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:358 / 인용: "Path(self._output_dir).mkdir(parents=True, exist_ok=True)"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:189 / 인용: "cfg.output_dir, sid, expected_fingerprint=fp,"
  의존: 없음

- ID: UFB-F-81 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:96 / 인용: "if cfg.scene_id not in self._fingerprints:" / 설명: fingerprint·job이 scene_id로만 키잉되는데 중복 scene_id를 거부하지 않아 서로 다른 설정(seed 1/99)이 같은 fingerprint를 갖고 같은 출력 위치에 둘 다 완료로 집계된다(재현: n_completed=2, 중복그룹 ['d','d']). / 제안: 큐 생성 시 중복 scene_id를 ValueError로 거부한다.
  의존: 없음

- ID: UFB-F-82 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:162 / 인용: "self._skip.pop(scene_id, None)" / 설명: 완료된 작업이 캐시 _skip에 추가되지 않아 모두 완료 후에도 pending_count가 전체 수를 반환하고 재순회 시 재실행된다(재현: 2/2 완료 후 2). / 제안: mark_complete 시 _skip을 무효화하거나 완료 ID를 추가한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:201 / 인용: """"Number of configs that will be (re)run.""""
  의존: 없음

- ID: UFB-F-83 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:163 / 인용: "self._write_checkpoint()" / 설명: 작업마다 by_id dict와 전체 checkpoint JSON을 다시 만들어 O(N²)이다(재현: 500건 1.7 s, 2000건 19 s; 이차 외삽 시 100k 장면 약 13시간). CC-02의 100k 장면 목표 시간에 체크포인트 비용만으로 크게 가산된다. / 제안: append-only 체크포인트나 주기적 flush를 쓰고 by_id를 1회만 구축한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:157 / 인용: "by_id = {c.scene_id: c for c in self._configs}"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:28 / 인용: "Enables dataset of 100k scenes in ≤ 100 hours"
  의존: 없음

- ID: UFB-F-84 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:525 / 인용: "`JobQueue`: priority queue with checkpoint state" / 설명: 구현은 입력 순서대로 순회하며 우선순위 개념이 없다. / 제안: 설계에서 priority를 삭제하거나 구현한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:208 / 인용: "for cfg in self._configs:"
  의존: 없음

- ID: UFB-F-85 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:177 / 인용: "≥ 1000 scenes/hour on 8-core CPU; worker memory ≤ 4 GB; checkpoint enables resume" / 설명: 메모리 상한을 강제·측정하는 경로가 없고 track_resource_usage는 BatchExecutor에서 호출되지 않는다. / 제안: 워커 RSS를 기록·상한 검사하거나 제약을 벤치 항목으로 이관한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:252 / 인용: "def track_resource_usage(pid: Optional[int] = None) -> dict:"
  의존: 없음

- ID: UFB-F-86 / 축: 모호함 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:419 / 인용: "n_completed=total_done," / 설명: n_completed는 skip을 포함하지만 throughput은 신규 완료만 분자로 써 같은 요약 안에서 '완료'의 정의가 다르다. / 제안: n_completed를 신규분으로 두거나 필드 의미를 문서화한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:415 / 인용: "throughput = (n_completed / elapsed * 3600.0)"
  의존: 없음

- ID: UFB-F-87 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:289 / 인용: ""source_count": 1,          # single acoustic_summary covers one src/rec pair;" / 설명: 다중 화자 장면에서도 source_count가 항상 1로 기록되며 docstring의 'derived from acoustic_summary'와 다르다. 반환 dict에서 덮어쓰라는 안내는 이미 쓰인 파일에 반영되지 않는다. / 제안: source_count를 인자로 받아 기록한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:242 / 인용: ""source_count": int,       // derived from acoustic_summary"
  의존: 없음

- ID: UFB-F-88 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:243 / 인용: ""channel_count": int,      // len(audio_files)" / 설명: CC-06은 channel-major 다채널 WAV를 쓰므로 파일 수 ≠ 채널 수이다. 4채널 WAV 1개면 channel_count=1이 된다. / 제안: WAV 헤더 또는 수신기 설정에서 채널 수를 계산한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:291 / 인용: ""channel_count": len(audio_files),"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:32 / 인용: "32-bit float PCM WAV, channel-major"
  의존: 없음

- ID: UFB-F-89 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:171 / 인용: "all audio_files[] paths exist and are non-empty WAV files" / 설명: 누락 파일은 경고만 하고 빈 파일은 검사하지 않는다(재현: 0바이트 WAV 경고 0). 불완전 매니페스트가 정상으로 기록된다. / 제안: 존재·크기·WAV 헤더를 검사해 실패시킨다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:256 / 인용: "Missing audio/RIR paths trigger a warning but do NOT abort."
  의존: 없음

- ID: UFB-F-90 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:184 / 인용: "Schema v1.0; all file paths relative to output_dir" / 설명: 경로를 입력 그대로 기록해 상대화하지 않으며 테스트는 절대경로(tmpdir)를 정답으로 고정한다. / 제안: output_dir 기준 상대경로로 변환하고 테스트를 고친다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:292 / 인용: ""audio_files": [str(f) for f in audio_files],"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w153_metadata.py:309 / 인용: "assert manifest["audio_files"] == audio"
  의존: 없음

- ID: UFB-F-91 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:64 / 인용: "json.dump(data, fh, indent=2, cls=_SafeEncoder, ensure_ascii=False)" / 설명: allow_nan 기본값 때문에 RT60=NaN, SNR=-Infinity(add_self_noise가 무음에서 -inf 반환)가 비표준 JSON으로 저장된다(재현). CC-07의 machine-parseable JSON을 위반한다. / 제안: 비유한값을 null로 변환하고 allow_nan=False를 쓴다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w143_noise_gain.py:90 / 인용: "snr_db = float("-inf")"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:33 / 인용: "JSON (UTF-8, indented) | Human-readable; machine-parseable"
  의존: 없음

- ID: UFB-F-92 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:169 / 인용: "acoustic_summary{RT60, DRR, SNR, DOA[]}" / 설명: 구현 키는 DOA_az/DOA_el 스칼라라 DOA[] 배열 계약과 다르고 다중 소스·수신기 쌍을 표현할 수 없다. / 제안: 소스별 DOA[] 배열로 기록하거나 REQ를 개정한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:299 / 인용: ""DOA_az": acoustic_summary.doa_az_deg,"
  의존: 없음

- ID: UFB-F-93 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:135 / 인용: "event_timeline: Optional[List[dict]]," / 설명: W133 create_event_timeline은 Dict[str, dict]를 반환하므로 두 모듈 간 타입 계약이 다르다. / 제안: 한쪽 형식으로 통일한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w133_sync.py:190 / 인용: ") -> Dict[str, dict]:"
  의존: 없음

- ID: UFB-F-94 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:4 / 인용: "Implements UF-W153-01 through UF-W153-04:" / 설명: 헤더는 01~04라 하나 함수 5개와 'UF-W153-05 (bonus)'가 있다. / 제안: 헤더를 갱신한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w153_metadata.py:310 / 인용: "# UF-W153-05 (bonus): Dataset index"
  의존: 없음

- ID: UFB-F-95 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w154_visualization.py:137 / 인용: "if "position" in item and isinstance(item["position"], dict):" / 설명: w151이 허용하는 position=[x,y,z] 리스트 dict는 처리되지 않아 모든 소스·마이크가 (0,0)에 그려진다(재현: (0.0, 0.0)). REQ-W12 레이아웃 확인을 조용히 오도한다. / 제안: 리스트 position을 처리하고 해석 불가 시 오류를 낸다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w154_visualization.py:140 / 인용: "return float(item.get("x", 0.0)), float(item.get("z", 0.0))"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:98 / 인용: "Normalise a position given as ``[x, y, z]`` or"
  의존: 없음

- ID: UFB-F-96 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w154_visualization.py:268 / 인용: "# RT60 marker: first index where EDC ≤ −60 dB" / 설명: RT60 마커를 샘플 0 기준 인덱스로 그려 전파 지연이 포함되고(재현: 참값 0.3 s, 지연 62.5 ms → 0.363 s) fs 인자가 없어 초 단위 measured RT60과 대조할 수 없다. REQ-W12의 교차 기준을 검증하는 테스트도 없이 파일 생성만 확인한다. / 제안: fs와 rt60_measured를 받아 직접음 기준 초 축으로 표시하고 교차를 테스트한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:188 / 인용: "−60 dB line correctly intersects measured RT60 point"
  의존: 없음

- ID: UFB-F-97 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w154_visualization.py:279 / 인용: "ax1.set_ylim(bottom=max(np.nanmin(edc[np.isfinite(edc)]) - 5, -80)" / 설명: EDC 최솟값이 −55 dB보다 높으면 y축 하한이 −60 dB 위가 되어 −60 dB 선이 보이지 않는다. / 제안: 하한을 −65 dB 이하로 보장한다.
  의존: 없음

- ID: UFB-F-98 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w154_visualization.py:372 / 인용: "else f"{int(f/1000)} kHz"" / 설명: 비정수 kHz 대역(예: 2500 Hz)이 2 kHz로 표기된다. / 제안: f'{f/1000:g} kHz'로 표기한다.
  의존: 없음

- ID: UFB-F-99 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w154_visualization.py:80 / 인용: "assert Path(out).exists()" / 설명: REQ-W12 수락 기준(모든 소스·마이크가 경계 내 표시, 5 s 이내)을 단언하는 테스트가 없고 파일 존재·크기만 확인한다. / 제안: 그려진 좌표와 소요 시간을 단언한다.
  의존: 없음

- ID: UFB-F-100 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:207 / 인용: "DRR ≈ 20*log10(1.0/d) - 10*log10(1 - exp(-6.9/rt60))" / 설명: 부피·흡음이 없고 지수가 무차원이 아니며 RT60이 길수록 DRR이 커져 방향이 반대이다(재현 d=2 m: RT60 0.1~0.5 s −6.02 dB, 2 s −5.88, 5 s −4.76). 확산장에서는 임계거리 r_c≈0.057√(QV/RT60)에 따라 DRR이 감소해야 한다(https://en.wikipedia.org/wiki/Critical_distance). / 제안: DRR=20log10(r_c/d)로 교체하고 RT60 단조성 테스트를 추가한다.
  의존: 없음

- ID: UFB-F-101 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:198 / 인용: "acoustic plausibility checks (RT60 bounds, DRR range)" / 설명: 예측 DRR은 보고만 되고 어떤 범위와도 비교되지 않으며 허용 DRR 범위가 문서에 없다. AC-08의 최대 25 m 거리도 검사하지 않는다(재현: 42 m에서 경고·오류 0). / 제안: DRR 범위를 정의하고 DRR·최대 거리 검사를 구현한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:308 / 인용: "predicted_drr = _predict_drr_db(min_dist, rt60_sabine)"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/assumptions_and_constraints.md:17 / 인용: "| AC-08 | Source-mic distance range | 0.1 m – 25 m |"
  의존: 없음

- ID: UFB-F-102 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:376 / 인용: "for ref_id in config.impairments.keys():" / 설명: impairments 키를 소스 ID로 간주하지만 w151 스키마의 impairments는 type/packet_error_rate/array_errors 키를 쓰므로 w151을 통과한 설정이 완전성 검사에 실패한다(재현: "unknown source 'packet_error_rate'"). 두 모듈의 스키마가 상충한다. / 제안: impairments 스키마를 하나로 확정하고 검사를 맞춘다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w151_config.py:331 / 인용: "per = imp.get("packet_error_rate")"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:338 / 인용: "impairments block (if present) references only known source IDs."
  의존: 없음

- ID: UFB-F-103 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:276 / 인용: "if math.isinf(rt60_sabine) or rt60_sabine > _RT60_MAX_S:" / 설명: NaN 치수는 모든 비교가 False라 passed=True, 경고 0으로 통과한다(재현). 렌더링 전 게이트가 비유한 입력을 걸러내지 못한다. / 제안: 치수·RT60에 isfinite 검사를 추가해 error로 처리한다.
  의존: 없음

- ID: UFB-F-104 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:541 / 인용: "All surfaces fully absorbing (α=1) → RT60=0 (anechoic, valid); inconsistent material sum → warn" / 설명: Sabine 식은 α=1에서 0이 되지 않고(6×5×3 m에서 0.115 s), 구현은 10×1×1 m·α=1의 0.038 s를 error로 거부해(재현) 선언(valid)과 반대이다. 'inconsistent material sum → warn'은 미구현이며 테스트는 docstring '→ error'와 달리 isinstance만 확인한다. / 제안: 무향 조건을 명시적 유효 케이스로 처리하고 edge case·테스트를 일치시킨다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:281 / 인용: "elif rt60_sabine < _RT60_MIN_S:"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w155_validation.py:164 / 인용: "α=1.0 (perfectly absorptive) → RT60 very low → error."
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w155_validation.py:175 / 인용: "assert isinstance(report, PlausibilityReport)"
  의존: 없음

- ID: UFB-F-105 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:180 / 인용: "first_val = next(iter(materials.values()), None)" / 설명: 표면 재질이 없으면 임의의 첫 항목을 기본값으로 조용히 사용한다(재현: 존재하지 않는 표면명 α=0.9 → RT60 0.128 s, 경고 0). / 제안: 누락 표면은 error 또는 최소 warning으로 보고한다.
  의존: 없음

- ID: UFB-F-106 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:85 / 인용: "pos = entity.get("position", entity)" / 설명: position이 없는 motion 소스는 dict 자신이 위치로 해석되어 (0,0,0)이 된다(재현). 이동 소스의 근접·DRR 판정이 잘못된 좌표로 계산된다. / 제안: position 부재 시 None을 반환하거나 motion 시작점을 사용한다.
  의존: 없음

- ID: UFB-F-107 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:538 / 인용: "Input: `room`: RoomGeometry;" / 설명: RoomGeometry에는 MeshRoom이 포함되지만 구현은 치수를 0으로 보아 부피 0·RT60 inf 오류를 낸다(재현). 유효한 메시 장면도 항상 실패한다. / 제안: 메시 부피·표면적을 계산하거나 미지원을 명시적으로 알린다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:67 / 인용: "return {"L": 0.0, "W": 0.0, "H": 0.0}"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:90 / 인용: "RoomGeometry = Union[RoomPrimitive, MeshRoom]"
  의존: 없음

- ID: UFB-F-108 / 축: 오류 / 심각도: WARN
  위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w155_validation.py:80 / 인용: "mat = _make_material(alpha_500=0.20, name="concrete")   # moderate absorption" / 설명: 주석은 '콘크리트 α≈0.02'라 하지만 실제 값은 0.20이며, α=0.02에서는 같은 방이 RT60 5.75 s로 passed=False이다(재현). REQ-W02의 콘크리트 사례가 게이트에 거부되는 사실이 테스트에 드러나지 않는다. / 제안: 이름·주석을 실제 α에 맞추고 α=0.02 사례를 별도 테스트로 추가한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w155_validation.py:79 / 인용: "# Concrete: α ≈ 0.02 at 500 Hz → RT60 should be in plausible range"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:31 / 인용: "Given a concrete material (α ≈ 0.02 at 500 Hz)"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:398 / 인용: "# --- Normal shoebox, concrete walls (α≈0.02) ---"
  의존: 없음

- ID: UFB-F-109 / 축: 오류 / 심각도: INFO
  위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:197 / 인용: "ValidationResult {passed: bool, warnings: List[str], errors: List[str]}" / 설명: IF는 ValidationResult, UF/코드는 PlausibilityReport이고 완전성 검사는 {passed, missing_refs} dict라 출력 계약이 다르다. UF의 predicted_RT60과 코드 predicted_rt60_s 필드명도 다르다. / 제안: 출력 타입·필드명을 하나로 통일한다.
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/uf.md:539 / 인용: "`PlausibilityReport` {passed: bool, predicted_RT60: float, predicted_DRR_db: float"
  추가 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:428 / 인용: "predicted_rt60_s: float"
  의존: 없음

### UNVERIFIABLE

- ID: UFB-U-01 / 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/if_list.md:16, :41 / 확인에 필요한 정보: `[NEW — see R-03]`, `[NEW — see R-02]`가 가리키는 R-02/R-03 원문(매니페스트에 정의 없음)
- ID: UFB-U-02 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:41, C:/Users/user/AI_workspace/audioSeparation/src/simulator/types.py:403 / 확인에 필요한 정보: `design §4.5, F-08`, `F-08, F-11`의 원 설계·감사 문서
- ID: UFB-U-03 / 위치: C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w151_config.py:340, C:/Users/user/AI_workspace/audioSeparation/tests/unit/test_w144_codec.py:106 / 확인에 필요한 정보: `Audit F-02 / design §3.1`, `Design doc §8`의 원문. allow_stress 예외가 REQ-W15(PER 0–20%)에 대해 승인됐는지 여부
- ID: UFB-U-04 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w152_batch.py:55 / 확인에 필요한 정보: `v2 manifests`(simulator/scene_io.py) 스키마와 w153 write_scene_manifest 1.0.0의 관계 — w153 매니페스트가 verify_scene_output을 통과하는지
- ID: UFB-U-05 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w155_validation.py:73 / 확인에 필요한 정보: W155가 가정한 표면 ID(floor/ceiling/front/back/left/right)와 W111 surface_ids의 일치 여부(w111 소스 필요)
- ID: UFB-U-06 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w134_dynamic_render.py:288 / 확인에 필요한 정보: render_dynamic_scene(스텁 RIR)이 실제 산출 데이터 생성 경로에서 호출되는지(오케스트레이터 소스 필요)
- ID: UFB-U-07 / 위치: C:/Users/user/AI_workspace/audioSeparation/src/simulator/uf/w132_receiver_trajectory.py:40 / 확인에 필요한 정보: 잘못된 yaw 축 쿼터니언이 W121 DOA·BRIR 계산에 소비되는지(w114/w121 소스 필요)
- ID: UFB-U-08 / 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:19 / 확인에 필요한 정보: REQ별 Evidence 파일(geometry_validation_log.json, reproducibility_hash_log.csv, batch_runtime_log.json 등)의 실재와 내용
- ID: UFB-U-09 / 위치: C:/Users/user/AI_workspace/audioSeparation/W100000/requirements.md:154 / 확인에 필요한 정보: 처리량(≥1000 scenes/hour)과 4 GB 메모리 달성 여부 — 벤치 기록 필요

### 감사 커버리지
- 읽은 파일: 매니페스트 27개 전부(전문) — W100000/{assumptions_and_constraints,if_list,requirements,uf}.md, src/simulator/types.py, src/simulator/uf/w131·w132·w133·w134·w141·w142·w143·w144·w151·w152·w153·w154·w155, tests/unit/test_w131·w141·w142·w143·w144·w151·w153·w154·w155
- 실행 재현: '재현' 항목은 프로젝트 .venv로 매니페스트 모듈을 import해(-B, 바이트코드 미기록) 확인. w152 재현 시 config_resolver·scene_io가 간접 import됨(내용 미열람). 스크립트: 본 폴더 r1.py~r5.py
- 파일 실재 확인: git ls-files/ls/find로 파일명만 확인(uf_detail_motion.md, 선언된 테스트 경로)
- 웹 대조(WebSearch 결과 수준, 원문 표준은 미열람): 지향성 계수, ISO 354 대역, Maekawa N 부호, AES17 dBFS, 임계거리, CIPIC 45명(일치 — https://www.ece.ucdavis.edu/cipic/wp-content/uploads/sites/12/2015/04/cipic_WASSAP_2001_143.pdf)
- 매니페스트 외 지시 파일로 CLAUDE.md·AGENTS.md만 읽음(감사 근거로 사용하지 않음)
- 못 읽은 파일과 사유: 없음. 기존 pytest 스위트는 실행하지 않음
