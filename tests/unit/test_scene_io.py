"""scene_io: float32 WAV encoding, staging commit (audit F-01, F-08)."""
import os
import wave

import numpy as np
import pytest
from scipy.io import wavfile

from simulator.scene_io import (
    SceneQCError,
    SceneStaging,
    canonical_json,
    read_wav,
    write_wav_float32,
)
from simulator.if_modules.orchestration import _write_wav
from simulator.types import validate_scene_id


def test_wav_float32_roundtrip(tmp_path):
    x = np.array([-0.5, 0.0, 0.5, 1e-7, -1.0], dtype=np.float32)
    p = str(tmp_path / "a.wav")
    write_wav_float32(p, x, 16000)
    fs, y = wavfile.read(p)
    assert fs == 16000 and y.dtype == np.float32
    np.testing.assert_array_equal(x, y)


def test_legacy_writer_now_float32(tmp_path):
    """The audit reproduced [-0.5, 0, 0.5] being read back as int32."""
    p = str(tmp_path / "legacy.wav")
    _write_wav(np.array([-0.5, 0.0, 0.5], dtype=np.float32), p, 16000)
    _, y = wavfile.read(p)
    assert y.dtype == np.float32
    np.testing.assert_array_equal(y, [-0.5, 0.0, 0.5])
    with pytest.raises(wave.Error):  # IEEE float is not PCM; the stdlib reader refuses it
        wave.open(p).close()


def test_non_finite_audio_refused(tmp_path):
    with pytest.raises(SceneQCError):
        write_wav_float32(str(tmp_path / "bad.wav"), np.array([0.0, np.nan], np.float32), 16000)


def test_staging_commit_and_replace(tmp_path):
    st = SceneStaging(str(tmp_path), "sc")
    st.write_wav("x.wav", np.zeros(4, np.float32), 8000)
    final = st.commit()
    assert os.path.exists(os.path.join(final, "x.wav"))
    st2 = SceneStaging(str(tmp_path), "sc")
    st2.write_wav("y.wav", np.zeros(4, np.float32), 8000)
    st2.commit()
    assert sorted(os.listdir(final)) == ["y.wav"]
    assert sorted(os.listdir(tmp_path)) == ["sc"]  # staging root removed when empty


def test_staging_discard(tmp_path):
    st = SceneStaging(str(tmp_path), "sc")
    st.write_wav("x.wav", np.zeros(4, np.float32), 8000)
    st.discard()
    assert os.listdir(tmp_path) == []


def test_canonical_json_is_order_independent():
    assert canonical_json({"b": 1, "a": [1, 2]}) == canonical_json({"a": [1, 2], "b": 1})


# --- scene_id is one safe path component (audit 261125 INT-F-07 / UFB-F-67) ----------

# Absolute and drive-qualified ids are checked without touching the filesystem.
RELATIVE_UNSAFE_IDS = ["", ".", "..", "../victim", "../../victim", "a/b", ".staging", "_quarantine", "victim.",
                       "victim ", "x" * 65]
UNSAFE_SCENE_IDS = RELATIVE_UNSAFE_IDS + ["/abs", "C:/x", "C:x", "a\\b", "a\n", "a\x00b", None]


@pytest.mark.parametrize("sid", UNSAFE_SCENE_IDS)
def test_unsafe_scene_id_is_invalid(sid):
    with pytest.raises(ValueError):
        validate_scene_id(sid)


@pytest.mark.parametrize("sid", RELATIVE_UNSAFE_IDS)
def test_staging_rejects_unsafe_scene_id(tmp_path, sid):
    root = tmp_path / "root" / "out"
    victim = tmp_path / "root" / "victim"
    inside = root / "victim"
    for d in (victim, inside):
        d.mkdir(parents=True)
        (d / "data.txt").write_text("keep")
    with pytest.raises(ValueError):
        SceneStaging(str(root), sid)
    assert sorted(p.name for p in root.iterdir()) == ["victim"]       # nothing staged
    assert (victim / "data.txt").read_text() == "keep"
    assert (inside / "data.txt").read_text() == "keep"


@pytest.mark.parametrize("sid", ["a", "scene_001", "train_000012", "zoom_000042_n4", "MTG_32000_000", "v1.2-b__c",
                                 "x" * 64])
def test_staging_accepts_normal_scene_id(tmp_path, sid):
    st = SceneStaging(str(tmp_path), sid)
    st.write_wav("x.wav", np.zeros(4, np.float32), 8000)
    assert os.path.dirname(st.commit()) == str(tmp_path)
