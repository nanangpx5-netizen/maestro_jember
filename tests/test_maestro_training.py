"""Tests for maestro_training module."""
import json
import os
import tempfile

import pytest

from maestro_training import (
    MATERI, QUIZ, SIMULASI, STUDI_KASUS, DUA_DIGIT,
    get_module, get_total_modules, get_total_quiz,
    get_quiz_by_module, get_simulasi_by_id, get_studi_kasus_by_id,
    get_user_progress, mark_module_completed, save_quiz_result,
    save_simulasi_result, get_user_summary,
    PROGRESS_FILE,
)


class TestDataIntegrity:
    def test_materi_has_all_fields(self):
        for m in MATERI:
            assert "id" in m
            assert "judul" in m
            assert "konten" in m
            assert len(m["konten"]) > 20

    def test_materi_ids_unique(self):
        ids = [m["id"] for m in MATERI]
        assert len(ids) == len(set(ids))

    def test_quiz_has_all_fields(self):
        for q in QUIZ:
            assert "id" in q
            assert "module" in q
            assert "question" in q
            assert "options" in q
            assert "answer" in q
            assert "explanation" in q
            assert len(q["options"]) >= 2
            assert 0 <= q["answer"] < len(q["options"])

    def test_quiz_ids_unique(self):
        ids = [q["id"] for q in QUIZ]
        assert len(ids) == len(set(ids))

    def test_quiz_modules_exist(self):
        mod_ids = {m["id"] for m in MATERI}
        for q in QUIZ:
            assert q["module"] in mod_ids or q["module"] == 0

    def test_simulasi_has_all_fields(self):
        for s in SIMULASI:
            assert "id" in s
            assert "deskripsi" in s
            assert "kode_benar" in s
            assert len(s["kode_benar"]) == 5
            assert s["kode_benar"].isdigit()
            assert "seksi" in s
            assert "petunjuk" in s
            assert len(s["petunjuk"]) >= 1

    def test_simulasi_ids_unique(self):
        ids = [s["id"] for s in SIMULASI]
        assert len(ids) == len(set(ids))

    def test_studi_kasus_has_all_fields(self):
        for k in STUDI_KASUS:
            assert "id" in k
            assert "judul" in k
            assert "deskripsi" in k
            assert "kode" in k
            assert len(k["kode"]) == 5
            assert "penjelasan" in k
            assert len(k["penjelasan"]) > 20

    def test_studi_kasus_ids_unique(self):
        ids = [k["id"] for k in STUDI_KASUS]
        assert len(ids) == len(set(ids))

    def test_dua_digit_coverage(self):
        for k, v in DUA_DIGIT.items():
            assert len(k) == 2
            assert k.isdigit()
            assert len(v) == 2
            assert v[0] in "ABCDEFGHIJKLMNOPQRSTU"


class TestModuleFunctions:
    def test_get_module_valid(self):
        mod = get_module(1)
        assert mod is not None
        assert mod["id"] == 1
        assert "Apa itu KBLI" in mod["judul"]

    def test_get_module_invalid(self):
        assert get_module(999) is None

    def test_get_total_modules(self):
        assert get_total_modules() == len(MATERI)

    def test_get_total_quiz(self):
        assert get_total_quiz() == len(QUIZ)

    def test_get_quiz_by_module(self):
        for m in MATERI:
            qs = get_quiz_by_module(m["id"])
            assert all(q["module"] == m["id"] for q in qs)

    def test_get_simulasi_by_id_valid(self):
        s = get_simulasi_by_id(1)
        assert s is not None
        assert s["id"] == 1

    def test_get_simulasi_by_id_invalid(self):
        assert get_simulasi_by_id(999) is None

    def test_get_studi_kasus_by_id_valid(self):
        k = get_studi_kasus_by_id(1)
        assert k is not None
        assert k["id"] == 1

    def test_get_studi_kasus_by_id_invalid(self):
        assert get_studi_kasus_by_id(999) is None


class TestProgressTracking:
    USER_ID = "test_user_123"

    def setup_method(self):
        if os.path.exists(PROGRESS_FILE):
            os.remove(PROGRESS_FILE)

    def teardown_method(self):
        if os.path.exists(PROGRESS_FILE):
            os.remove(PROGRESS_FILE)

    def test_get_progress_new_user(self):
        prog = get_user_progress(self.USER_ID)
        assert prog["completed_modules"] == []
        assert prog["simulasi"]["attempts"] == 0
        assert prog["simulasi"]["correct"] == 0

    def test_mark_module_completed(self):
        mark_module_completed(self.USER_ID, 1)
        prog = get_user_progress(self.USER_ID)
        assert 1 in prog["completed_modules"]

    def test_mark_module_completed_dedup(self):
        mark_module_completed(self.USER_ID, 1)
        mark_module_completed(self.USER_ID, 1)
        prog = get_user_progress(self.USER_ID)
        assert prog["completed_modules"].count(1) == 1

    def test_save_quiz_result(self):
        save_quiz_result(self.USER_ID, 1, 3, 5)
        prog = get_user_progress(self.USER_ID)
        assert prog["quiz_scores"]["1"]["correct"] == 3
        assert prog["quiz_scores"]["1"]["total"] == 5

    def test_save_simulasi_result_correct(self):
        save_simulasi_result(self.USER_ID, True)
        prog = get_user_progress(self.USER_ID)
        assert prog["simulasi"]["attempts"] == 1
        assert prog["simulasi"]["correct"] == 1

    def test_save_simulasi_result_wrong(self):
        save_simulasi_result(self.USER_ID, False)
        prog = get_user_progress(self.USER_ID)
        assert prog["simulasi"]["attempts"] == 1
        assert prog["simulasi"]["correct"] == 0

    def test_get_user_summary_new(self):
        summary = get_user_summary("nonexistent_user")
        assert "Progres Training" in summary
        assert "0/" in summary

    def test_get_user_summary_with_data(self):
        mark_module_completed(self.USER_ID, 1)
        mark_module_completed(self.USER_ID, 2)
        save_quiz_result(self.USER_ID, 1, 4, 5)
        save_simulasi_result(self.USER_ID, True)
        save_simulasi_result(self.USER_ID, True)
        save_simulasi_result(self.USER_ID, False)
        summary = get_user_summary(self.USER_ID)
        assert "Progres Training" in summary
        assert "2/" in summary
        assert "66.7" in summary or "66" in summary
