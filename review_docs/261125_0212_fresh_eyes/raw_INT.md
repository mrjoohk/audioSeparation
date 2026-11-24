### 발견
- ID: INT-F-01 / 축: 오류 / 심각도: WARN
  위치: app.py:318 ; app.py:455 / 인용: "gr.update(value=v["sample_rate"])" ; "[str(r) for r in VALID_SAMPLE_RATES], value="16000"" / 설명: 설정 가져오기가 문자열 선택지 드롭다운에 정수(16000)를 넣어, 가져온 뒤 Generate Scene/Export가 Gradio 검증에서 실패한다. Gradio 6.32 실제 브라우저에서 유효한 JSON을 가져오자 Sample Rate가 공란이 되고 'Value: 16000 is not in the list of choices' 오류로 실행되지 않았다(gradio_client export 호출도 같은 오류). / 제안: 가져오기에서 `str(v["sample_rate"])`를 넘기고 실제 gradio 컴포넌트의 preprocess를 거치는 시험을 둔다.
  의존: 없음
- ID: INT-F-02 / 축: 오류 / 심각도: WARN
  위치: tests/unit/test_app_callbacks.py:26 ; design_md/W100000/W1_audit_remediation_design.md:303 / 인용: "fake.update = lambda **kw: kw" ; "콜백 로직을 순수 모듈로 옮겨 시험한다" / 설명: GUI 시험이 gradio 전체를 MagicMock으로 바꿔 위젯 검증(선택지·타입)을 건너뛰므로, INT-F-01처럼 가져오기 후 실행이 실패하는 결함이 있어도 시험이 모두 통과한다. 설계 §4.6의 F-07 왕복 수용 증거가 실제 UI 경로를 덮지 않는다. / 제안: gradio가 로드되는 환경에서는 실제 Blocks를 띄워 import_config→run_single_scene을 잇는 시험을 추가한다.
  의존: 없음
- ID: INT-F-03 / 축: 오류 / 심각도: WARN
  위치: app.py:337 ; src/simulator/config_resolver.py:384 / 인용: "is not a preset; it is kept in the config." ; "mats["default"] = edits["material"]" / 설명: 프리셋이 아닌 재질(anechoic, {"alpha":[...]})을 가져오면 '보존된다'고 표시하지만, 위젯의 이전 값(concrete)이 병합되어 재질이 덮인다. 재현: 두 재질 모두 가져온 뒤 무편집 export 결과가 materials={'default':'concrete'}였다. / 제안: 프리셋 밖 재질은 편집값에서 material을 빼거나 원본 유지 표식을 사용한다.
  의존: 없음
- ID: INT-F-04 / 축: 오류 / 심각도: WARN
  위치: app.py:306 ; src/simulator/config_resolver.py:334 ; design_md/W100000/W1_audit_remediation_design.md:178 / 인용: "return 1.0" ; "if orig_l is None or not np.allclose(orig_l, pos, atol=5e-3):" ; "편집기가 다루는 필드만 바꾼다." / 설명: `motion.position`만 가진 정적 음원(설계 §2가 허용)을 가져오면 편집기가 (1,1,1)을 표시하고, 무편집 실행·내보내기에서 position=[1,1,1]을 넣고 motion.position을 지운다. 재현: motion.position=[4,1.5,3]이 조용히 [1,1,1]로 바뀌고 서명도 달라진다. / 제안: 편집기가 표시하지 못한 엔터티는 사용자가 값을 바꾸기 전에는 병합 대상에서 제외하고, editor_view가 motion.position도 읽게 한다.
  의존: 없음
- ID: INT-F-05 / 축: 오류 / 심각도: WARN
  위치: app.py:143 ; app.py:144 ; design_md/W100000/W1_audit_remediation_design.md:54 / 인용: "yaxis=dict(title="Y (m)", range=[0, W])" ; "zaxis=dict(title="Z (m)", range=[0, H])" ; "`y∈[0,H]`, `z∈[0,W]`이다" / 설명: 3D 미리보기가 Y축을 폭 W, Z축을 높이 H로 그리지만 위치 데이터는 Y-up(y=높이, z=폭)을 그대로 넣어 방과 엔터티의 축이 뒤바뀐다. 예: W=4, H=3에서 z=3.5인 정상 수음기가 축 범위 [0,3] 밖이며, Zoom 탭의 테이블·TV도 같은 축을 쓴다. / 제안: _room_edges와 축 범위를 (x=L, y=H, z=W)로 맞추거나 표시할 때 y/z를 교환한다.
  의존: 없음
- ID: INT-F-06 / 축: 오류 / 심각도: WARN
  위치: app.py:9 ; app.py:937 / 인용: "pip install gradio>=4.0 plotly>=5.0" ; "theme=gr.themes.Soft()," / 설명: `theme`는 Gradio 6에서 Blocks 생성자에서 launch()로 옮겨진 인자인데 선언된 하한은 4.0(pyproject도 동일)이라, 4.x/5.x에서는 launch()가 받지 않는 인자로 `python app.py`가 실패한다. 검증 URL: https://www.gradio.app/guides/gradio-6-migration-guide (4.x/5.x 직접 실행은 하지 않음). / 제안: 의존성을 gradio>=6으로 올리거나 theme 전달을 버전에 맞게 분기한다.
  의존: 없음
- ID: INT-F-07 / 축: 오류 / 심각도: WARN
  위치: src/simulator/scene_io.py:183 ; src/simulator/scene_io.py:185 ; USER_MANUAL.md:766 / 인용: "qdir = self.output_root / QUARANTINE_DIRNAME / self.scene_id" ; "shutil.rmtree(qdir, ignore_errors=True)" ; "ID는 영문·숫자·`.`·`-`·단일 `_`만 쓸 수 있고" / 설명: scene_id에는 ID 패턴 검사가 없고(음원·수음기 ID만 검사) 경로에 그대로 결합되어, scene_id='../victim'·'../../outside'이면 QC 실패 격리 과정이 출력 루트 안의 기존 씬과 루트 밖 폴더를 rmtree로 지운다. 격리된 시험 폴더에서 두 경우 모두 기존 파일이 삭제되는 것을 재현했다. / 제안: scene_id에도 ENTITY_ID_PATTERN을 적용하고 SceneStaging에서 경로가 output_root 하위인지 확인한다.
  의존: 없음
- ID: INT-F-08 / 축: 오류 / 심각도: WARN
  위치: src/simulator/scene_io.py:163 ; src/simulator/scene_io.py:164 ; design_md/W100000/W1_audit_remediation_design.md:154 / 인용: "os.replace(self.final_dir, trash)" ; "os.replace(self.dir, self.final_dir)" ; "기존 `<root>/<scene_id>`를 `.trash`로 옮기고" / 설명: 두 번째 replace가 실패하면(Windows 파일 잠금 등) 예외 처리의 discard()가 새 결과를 지우고 이전 정상 결과는 `.staging/trash-*`에 남아 최종 씬 폴더가 사라진다(모의 실패로 재현). '원자적 확정'이 실패 경로에서 성립하지 않고 설계의 `.trash` 위치와도 다르다. / 제안: 두 번째 replace 실패 시 trash를 final_dir로 되돌린다.
  의존: 없음
- ID: INT-F-09 / 축: 오류 / 심각도: WARN
  위치: src/simulator/scene_pipeline.py:266 ; design_md/W100000/W1_audit_remediation_design.md:102 / 인용: "yaw = float(r.get("yaw_deg", 0.0))" ; "수음기 좌표계(방향 쿼터니언 적용 후)에서 `az = atan2(dx, dz)`" / 설명: 지향성·바이노럴은 `yaw_deg`로 회전하지만 DOA 라벨은 정적 궤적의 쿼터니언으로 계산되어 yaw가 반영되지 않는다. 재현: yaw_deg 0과 90의 cardioid/binaural 수음기에서 doa_az_deg가 모두 −126.87°로 같다. / 제안: yaw_deg를 수음기 orientation_quat에 반영하거나 pairs·doa_trace 라벨에 적용한다.
  의존: 없음
- ID: INT-F-10 / 축: 모호함 / 심각도: WARN
  위치: W100000/requirements.md:79 ; design_md/W100000/W1_audit_remediation_design.md:102 ; design_md/W100000/W1_audit_remediation_design.md:318 / 인용: "Given source at 90° azimuth (right)" ; "`az = atan2(dx, dz)`" ; "좌표 규약은 전방 +z, 오른쪽 귀 −x다." / 설명: 요구사항은 방위 +90°를 오른쪽으로 쓰지만 매니페스트 DOA 규약(+x 쪽이 양수)과 '오른쪽 귀 −x'를 합치면 오른쪽 음원은 −90°로 기록된다(재현: −x쪽 음원이 −90.0°). 요구사항과 라벨의 방위 부호가 하나로 정의되지 않았다. / 제안: 방위 부호 규약을 한 곳에 정의하고 요구사항·HRTF·라벨이 이를 참조하게 한다.
  의존: 없음
- ID: INT-F-11 / 축: 오류 / 심각도: WARN
  위치: src/simulator/config_resolver.py:262 ; src/simulator/config_resolver.py:281 / 인용: "path = src.get("signal_path")" ; "settings or an input file does." / 설명: asset_hashes가 음원 WAV만 해시해 `receivers[].hrtf.sofa` 내용이 지문에 들어가지 않는다. 재현: SOFA 파일 내용을 바꿔도 render_fingerprint가 같아 재개 시 낡은 바이노럴 산출물을 재사용할 수 있다. / 제안: SOFA 파일도 asset 해시에 넣고 경로 문자열은 지문 본문에서 제외한다.
  의존: 없음
- ID: INT-F-12 / 축: 오류 / 심각도: WARN
  위치: src/simulator/scene_pipeline.py:406 ; design_md/W100000/W1_audit_remediation_design.md:163 / 인용: "assets[m["source_id"]] = None" ; "`fingerprint = sha256(canonical_json(" / 설명: 메모리 배열(source_signals) 입력은 내용과 무관하게 None으로 들어가, 서로 다른 배열을 넣은 두 렌더의 지문이 같다(재현). 입력이 바뀌면 지문이 달라진다는 계약(매뉴얼 §7 fingerprint)이 깨진다. / 제안: 배열 바이트의 SHA-256을 assets에 넣거나 배열 입력 씬의 지문을 재사용 불가로 표시한다.
  의존: 없음
- ID: INT-F-13 / 축: 오류 / 심각도: WARN
  위치: src/simulator/config_resolver.py:506 ; design_md/W100000/W1_audit_remediation_design.md:179 / 인용: "report["fingerprint"] = render_fingerprint(raw)" ; "미리보기·실행·왕복 비교에 쓴다" / 설명: 미지의 최상위 키가 있으면 preflight는 '무시'라고 경고하면서 지문에는 포함하고, 실행은 검증기가 키를 버린 설정으로 지문을 만든다. 재현: foo=1 추가 시 preflight 지문과 매니페스트 fingerprint가 다르다. / 제안: 지문 계산 전에 KNOWN_TOP_LEVEL_KEYS 밖의 키를 제거한다.
  의존: 없음
- ID: INT-F-14 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:177 ; src/simulator/config_resolver.py:135 / 인용: "정적 운동에 위치 주입, 해석된 dict 반환" ; "src["motion"] = _motion_with_defaults(src)" / 설명: 설계의 resolve_config는 정적 운동에 위치를 주입한다고 하나 코드는 하지 않는다(주입은 dynamics._motion_kwargs). 그래서 렌더가 동일한 `position` 표기와 `motion.position` 표기의 지문이 다르다(재현). / 제안: resolve_config에서 정적 위치를 한 표기로 정규화한다.
  의존: 없음
- ID: INT-F-15 / 축: 오류 / 심각도: WARN
  위치: src/simulator/config_resolver.py:176 ; design_md/W100000/W1_audit_remediation_design.md:54 / 인용: "rendered with shoebox ISM over its bounding box" ; "방 밖 좌표는 설정 검증에서 오류로 처리한다." / 설명: preflight가 실행 시 실패하는 설정을 ok=True로 통과시킨다: 방 밖 motion.position, hall의 방 밖 position, 씬 길이를 넘는 onset_s, mesh 방('ISM 근사 렌더'로 표기)은 실행이 ValueError로 끝나는 것을 재현했다. dynamic_v1의 fs 비배수 tick_rate(22050/100)도 preflight를 통과하지만 scene_pipeline.py:441의 조건에 걸린다. / 제안: 이 조건들을 검증기/check_profile로 옮기고 지원 방 종류를 화이트리스트로 제한한다.
  의존: 없음
- ID: INT-F-16 / 축: 오류 / 심각도: WARN
  위치: src/simulator/config_resolver.py:231 ; src/simulator/config_resolver.py:476 / 인용: "all(0.0 <= float(x) <= 1.0 for x in a)" ; "errors, approx, warns = check_profile(resolved)" / 설명: alpha에 숫자가 아닌 값이 있으면 check_profile의 float()가 try 밖에서 ValueError를 내 preflight가 보고서 대신 예외로 끝난다(재현). GUI import_config의 preflight 호출도 보호되지 않는다. / 제안: alpha 변환 오류를 errors 항목으로 잡는다.
  의존: 없음
- ID: INT-F-17 / 축: 오류 / 심각도: WARN
  위치: src/simulator/config_resolver.py:490 / 인용: "C = len(resolved.get("receivers") or [])" / 설명: 작업량 추정이 바이노럴 수음기를 1채널로 세어 쌍 수·저장량을 절반으로 낸다. 재현: 바이노럴 1개 씬에서 추정 1,151,988 B, 실제 2,282,567 B. / 제안: 바이노럴 수음기는 2채널로 계산한다.
  의존: 없음
- ID: INT-F-18 / 축: 오류 / 심각도: WARN
  위치: src/simulator/scene_pipeline.py:745 ; design_md/W100000/W1_audit_remediation_design.md:42 / 인용: ""gain_db", "noise_floor_dbfs", "clip_threshold_dbfs", "sensitivity_db", "agc_enabled")}}" ; "근사 처리를 할 때는 결과 메타데이터에 남긴다." / 설명: 범위 밖 장치 값은 UF에서 −70~−30 dBFS, −20~+30 dB로 잘리는데 매니페스트에는 요청값이 실려 적용값과 다르다. 재현: gain 60 dB 요청은 실제 30.0 dB, 잡음 −120은 −70.0 dBFS인데 device는 60/−120이고 plausibility.warnings·qc.flags는 비어 있다. / 제안: 범위를 설정 검증에서 오류로 처리하거나 유효값을 매니페스트에 기록한다.
  의존: 없음
- ID: INT-F-19 / 축: 오류 / 심각도: WARN
  위치: src/simulator/if_modules/capture.py:231 ; design_md/W100000/W1_audit_remediation_design.md:95 / 인용: ""applied": imp_type != "none"" ; "`device.nonlinear_applied`와 `clipped_samples`로 기록한다" / 설명: 설계는 비선형 단계가 '실제로 샘플을 바꿨는지' 기록하라고 하나, 코드는 type만 보고 applied=True로 둔다. PER 미지정 packet_loss와 대역폭 미지정 bandwidth가 무처리인데도 nonlinear_applied=True가 되는 것을 재현했고 선형 대역 제한도 비선형으로 기록된다. / 제안: 실제로 처리된 채널이 있을 때만 applied를 세우고 선형/비선형을 구분한다.
  의존: 없음
- ID: INT-F-20 / 축: 오류 / 심각도: WARN
  위치: src/simulator/if_modules/capture.py:250 / 인용: "metadata["n_dropped_segments"] = n_dropped" / 설명: 채널마다 다른 시드로 패킷 손실을 걸면서 같은 키를 덮어써 매니페스트에는 마지막 채널의 손실 수만 남는다. / 제안: 채널별 리스트로 기록한다.
  의존: 없음
- ID: INT-F-21 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:95 ; src/simulator/scene_pipeline.py:67 / 인용: "≤ 1e-5 · max(1, peak)`" ; "SUM_TOLERANCE_REL = 1e-4" / 설명: 성분 합 QC 허용치가 설계(1e-5·max(1,peak))와 구현(1e-4·peak, 정규화 기준도 다름)에서 다르다. / 제안: 허용치를 한 값으로 맞추고 설계·코드 중 정본을 정한다.
  의존: 없음
- ID: INT-F-22 / 축: 억지 / 심각도: WARN
  위치: src/simulator/scene_pipeline.py:518 ; src/simulator/if_modules/propagation.py:141 / 인용: "QC: component sum against the independent float32 render path" ; "if cache_key in self._rir_cache:" / 설명: '독립 렌더 경로'라고 하지만 같은 엔진의 _rir_cache에 있는 동일 RIR과 동일 건조 신호를 다시 합성할 뿐이라 RIR 생성 오류(N-06·N-07류)는 검출할 수 없다. 이후 mix_pre는 refs.sum(axis=0)으로 정의되어 설계의 열화 전 성분 합 검사는 구성상 항상 성립한다. / 제안: '컨볼루션 경로 일치 검사'로 범위를 명시하거나 캐시 없는 별도 구현과 비교한다.
  의존: 없음
- ID: INT-F-23 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:79 ; src/simulator/scene_pipeline.py:621 / 인용: "라벨 정렬 허용치는 **1 ms 미만**이다." ; "> 1 + kernel_hw or not pre_ok" / 설명: QC 라벨 정렬 허용치가 바이노럴 수음기가 하나라도 있으면 씬의 모든 쌍에 65샘플(16 kHz에서 4.06 ms), 분수 지연이면 17샘플(1.06 ms)이 되어 §3.2의 1 ms 미만 규칙을 넘는다. §11은 '커널 반폭만큼 넓힌다'고만 하고 §3.2와의 관계를 정하지 않았다. / 제안: 허용치를 해당 수음기에만 적용하고 커널 중심을 보정해 1 ms 미만으로 검사하거나 §3.2를 개정한다.
  의존: 없음
- ID: INT-F-24 / 축: 오류 / 심각도: WARN
  위치: src/simulator/scene_pipeline.py:740 ; design_md/W100000/W1_audit_remediation_design.md:56 / 인용: ""validated_quantities": VALIDATED_QUANTITIES," ; "`static_v1`의 검증된 물리량은 직접파 지연·감쇠, 이미지 소스 지연, 대역 무관 RT60·DRR로 한정하고" / 설명: static_v1용 상수 목록이 dynamic_v1 씬에도 그대로 실린다(재현: 성분 합 QC가 not_applicable인 dynamic 매니페스트에 네 항목이 모두 있음). band_reverb·hall 근사 방에도 같은 목록이 들어간다. / 제안: 프로필·렌더 옵션별로 validated_quantities를 구성한다.
  의존: 없음
- ID: INT-F-25 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:67 ; src/simulator/scene_pipeline.py:167 / 인용: "활성 구간 RMS를 이 값으로 맞춘다" ; "cur = _rms(sig)" / 설명: 레벨 정규화가 배치(절단) 전 신호 전체 RMS로 계산되어 잘린 신호의 활성 구간 RMS가 목표와 다르다. 재현: 절단된 극단 사례에서 level_dbfs=−20인데 배치 구간은 −73.6 dBFS(AES17)였고 매니페스트에는 −20으로 남는다. / 제안: n_place만큼 자른 뒤 RMS를 재거나 실제 레벨을 기록한다.
  의존: 없음
- ID: INT-F-26 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:65 ; design_md/W100000/W1_audit_remediation_design.md:137 ; src/simulator/scene_pipeline.py:66 / 인용: "시드 기반 백색잡음(−40 dBFS RMS)" ; "dBFS 규약은 AES17이다." ; "(−40 dBFS RMS)" / 설명: RMS 0.01은 문서가 선언한 AES17 규약으로 −37.0 dBFS다(실측 −37.00). 같은 문서 안에서 두 dBFS 기준이 섞였다. / 제안: −37 dBFS로 고치거나 std를 0.00707로 바꾼다.
  의존: 없음
- ID: INT-F-27 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:98 ; design_md/W100000/W1_audit_remediation_design.md:89 ; src/simulator/scene_pipeline.py:602 / 인용: "`snr_db[s] = 10·log10( P(y_s,ref) / P(noise_ref) )`" ; "자체잡음 단계에서 더한 잡음(이득 적용 후)" ; "noise_pre[ref_idx, a:b]" / 설명: 설계의 noise는 이득 적용 후 성분인데 코드는 감도 적용 참조와 이득 전 잡음의 비를 쓴다. 설계 식을 문자대로 쓰면 이득이 0 dB가 아닌 채널에서 값이 달라진다. / 제안: 설계 §3.3의 SNR 식을 코드 정의(감도 적용·이득 전)로 고친다.
  의존: 없음
- ID: INT-F-28 / 축: 오류 / 심각도: WARN
  위치: USER_MANUAL.md:727 ; tests/integration/test_e2e_contract.py:73 / 인용: "`Σ reference == mixture − noise`가 성립한다(클리핑·코덱이 없을 때)" ; "noise-free, unit-gain device" / 설명: gain_db나 sensitivity_db가 0이 아니거나 AGC를 켜면 성립하지 않는다. 재현: gain 12 dB에서 잔차가 혼합음 피크의 75 %였다. / 제안: 단위 이득·감도, AGC 꺼짐 조건을 명시한다.
  의존: 없음
- ID: INT-F-29 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:112 ; src/simulator/scene_pipeline.py:93 ; design_md/W100000/W1_audit_remediation_design.md:106 / 인용: "signal{kind, path?, sha256?, resampled_from?}" ; "meta = {"kind": "file", "path": path" ; "경로는 모두 **출력 루트 기준 상대 경로**다." / 설명: 매니페스트 sources에 선언된 중첩 `signal{}` 객체가 없고 kind·path·sha256이 최상위에 펼쳐져 있으며, path는 사용자가 준 경로가 그대로 들어간다. 스키마 계약과 '모두 상대 경로' 규칙 모두와 어긋난다. / 제안: 스키마 문서를 실제 구조로 고치고 입력 자산 경로의 예외를 명시하거나 상대화한다.
  의존: 없음
- ID: INT-F-30 / 축: 오류 / 심각도: WARN
  위치: W100000/if_list.md:200 ; src/simulator/if_modules/scene_world.py:165 ; src/simulator/scene_pipeline.py:424 / 인용: "IF-W122 (blocked if validation fails)" ; "warnings.warn(" ; "plausibility = builder.validate()" / 설명: 선언된 차단 불변식이 구현되지 않아 plausibility.passed=False여도 렌더·확정이 계속된다. 재현: 10×10×10 m 콘크리트(예측 RT60 8.94 s)와 30×20×10 m(6000 m³)가 plausibility 오류를 가진 채 status=completed로 확정된다. / 제안: plausibility 실패를 프로필 거부로 연결하거나 IF-W155 제약을 경고로 개정한다.
  의존: 없음
- ID: INT-F-31 / 축: 오류 / 심각도: WARN
  위치: W100000/requirements.md:13 ; W100000/verification_plan.md:158 / 인용: "Room volume 10–5000 m³" ; "tiny room (2×2×2 m)" / 설명: E2E-04는 8 m³ 방이 예외 없이 비어 있지 않은 WAV를 내야 한다고 하지만 REQ-W01 하한은 10 m³라 두 기준이 동시에 성립할 수 없다. 코드는 8 m³를 plausibility.passed=True로 통과시키고 6000 m³도 렌더한다(재현). / 제안: 부피 검사를 검증기에 넣고 E2E-04의 방 크기를 범위 안으로 바꾼다.
  의존: 없음
- ID: INT-F-32 / 축: 오류 / 심각도: WARN
  위치: W100000/verification_plan.md:158 ; W100000/requirements.md:60 / 인용: "max-reverb room (RT60=5 s)" ; "RIR duration ≤ 4.0 s; energy must decay ≥ 60 dB from peak to end" / 설명: RT60 5 s이면 4 s 안의 감쇠는 약 48 dB라 4 s 상한·60 dB 감쇠 조건과 E2E-04가 양립하지 않는다. Sabine 8.94 s 방에서 measured RT60이 4.000 s로 포화되는 것도 확인했다. / 제안: E2E-04 최대 RT60을 4 s 미만으로 낮추거나 RIR 상한·감쇠 기준에 예외를 둔다.
  의존: 없음
- ID: INT-F-33 / 축: 오류 / 심각도: WARN
  위치: W100000/verification_plan.md:99 ; W100000/verification_plan.md:96 / 인용: "DRR > 0 dB (direct path stronger than average reverb)" ; "shoebox 5×4×3, concrete walls" / 설명: 콘크리트 5×4×3 m에서 DRR은 크게 음수라(2.24 m 거리 실행값 −16.4 dB) 통과 기준이 일반 배치에서 성립하지 않으며 거리 조건도 없다. DRR(에너지비) 정의와 괄호 설명('평균 잔향보다 강함')도 서로 다르다. / 제안: 거리·재질 조건을 정하거나 '직접파 피크 > 평균 잔향 진폭'처럼 다른 지표로 정의한다.
  의존: 없음
- ID: INT-F-34 / 축: 오류 / 심각도: WARN
  위치: W100000/verification_plan.md:43 / 인용: "air_atten ≈ 0.12 dB (ISO 9613)" / 설명: ISO 9613-1 식으로 계산하면 4 kHz·10 m는 10 °C/70 % 0.33 dB, 20 °C/50 % 0.30 dB, 20 °C/70 % 0.23 dB이고(0~40 °C·10~100 % 격자 최솟값도 0.19 dB) 참고 표(CCRMA)도 0.12 dB와 맞지 않는다. 저장소 시험은 같은 조건에서 0.360 dB를 기대해(tests/unit/test_w121_direct_path.py:204) 계획의 ±0.01 dB와 모순된다. 검증 URL: https://ccrma.stanford.edu/~jos/pasp/Air_Absorption.html / 제안: 온·습도를 명시하고 기대값을 ISO 계산값으로 고친다.
  의존: 없음
- ID: INT-F-35 / 축: 오류 / 심각도: WARN
  위치: W100000/verification_plan.md:32 ; W100000/requirements.md:31 ; USER_MANUAL.md:1033 / 인용: "concrete α=[0.02,0.02,0.03,0.04,0.05,0.05]" ; "concrete material (α ≈ 0.02 at 500 Hz)" ; "| concrete | 0.01 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 |" / 설명: 콘크리트 500 Hz 흡음률이 문서마다 0.03/0.02로 다르다. 매뉴얼 부록은 carpet(500 Hz 0.57, 코드 0.14)·acoustic_tile(0.81, 코드 0.50) 값도 실제 MaterialDB와 다르다. / 제안: MaterialDB 값을 정본으로 세 문서를 갱신한다.
  의존: 없음
- ID: INT-F-36 / 축: 오류 / 심각도: WARN
  위치: USER_MANUAL.md:776 ; USER_MANUAL.md:780 ; USER_MANUAL.md:369 / 인용: "| `concrete` | 매우 반사적 | ~0.6–1.0 s |" ; "| `carpet` | 흡음 | ~0.15–0.3 s |" ; "RT60=0.381s" / 설명: 코드 estimate_sabine_rt60(6×4×2.8 m)는 concrete 3.47, brick 3.47, glass 0.58, wood 1.04, carpet 0.74, acoustic_tile 0.21 s이고 Zoom 4인 concrete 렌더 실측도 3.48 s다. 표와 예시 출력(concrete 0.31~0.42 s)은 최대 약 9배 다르다. / 제안: 재질 표와 예상 출력을 실행값으로 다시 작성한다.
  의존: 없음
- ID: INT-F-37 / 축: 환각 / 심각도: WARN
  위치: USER_MANUAL.md:678 ; USER_MANUAL.md:680 ; USER_MANUAL.md:873 / 인용: "| `table` | reflective | 반사 (RT60 증가) |" ; "| `chair` | absorptive | 흡음 (RT60 감소) |" ; "의자 장애물(absorptive)을 더 추가하세요" / 설명: 코드에서 장애물은 직접파 차폐에만 쓰이고 반사·Sabine RT60에 들어가지 않는다. 재현: 경로 밖 의자 5개 또는 테이블 추가 전후 RT60·DRR이 완전히 같고, 경로를 막는 물체는 reflective/absorptive/occluding 어느 역할이든 결과가 같다. / 제안: acoustic_role이 음향 결과에 반영되지 않음을 명시하고 FAQ 권고를 삭제한다.
  의존: 없음
- ID: INT-F-38 / 축: 환각 / 심각도: WARN
  위치: USER_MANUAL.md:143 ; USER_MANUAL.md:903 ; USER_MANUAL.md:904 / 인용: "ISM Order를 2로 낮추면 속도 3배 향상" ; "ISM Order를 2로 낮추기 (속도 3배 향상)" ; "44100은 3배 느림" / 설명: 출처 없는 수치다. 같은 Zoom 4인 5 s 씬 3회 최솟값은 ISM 3이 0.232 s, ISM 2가 0.239 s로 이득이 없고 44.1 kHz는 1.9배였다. / 제안: 수치를 삭제하거나 측정 근거를 단다.
  의존: 없음
- ID: INT-F-39 / 축: 오류 / 심각도: WARN
  위치: USER_MANUAL.md:788 ; USER_MANUAL.md:789 ; USER_MANUAL.md:790 / 인용: "| 2 | 18 | 빠름 | 빠른 데이터셋 |" ; "| 3 | ~38 | 보통 |" ; "| 5 | ~100 | 느림 |" / 설명: 차수별 증가분을 전체 개수로 적었다. compute_image_sources 실측은 1/2/3/5/8차에서 6/24/62/230/832개다. / 제안: 누적 개수로 고친다.
  의존: 없음
- ID: INT-F-40 / 축: 환각 / 심각도: WARN
  위치: USER_MANUAL.md:583 ; USER_MANUAL.md:841 ; USER_MANUAL.md:844 / 인용: "rt60 = estimate_sabine_rt60({"L": 6.0, "W": 4.0, "H": 2.8})" ; "room = define_room_primitive({'type':'shoebox'" ; "compute_distance_and_delay(np.zeros(3), np.array([1.,0.,0.]), 16000)" / 설명: 매뉴얼 API 예제·'핵심 스모크 테스트'가 실행되지 않는다: 앞의 둘은 필수 인자 누락 TypeError, 이어지는 `room.aabb`는 AttributeError다. 세 번째는 16000이 음속 c로 전달되어 주석의 47이 아니라 1샘플이 나온다(모두 재현). / 제안: 현행 시그니처로 예제를 고치고 문서 예제를 시험으로 돌린다.
  의존: 없음
- ID: INT-F-41 / 축: 오류 / 심각도: WARN
  위치: USER_MANUAL.md:379 ; USER_MANUAL.md:708 ; USER_MANUAL.md:357 / 인용: "audio_files: ['receiver_conf_mic.wav']" ; "`receiver_*.wav`, `source_*_clean.wav`, `rir_{src}_{rec}.wav`는 더 이상 만들지 않는다" ; "씬 0: zoom_000000_n5, 5명, 방 9.0x5.0x3.0m, 장애물 8개" / 설명: 예상 출력이 같은 매뉴얼에서 폐지했다고 한 파일명과 실제로 나올 수 없는 값을 보인다. 실행하면 씬 ID는 n6,n5,n5,n4,n4이고 장애물은 n+2개(5명이면 7개)라 852행의 '4p 6 obstacles'와도 모순된다. / 제안: 예제를 실제로 실행한 출력으로 교체한다.
  의존: 없음
- ID: INT-F-42 / 축: 오류 / 심각도: WARN
  위치: USER_MANUAL.md:222 ; USER_MANUAL.md:250 ; app.py:833 / 인용: "**4인 Zoom 미팅 씬 10개를 생성**" ; "output/results/zoom_000042_n4/scene_manifest.json 업로드" ; "min_participants=max(2, int(n_participants) - 2)" / 설명: GUI는 참여자를 n−2~n+2에서 뽑으므로 4를 골라도 4인 씬 10개가 나오지 않는다. 기본 시드 42로 생성하면 첫 씬은 zoom_000042_n2라 안내한 파일이 존재하지 않는다. / 제안: 매뉴얼을 실제 동작에 맞추거나 GUI에 고정 인원 옵션을 둔다.
  의존: 없음
- ID: INT-F-43 / 축: 오류 / 심각도: WARN
  위치: USER_MANUAL.md:487 ; src/simulator/scenarios/zoom_meeting.py:302 / 인용: "# 1000개 생성: 2~8인, 다양한 재질" ; "Generate a batch of randomised Zoom meeting scenarios." / 설명: seed는 scene_id와 하류 시드에만 쓰이고 배치·방·재질은 인원수와 인자로만 정해진다. 매뉴얼 예제 그대로 1000개를 만들면 재질은 모두 concrete, 서로 다른 기하·재질 조합은 7개뿐이다(재현). / 제안: 재질·방·좌석 지터를 시드로 뽑게 구현하거나 '다양한 재질·방 크기' 표현을 삭제한다.
  의존: 없음
- ID: INT-F-44 / 축: 오류 / 심각도: WARN
  위치: USER_MANUAL.md:766 ; USER_MANUAL.md:1025 ; design_md/W100000/W1_audit_remediation_design.md:48 ; design_md/W100000/W1_audit_remediation_design.md:49 / 인용: "`omni`가 아닌 지향성, 바이노럴은 렌더 전에 `UnsupportedProfileError`로 거부한다" ; "`render.profile`(`static_v1`/`dynamic_v1`)" ; "다른 `pattern`은 오류." ; "| 바이노럴 | 미지원 | 오류 |" / 설명: 매뉴얼 §7과 설계 §2 지원 표는 지향성·바이노럴을 거부한다고 하지만 check_profile과 시험, 매뉴얼 §12·L-01, 설계 §12는 지원한다. 어느 쪽이 현재 계약인지 두 문서 안에서 모순된다. / 제안: 설계 §2 표와 매뉴얼 766행을 §12 이후 지원 범위로 갱신한다.
  의존: 없음
- ID: INT-F-45 / 축: 오류 / 심각도: WARN
  위치: app.py:555 ; app.py:366 / 인용: "Generates multiple randomised scenes in parallel." ; "for i in progress.tqdm(range(int(n_scenes))" / 설명: Batch Generator는 단일 루프로 순차 실행하며 워커·체크포인트·재개가 없다. 화면 설명의 병렬 주장과 다르다. / 제안: run_batch로 연결하거나 문구를 순차로 고친다.
  의존: 없음
- ID: INT-F-46 / 축: 오류 / 심각도: WARN
  위치: USER_MANUAL.md:212 ; app.py:900 / 인용: "진행 테이블에서 실시간 확인 (scene_id / ✅ done or ❌ error / 소요시간 / RT60)" ; "headers=["Scene / File", "Status", "Detail"]" / 설명: Tab 6은 완료 후 한 번에 표를 반환하며 열은 세 개, 상태는 completed/failed/load_error다. 소요시간·RT60 열과 실시간 진행은 없다. / 제안: 매뉴얼을 현재 표 형식으로 고친다.
  의존: 없음
- ID: INT-F-47 / 축: 오류 / 심각도: WARN
  위치: src/simulator/simulator.py:27 ; src/simulator/simulator.py:46 / 인용: "def __init__(self, config_path: str, output_dir: str = "output") -> None:" ; "return simulate_scene(config)" / 설명: 파사드의 output_dir 인자가 씬 설정에 전달되지 않아 결과가 config의 output_dir(기본 "output")에 쓰이고 run_batch는 체크포인트만 요청 폴더에 남긴다. 재현: output_dir=requested 실행 시 씬은 output\a, requested에는 batch_checkpoint.json만 생성됐다. / 제안: 설정 로드 뒤 config.output_dir를 인자로 덮어쓴다.
  의존: 없음
- ID: INT-F-48 / 축: 오류 / 심각도: WARN
  위치: W100000/if_list.md:183 ; W100000/verification_plan.md:126 ; src/simulator/if_modules/orchestration.py:30 / 인용: "scene_manifest.json, dataset_index.json entry" ; "dataset_index.json contains 10 entries" ; "write_scene_manifest, build_dataset_index," / 설명: build_dataset_index는 임포트만 되고 src·scripts·app 어디에서도 호출되지 않아(UF 자체 스모크 제외) 배치 실행이 dataset_index.json을 만들지 않는다. IF-W153 출력과 IT-W05 통과 기준이 미구현이다. / 제안: run_batch 종료 시 인덱스를 생성하거나 요구를 릴리스 매니페스트로 대체한다고 명시한다.
  의존: 없음
- ID: INT-F-49 / 축: 오류 / 심각도: WARN
  위치: W100000/if_list.md:144 ; W100000/if_list.md:151 ; design_md/W100000/W1_audit_remediation_design.md:143 / 인용: "IF-W142" ; "IF-W143" ; "위치 오차는 **전파 계산 전에** 수음기 좌표에 더한다." / 설명: IF 목록은 배열 위치 오차(IF-W142)를 렌더 후 체인(W141→W142→W143)에 두는데 설계·코드는 전파 전에 적용한다. capture.process_full_chain의 'Stage 2: array geometry errors'도 신호에 영향 없이 메타데이터만 만든다. / 제안: IF-W142를 전파 이전 단계로 옮기고 capture의 무효 단계를 제거하거나 명시한다.
  의존: 없음
- ID: INT-F-50 / 축: 오류 / 심각도: WARN
  위치: W100000/requirements.md:108 ; design_md/W100000/W1_audit_remediation_design.md:142 / 인용: "Position perturbation σ ≤ 5 mm; clock skew ≤ 1 sample at Fs=16kHz" ; "position_sigma_m: float ≥ 0, max_clock_skew_samples: int ≥ 0" / 설명: 설계는 상한이 없고 검증기는 0.1 m·64샘플까지 받는다(재현). 수용 시험 test_array_errors_change_geometry도 10 mm·3샘플로 요구 범위 밖 값만 확인한다. / 제안: 요구 상한을 검증에 넣고 초과는 allow_stress로 분리한다.
  의존: 없음
- ID: INT-F-51 / 축: 환각 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:145 ; W100000/requirements.md:48 / 인용: "2마이크 한 쌍으로 임의 3D 방향을 유일하게 구할 수 없음을 요구사항 주석으로 남긴다." ; "Given 10,000 random source-mic pairs, When TDOA computed for 2-mic array" / 설명: requirements.md에는 그런 주석이 없고 원 문구(임의 10,000쌍, 1° 미만)가 그대로다. 설계 §11이 양자화 조건과 함께 만족 불가라고 한 요구도 개정되지 않았다. / 제안: REQ-W03 수용 기준을 평면·원뿔각·분수 지연 조건으로 개정하거나 주석을 실제로 추가한다.
  의존: 없음
- ID: INT-F-52 / 축: 오류 / 심각도: WARN
  위치: tests/integration/test_tdoa.py:64 ; W100000/requirements.md:48 ; tests/integration/test_stage6_rendering.py:128 ; W100000/requirements.md:81 / 인용: "_random_plane_sources(12)" ; "10,000 random source-mic pairs" ; "for i in range(12):" ; "Given 100 random head orientations" / 설명: 추적표가 REQ-W03·W05에 연결한 시험의 표본이 12개로 요구(10,000쌍, 100방향)에 못 미친다. random_yaw 시험은 음원 위치도 고정한다. / 제안: 표본 수를 요구에 맞추거나 축소 근거를 추적표에 적는다.
  의존: 없음
- ID: INT-F-53 / 축: 억지 / 심각도: WARN
  위치: tests/integration/test_stage6_rendering.py:133 / 인용: "est = grid[np.argmin(np.abs(r / c * (grid + np.sin(grid)) - itd))]" / 설명: 렌더러가 합성 HRTF에 넣은 것과 동일한 Woodworth 식·반경(0.0875 m)으로 역산하므로 측위 정확도 검증이 순환한다. REQ-W05의 측위 오차를 독립적으로 확인하지 못한다. / 제안: 측정 HRTF 또는 독립 추정기로 검증한다.
  의존: 없음
- ID: INT-F-54 / 축: 모호함 / 심각도: WARN
  위치: W100000/requirements.md:81 ; W100000/requirements.md:77 / 인용: "localization error (Rayleigh model) < 5° RMS" ; "HRTF angular resolution interpolation error < 3° perceived direction" / 설명: 'Rayleigh model'과 'perceived direction' 오차의 계산 절차가 정의되지 않아 합격 여부를 재현할 수 없다. / 제안: 추정식·기준 각(측방각 등)·표본을 명시한다.
  의존: 없음
- ID: INT-F-55 / 축: 오류 / 심각도: WARN
  위치: W100000/verification_plan.md:170 ; W100000/requirements.md:65 ; scripts/bench_throughput.py:76 / 인용: "≥ 1000 RIRs/s per core" ; "on 8-core CPU, Then throughput ≥ 1000 RIRs/s" ; ""rirs_per_s": n / compute" / 설명: 계획은 코어당, 요구는 8코어 합계라 8배 차이가 나며 기록된 단일 프로세스 345 RIR/s는 계획 기준 미달이다. 'met' 판정값 1,578은 최장 워커 순수 계산시간으로 나눠 시작 비용(8,000개 실행에서 약 1.95 s)을 뺀 값이라, 요구의 1,000개 배치에 시작 비용을 넣으면 약 390 RIR/s로 추정된다. / 제안: 코어 기준과 시작 비용 포함 여부를 요구에 정의하고 1,000개 배치로 재측정한다.
  의존: 없음
- ID: INT-F-56 / 축: 억지 / 심각도: WARN
  위치: scripts/bench_throughput.py:135 ; W100000/requirements.md:156 ; W100000/requirements.md:154 / 인용: "ap.add_argument("--scenes", type=int, default=16)" ; "Given 1000 scene configs" ; "worker memory ≤ 4 GB each" / 설명: 프로필당 16씬을 시간당 값으로 외삽해 REQ-W10 'met'을 출력하며 1,000씬 완주와 워커 메모리는 측정하지 않는다. 설계 §11은 이를 '시간당 약 13,000 씬(REQ-W10 ≥ 1,000)'의 근거로 쓴다. / 제안: 보고서 문구를 파일럿 외삽으로 바꾸고 1,000씬·메모리 측정을 추가한다.
  의존: 없음
- ID: INT-F-57 / 축: 오류 / 심각도: WARN
  위치: scripts/bench_throughput.py:160 ; scripts/bench_throughput.py:181 / 인용: "full["bytes_per_scene"] / full["scene_duration_s"] * 3600" ; ""Audio hours" count rendered scene length (dry duration + reverb tail) per scene." / 설명: 저장량 외삽은 건조 길이(10 s)로 나누는데 같은 표의 audio hours는 꼬리 포함 길이(약 13.1 s)를 센다. 한 표 안의 '오디오 시간' 정의가 달라 100k 시간 저장량이 표의 정의보다 약 30 % 크게 나온다. / 제안: 분모를 audio_hours_rendered로 통일하거나 '건조 시간' 기준임을 표기한다.
  의존: 없음
- ID: INT-F-58 / 축: 오류 / 심각도: WARN
  위치: W100000/verification_plan.md:138 ; W100000/verification_plan.md:134 / 인용: "2 output WAV files (stereo rendered + clean reference per source)" ; "2 speech sources (moving), 4-mic ULA" / 설명: 4마이크 씬을 '스테레오'로 세고, 음원별 참조를 합치면 최소 3개라 '2개'와 맞지 않는다. 현행 매니페스트 v2의 출력 집합과도 다르다. / 제안: 현행 매니페스트 v2의 파일 집합으로 기준을 고친다.
  의존: 없음
- ID: INT-F-59 / 축: 모호함 / 심각도: WARN
  위치: W100000/verification_plan.md:154 ; W100000/verification_plan.md:155 ; W100000/verification_plan.md:229 / 인용: "MD5 of all WAV files match between machines" ; "threshold relaxed to RMS error < −100 dB" ; "any MD5 mismatch" / 설명: 기계 간 재현성이 MD5 일치와 RMS −100 dB 완화로 동시에 정의되고 회귀 표는 MD5 불일치를 무조건 출시 차단으로 둔다. 어느 기준이 판정인지 정해지지 않았다. / 제안: 동일 플랫폼은 MD5, 교차 기계는 RMS처럼 범위를 나눈다.
  의존: 없음
- ID: INT-F-60 / 축: 오류 / 심각도: WARN
  위치: W100000/requirements.md:18 ; W100000/requirements.md:66 ; W100000/verification_plan.md:172 / 인용: "unit: test_room_geometry.py; integration: test_scene_builder.py" ; "perf: bench_rir_throughput.py" ; "bench_batch_throughput.py" / 설명: 인용한 시험·벤치 파일이 저장소에 없다(tests는 test_w1xx_*.py 체계, 벤치는 scripts/bench_throughput.py). 설계 §13이 부재를 인정하고 traceability.yaml을 정본으로 삼았지만 두 문서는 고쳐지지 않았다. / 제안: 두 문서의 Tests/Evidence 칸을 traceability.yaml 참조로 대체한다.
  의존: 없음
- ID: INT-F-61 / 축: 오류 / 심각도: WARN
  위치: tests/integration/test_batch_resume.py:62 ; tests/integration/test_batch_resume.py:70 / 인용: "def test_resume_reruns_on_corrupted_file(tmp_path):" ; "assert not ok and why.startswith("checksum_mismatch")" / 설명: 이름은 손상 시 재실행을 주장하지만 JobQueue 결정이나 재실행을 확인하지 않고 verify_scene_output만 부른다. / 제안: _run을 다시 호출해 n_skipped==0과 파일 복구를 확인한다.
  의존: 없음
- ID: INT-F-62 / 축: 오류 / 심각도: WARN
  위치: tests/integration/test_scene_world.py:84 ; tests/integration/test_scene_world.py:92 / 인용: "def test_acoustic_plausibility_passes():" ; "assert isinstance(report.passed, bool)" / 설명: 통과를 확인한다는 시험이 passed의 타입만 검사해 False여도 통과한다. / 제안: assert report.passed와 errors == []를 확인한다.
  의존: 없음
- ID: INT-F-63 / 축: 오류 / 심각도: WARN
  위치: design_md/W100000/W1_audit_remediation_design.md:622 / 인용: "순서 가정이 틀려도 ch0–ch1 간격은 4.25 cm 또는 8.5 cm다." / 설명: 반지름 4.25 cm 육각 배치에서 ch0·ch1이 모두 링 위이고 한 칸 건너면 간격은 2r·sin60°=7.36 cm라 세 번째 경우가 빠졌다. 사전 등록의 배열 가정 위험 평가가 불완전하다. / 제안: 가능한 간격에 7.36 cm를 추가한다.
  의존: 없음
- ID: INT-F-64 / 축: 환각 / 심각도: WARN
  위치: USER_MANUAL.md:925 ; W100000/requirements.md:218 / 인용: "타임라인 생성에 미세한 차이가 발생할 수 있습니다" ; "Given random-walk primitive with seed=42, When generated twice, Then position sequences are identical" / 설명: 요구사항은 같은 시드의 동일 수열을 요구하고 궤적 생성은 시드로 파생되는데, 매뉴얼은 근거 없이 비재현성을 정상으로 안내한다. / 제안: FAQ를 결정적 동작으로 고친다.
  의존: 없음
- ID: INT-F-65 / 축: 오류 / 심각도: INFO
  위치: src/simulator/hrtf_db.py:60 ; design_md/W100000/W1_audit_remediation_design.md:373 / 인용: "shift = int(round(n_taps // 2 - t0))" ; "64탭에 오도록 정렬한다(합성 모델과 같은 지연 기준)" / 설명: RIR 배치 중심은 (128−1)//2=63탭인데 측정 HRIR 시작점은 64탭, 합성 모델 중심은 63.5탭이다. 측정 HRTF 경로가 선언 지연보다 1샘플(합성보다 0.5샘플) 늦어 '같은 지연 기준'이 아니다(실행 확인). / 제안: 정렬 목표를 (n_taps−1)//2로 맞춘다.
  의존: 없음
- ID: INT-F-66 / 축: 오류 / 심각도: INFO
  위치: src/simulator/types.py:138 ; src/simulator/types.py:144 / 인용: "bounding box half-extents (m)" ; "half = self.size / 2.0" / 설명: size 주석은 half-extents인데 aabb와 ObjectSpec은 전체 크기로 쓴다. / 제안: 주석을 전체 크기로 고친다.
  의존: 없음
- ID: INT-F-67 / 축: 오류 / 심각도: INFO
  위치: design_md/W100000/W1_audit_remediation_design.md:288 ; tests/integration/test_tdoa.py:65 / 인용: "(TDOA 방향 복원 시험은 미구현)" ; "def test_tdoa_angle_error_below_1deg_anechoic(tmp_path, src):" / 설명: 구현 현황 표가 이미 존재하는 TDOA 방향 복원 시험을 미구현으로 적는다. / 제안: 표를 갱신한다.
  의존: 없음
- ID: INT-F-68 / 축: 오류 / 심각도: INFO
  위치: design_md/W100000/W1_audit_remediation_design.md:303 ; USER_MANUAL.md:941 / 인용: "이 환경에서 Gradio를 불러올 수 없어" ; "Smart App Control이 꺼진 뒤" / 설명: 설계 §9·§10은 GUI 로드 불가·클릭 확인 남음으로, 매뉴얼 L-07은 해결로 적혀 상태가 다르다(이 환경에서 Gradio 6.32 로드 확인). / 제안: 설계 §9·§10 상태를 갱신한다.
  의존: 없음
- ID: INT-F-69 / 축: 오류 / 심각도: INFO
  위치: design_md/W100000/W1_audit_remediation_design.md:54 ; USER_MANUAL.md:879 / 인용: "`y∈[0,H]`, `z∈[0,W]`이다" ; "좌표는 반드시 `0 < X < L`" / 설명: 벽면 좌표 포함 여부가 설계(닫힌 구간)와 매뉴얼·검증기(열린 구간)에서 다르다. / 제안: 열린 구간으로 통일한다.
  의존: 없음
- ID: INT-F-70 / 축: 오류 / 심각도: INFO
  위치: USER_MANUAL.md:183 ; USER_MANUAL.md:194 ; app.py:728 ; src/simulator/scenarios/zoom_meeting.py:12 / 인용: "[카메라 🎤]       ← X=0 벽" ; "**Conference Mic**: 테이블 상면 중앙" ; "with a TV and " ; ""Camera wall" = X = 0  (TV + conference mic are near here)" / 설명: 회의 마이크가 카메라 벽에 있다는 그림·GUI·독스트링 설명과 실제 위치(테이블 중앙)가 다르다. / 제안: 설명을 테이블 중앙으로 고친다.
  의존: 없음
- ID: INT-F-71 / 축: 오류 / 심각도: INFO
  위치: src/simulator/scenarios/zoom_meeting.py:183 ; src/simulator/scenarios/zoom_meeting.py:192 / 인용: "Auto-generated as "zoom_{seed:06d}" if None." ; "scene_id = f"zoom_{seed:06d}_n{n_participants}"" / 설명: 자동 scene_id 형식 설명이 구현과 다르다. / 제안: 독스트링을 고친다.
  의존: 없음
- ID: INT-F-72 / 축: 오류 / 심각도: INFO
  위치: USER_MANUAL.md:165 ; design_md/W100000/W1_audit_remediation_design.md:297 / 인용: "물리적으로 정확하게 자동 생성합니다" ; "의자끼리, 의자와 벽이 겹치는 배치를 만든다" / 설명: 설계가 확인한 겹침 결함과 매뉴얼의 정확성 주장이 모순된다. / 제안: 매뉴얼에 알려진 겹침을 적는다.
  의존: 없음
- ID: INT-F-73 / 축: 오류 / 심각도: INFO
  위치: app.py:417 ; app.py:429 / 인용: "**Click on the 3D plot** to place the active source/receiver" ; "active_target = gr.State("source_0")" / 설명: 클릭 배치 안내 상수와 active_target 상태가 어디에도 연결되지 않은 사문이다. / 제안: 제거한다.
  의존: 없음
- ID: INT-F-74 / 축: 오류 / 심각도: INFO
  위치: USER_MANUAL.md:896 ; USER_MANUAL.md:759 / 인용: "`source_signals` 인자를 직접 전달하세요" ; "`signal_path`, `onset_s`, `level_dbfs`" / 설명: FAQ가 같은 매뉴얼에 있는 설정 필드 signal_path를 반영하지 않은 낡은 안내다. / 제안: signal_path 안내로 바꾼다.
  의존: 없음
- ID: INT-F-75 / 축: 오류 / 심각도: INFO
  위치: tests/integration/test_stage6_rendering.py:83 ; USER_MANUAL.md:1035 / 인용: "carpet absorbs 2 % at 125 Hz and 65 % at 4 kHz" ; "| carpet | 0.08 | 0.24 | 0.57 | 0.69 | 0.71 | 0.73 |" / 설명: 시험 주석(코드 값)과 매뉴얼 부록의 carpet 계수가 다르다. / 제안: 부록을 MaterialDB에서 생성한다.
  의존: 없음
- ID: INT-F-76 / 축: 모호함 / 심각도: INFO
  위치: design_md/W100000/W1_audit_remediation_design.md:227 ; design_md/W100000/W1_audit_remediation_design.md:229 / 인용: "2026-11-24 개정(제품 책임자 승인)" ; "| 주요 조건별 회귀 |" / 설명: 판정 표 중간에 문단이 끼어 회귀·불확실성 행이 머리글 없는 별도 표로 분리된다. / 제안: 개정 문단을 표 뒤로 옮긴다.
  의존: 없음
- ID: INT-F-77 / 축: 모호함 / 심각도: INFO
  위치: design_md/W100000/W1_audit_remediation_design.md:704 ; design_md/W100000/W1_audit_remediation_design.md:715 / 인용: "dev1 36회의(회의당 최대 40장면" ; "(15회의, 473장면, 세션 평균" / 설명: 선택 집합이 36회의에서 15회의로 줄어든 이유가 문서에 없다(코드에는 dev1 최소 장면 기준이 없고 장면이 0인 회의만 빠진다). / 제안: 21회의에 장면이 없었음을 한 줄로 적는다.
  의존: 없음
- ID: INT-F-78 / 축: 모호함 / 심각도: INFO
  위치: design_md/W100000/W1_audit_remediation_design.md:159 ; src/simulator/scene_pipeline.py:651 / 인용: "헤드룸 초과(피크 > 0 dBFS 전)는 `flag`" ; "if resolved["qc"].get("fail_on_clip") and sum(clipped) > 0:" / 설명: '피크 > 0 dBFS 전'의 측정 지점이 불명확하다. allow_stress와 fail_on_clip이 함께면 설계 159행의 '의도한 스트레스 조건은 flag만'과 달리 코드는 실패 처리한다. / 제안: 우선순위와 측정 지점을 명시한다.
  의존: 없음
- ID: INT-F-79 / 축: 오류 / 심각도: INFO
  위치: src/simulator/scene_pipeline.py:364 ; src/simulator/scene_io.py:28 / 인용: "Render one static scene, QC it, and commit it atomically." ; "RENDERER_VERSION = "w1-static_v1/2026.11.21c"" / 설명: dynamic_v1도 처리하는 함수·렌더러 버전이 static 전용으로 표기되어 있다. / 제안: 표기를 갱신한다.
  의존: 없음
- ID: INT-F-80 / 축: 모호함 / 심각도: INFO
  위치: W100000/if_list.md:78 ; W100000/if_list.md:127 / 인용: "SceneState {tick_id" ; "SceneState sequence, temporal alignment log" / 설명: IF-W115와 IF-W133이 모두 SceneState를 산출하고 W133이 W115를 하류로 두어 조립 책임이 겹친다. / 제안: 한쪽을 생산자로 지정한다.
  의존: 없음

### UNVERIFIABLE
- ID: INT-U-01 / 위치: design_md/W100000/W1_audit_remediation_design.md:295 / 인용: "시험: 기존 440개(감사 시점 17개 실패)와 신규 66개, 총 506개 통과" / 확인에 필요한 정보: 2026-11-21 시점 JUnit/콘솔 기록. 현재 매니페스트 시험 12파일 98개 통과만 직접 확인했다.
- ID: INT-U-02 / 위치: design_md/W100000/W1_audit_remediation_design.md:28 / 인용: "감사 재현 결과(423 통과, 17 실패)를 같은 조건에서 다시 확인했다." / 확인에 필요한 정보: 기준 커밋 bf28f10에서의 실행 로그.
- ID: INT-U-03 / 위치: design_md/W100000/W1_audit_remediation_design.md:622 / 인용: "공개 자료에 반지름·채널 순서가 없어" / 확인에 필요한 정보: NOTSOFAR-1 데이터셋 논문/장치 사양 원문. https://www.chimechallenge.org/challenges/chime8/task2/data 와 https://github.com/microsoft/NOTSOFAR1-Challenge 본문에서는 찾지 못했으나 그림·논문 본문은 확인하지 못했다.
- ID: INT-U-04 / 위치: design_md/W100000/W1_audit_remediation_design.md:408 / 인용: "종료 처리 중 0xC0000409로 끝난다" / 확인에 필요한 정보: 재현 스크립트·크래시 로그(CUDA 학습을 재실행하지 않음).
- ID: INT-U-05 / 위치: design_md/W100000/W1_audit_remediation_design.md:606 / 인용: "사용자(제품 책임자)가 cpWER 안을 승인했다." 및 design_md/W100000/W1_audit_remediation_design.md:211 / 인용: "최소 수량(2026-11-23 승인)" / 확인에 필요한 정보: 승인 원기록(메시지·서명).
- ID: INT-U-06 / 위치: design_md/W100000/W1_audit_remediation_design.md:612 / 인용: "아래 내용은 내려받기 전에 정했다." (§16·§19의 사전 고정 시점도 같음) / 확인에 필요한 정보: 사전 등록 파일의 작성 시각을 증명할 외부 증거(커밋 이력상 df00595 한 커밋에 결과와 함께 들어 있음).

### 감사 커버리지
- 읽은 파일: 매니페스트 38개 전부 전문.
- 교차 확인용 부분 열람(매니페스트 밖): src/simulator/uf/{w111,w112,w121,w122,w123,w124,w132,w143,w151,w152,w155}.py, src/datatools/loader.py, src/datagen/planner.py(ScenarioPrior), scripts/run_real_data_experiments.py(단계명·dev1), 각 스크립트의 인자 선언, pyproject.toml, configs/traceability.yaml, reports/perf/*, reports/experiments의 blind3·blind4·blind5 result.json과 real_v4/dev1_select.json 일부, reports/progress/implementation_roadmap.md(GUI 항목).
- 실행 확인(산출물은 audit_INT/work에만): 매니페스트 시험 12파일 98개 통과, 재현 스크립트 p1~p8, Gradio 6.32 서버(127.0.0.1:7999)와 브라우저 1회 조작.
- 이상 없음으로 확인: 설계 §7 추적표의 시험 이름 실재, 매뉴얼 §12 단계명 실재, scenario_prior.yaml 키와 ScenarioPrior 필드 일치, §15~§19 표의 차이·상대% 산술과 blind3/4/5 result.json 대조분, §6.4 용량 산술, HUTUBS 96명·CC BY 4.0(https://depositonce.tu-berlin.de DOI 10.14279/depositonce-8487 검색 결과), DEMAND CC BY-SA 3.0(https://zenodo.org/records/1227121 검색 결과).
- 못 읽은 파일과 사유: 매니페스트 기준 없음. 설계가 인용하는 review_docs 감사 보고서와 req302/303/401·AMI 실험 원자료는 매니페스트 밖이라 전수 대조하지 않았다.
