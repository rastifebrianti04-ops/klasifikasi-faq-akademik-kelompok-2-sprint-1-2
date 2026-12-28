"""Unit test untuk validasi lokal modul core.py (tanpa pemanggilan API nyata).

Catatan penting:
    Pengujian di file ini hanya memverifikasi logika lokal (validasi input,
    konfigurasi, parsing/validasi JSON, serta penanganan error HTTP/jaringan
    menggunakan mock). Pengujian ini TIDAK menggantikan uji end-to-end U1-U3
    melalui pemanggilan API LLM nyata.
"""

from __future__ import annotations

import builtins
import json
import os
import unittest
from unittest.mock import MagicMock, patch

import requests

import core


class TestCoreModuleContract(unittest.TestCase):
    """Memastikan kontrak publik dan prompt tertanam tersedia saat diimpor."""

    def test_public_contract_and_system_prompt_available(self) -> None:
        self.assertTrue(callable(core.klasifikasi_pertanyaan))
        self.assertTrue(callable(core.analisis_tiket))
        self.assertIn("topik_layanan", core.SYSTEM_PROMPT)
        self.assertIn("kebutuhan_utama", core.SYSTEM_PROMPT)
        self.assertIn("kelengkapan_informasi", core.SYSTEM_PROMPT)
        self.assertIn("unit_tujuan", core.SYSTEM_PROMPT)
        self.assertIn("Tidak Diketahui", core.SYSTEM_PROMPT)

    def test_empty_or_invalid_question_rejected_before_api(self) -> None:
        with patch.object(core, "load_llm_config") as mock_config:
            with self.assertRaises(ValueError):
                core.klasifikasi_pertanyaan("")
            with self.assertRaises(ValueError):
                core.klasifikasi_pertanyaan("   \n\t  ")
            with self.assertRaises(TypeError):
                core.klasifikasi_pertanyaan(123)  # type: ignore[arg-type]
            mock_config.assert_not_called()


class TestConfigurationLoading(unittest.TestCase):
    """Menguji pembacaan dan validasi konfigurasi environment."""

    def test_missing_or_placeholder_api_key_raises_config_error(self) -> None:
        with patch.object(core, "load_dotenv"):
            with patch.dict(os.environ, {}, clear=True):
                with self.assertRaises(core.ConfigurationError):
                    core.load_llm_config()

            with patch.dict(
                os.environ,
                {"LLM_API_KEY": "your_api_key_here"},
                clear=True,
            ):
                with self.assertRaises(core.ConfigurationError):
                    core.load_llm_config()

    def test_invalid_base_url_or_timeout_raises_config_error(self) -> None:
        with patch.object(core, "load_dotenv"):
            with patch.dict(
                os.environ,
                {"LLM_API_KEY": "sk-test-valid", "LLM_BASE_URL": "api.openai.com/v1"},
                clear=True,
            ):
                with self.assertRaises(core.ConfigurationError):
                    core.load_llm_config()

            for bad_timeout in ("abc", "0", "-5", "nan", "inf"):
                with patch.dict(
                    os.environ,
                    {
                        "LLM_API_KEY": "sk-test-valid",
                        "LLM_TIMEOUT_SECONDS": bad_timeout,
                    },
                    clear=True,
                ):
                    with self.assertRaises(core.ConfigurationError):
                        core.load_llm_config()

    def test_valid_config_loaded_with_defaults(self) -> None:
        with patch.object(core, "load_dotenv"):
            with patch.dict(os.environ, {"LLM_API_KEY": "sk-test-valid"}, clear=True):
                cfg = core.load_llm_config()

        self.assertEqual(cfg["api_key"], "sk-test-valid")
        self.assertEqual(cfg["base_url"], core.DEFAULT_BASE_URL)
        self.assertEqual(cfg["model"], core.DEFAULT_MODEL)
        self.assertEqual(cfg["timeout"], core.DEFAULT_TIMEOUT_SECONDS)
        self.assertFalse(cfg["use_json_mode"])


class TestPromptAndUrlBuilders(unittest.TestCase):
    """Menguji penyusunan pesan prompt dan URL endpoint."""

    def test_build_messages_separates_system_and_user(self) -> None:
        messages = core.build_messages("  Saya ingin tahu cara mengurus transkrip.  ")
        self.assertEqual(len(messages), 2)
        self.assertEqual(messages[0]["role"], "system")
        self.assertEqual(messages[0]["content"], core.SYSTEM_PROMPT)
        self.assertEqual(messages[1]["role"], "user")
        self.assertEqual(messages[1]["content"], "Saya ingin tahu cara mengurus transkrip.")

    def test_build_chat_completions_url(self) -> None:
        self.assertEqual(
            core.build_chat_completions_url("https://api.openai.com/v1/"),
            "https://api.openai.com/v1/chat/completions",
        )
        self.assertEqual(
            core.build_chat_completions_url("https://example.com/v1/chat/completions"),
            "https://example.com/v1/chat/completions",
        )


class TestResponseParsingAndValidation(unittest.TestCase):
    """Menguji ekstraksi, dekode JSON, normalisasi, dan validasi skema."""

    def test_valid_json_parsed_cleanly(self) -> None:
        raw = json.dumps(
            {
                "topik_layanan": "KRS",
                "kebutuhan_utama": "Menanyakan prosedur perubahan mata kuliah",
                "kelengkapan_informasi": "Parsial",
                "unit_tujuan": "Bagian Akademik",
            },
            ensure_ascii=False,
        )
        result = core.parse_and_validate_output(raw)
        self.assertEqual(tuple(result.keys()), core.REQUIRED_KEYS)
        self.assertEqual(
            result["topik_layanan"],
            "KRS",
        )

    def test_empty_string_and_null_normalized_to_tidak_diketahui(self) -> None:
        raw = json.dumps(
            {
                "topik_layanan": "Surat Keterangan",
                "kebutuhan_utama": "   ",
                "kelengkapan_informasi": None,
                "unit_tujuan": "",
            }
        )
        result = core.parse_and_validate_output(raw)
        self.assertEqual(result["kebutuhan_utama"], "Tidak Diketahui")
        self.assertEqual(result["kelengkapan_informasi"], "Tidak Diketahui")
        self.assertEqual(result["unit_tujuan"], "Tidak Diketahui")

    def test_rejects_markdown_fences_and_extra_prose(self) -> None:
        fenced = (
            "```json\n"
            '{"topik_layanan": "KRS", "kebutuhan_utama": "A", '
            '"kelengkapan_informasi": "Lengkap", "unit_tujuan": "Bagian Akademik"}\n'
            "```"
        )
        with self.assertRaises(core.ResponseValidationError):
            core.parse_and_validate_output(fenced)

        with_prose = (
            "Berikut hasilnya:\n"
            '{"topik_layanan": "KRS", "kebutuhan_utama": "A", '
            '"kelengkapan_informasi": "Lengkap", "unit_tujuan": "Bagian Akademik"}'
        )
        with self.assertRaises(core.ResponseValidationError):
            core.parse_and_validate_output(with_prose)

    def test_rejects_non_dict_missing_extra_or_non_string_values(self) -> None:
        with self.assertRaises(core.ResponseValidationError):
            core.parse_and_validate_output('["bukan", "objek"]')

        missing_key = json.dumps(
            {
                "topik_layanan": "KRS",
                "kebutuhan_utama": "A",
                "kelengkapan_informasi": "Parsial",
            }
        )
        with self.assertRaises(core.ResponseValidationError):
            core.parse_and_validate_output(missing_key)

        extra_key = json.dumps(
            {
                "topik_layanan": "KRS",
                "kebutuhan_utama": "A",
                "kelengkapan_informasi": "Lengkap",
                "unit_tujuan": "Bagian Akademik",
                "tambahan": "Tidak boleh ada",
            }
        )
        with self.assertRaises(core.ResponseValidationError):
            core.parse_and_validate_output(extra_key)

        non_string_val = json.dumps(
            {
                "topik_layanan": ["KRS"],
                "kebutuhan_utama": "A",
                "kelengkapan_informasi": "Lengkap",
                "unit_tujuan": "Bagian Akademik",
            }
        )
        with self.assertRaises(core.ResponseValidationError):
            core.parse_and_validate_output(non_string_val)

    def test_extract_message_content_validation(self) -> None:
        valid_resp = {"choices": [{"message": {"content": '{"ok": true}'}}]}
        self.assertEqual(core.extract_message_content(valid_resp), '{"ok": true}')

        for bad_resp in (
            {},
            {"choices": []},
            {"choices": [{}]},
            {"choices": [{"message": {"content": ""}}]},
        ):
            with self.assertRaises(core.ResponseValidationError):
                core.extract_message_content(bad_resp)  # type: ignore[arg-type]


class TestApiErrorHandlingAndCliInput(unittest.TestCase):
    """Menguji penanganan error HTTP/jaringan (mock) dan pembacaan input CLI."""

    def setUp(self) -> None:
        self.secret_key = "sk-rahasia-tidak-boleh-bocor"
        self.config = {
            "api_key": self.secret_key,
            "base_url": "https://api.openai.com/v1",
            "model": "gpt-4o-mini",
            "timeout": 15.0,
            "use_json_mode": False,
        }
        self.messages = core.build_messages("Bagaimana cara mengurus transkrip?")

    def test_timeout_and_connection_error(self) -> None:
        with patch("core.requests.post", side_effect=requests.Timeout("timed out")):
            with self.assertRaises(core.LLMAPIError) as ctx:
                core.call_llm_api(self.messages, self.config)
            self.assertNotIn(self.secret_key, str(ctx.exception))

        with patch(
            "core.requests.post",
            side_effect=requests.ConnectionError(f"failed with {self.secret_key}"),
        ):
            with self.assertRaises(core.LLMAPIError) as ctx:
                core.call_llm_api(self.messages, self.config)
            self.assertNotIn(self.secret_key, str(ctx.exception))

    def test_http_401_and_500_never_leak_api_key(self) -> None:
        mock_401 = MagicMock(status_code=401)
        with patch("core.requests.post", return_value=mock_401):
            with self.assertRaises(core.LLMAPIError) as ctx:
                core.call_llm_api(self.messages, self.config)
            self.assertNotIn(self.secret_key, str(ctx.exception))

        mock_429 = MagicMock(status_code=429)
        mock_429.json.return_value = {"error": {"message": f"quota exceeded {self.secret_key}"}}
        with patch("core.requests.post", return_value=mock_429):
            with self.assertRaises(core.LLMAPIError) as ctx:
                core.call_llm_api(self.messages, self.config)
            self.assertNotIn(self.secret_key, str(ctx.exception))
            self.assertIn("quota exceeded", str(ctx.exception))

        mock_500 = MagicMock(status_code=500)
        mock_500.json.return_value = {"error": {"message": f"bad {self.secret_key}"}}
        with patch("core.requests.post", return_value=mock_500):
            with self.assertRaises(core.LLMAPIError) as ctx:
                core.call_llm_api(self.messages, self.config)
            self.assertNotIn(self.secret_key, str(ctx.exception))
            self.assertIn("[REDACTED]", str(ctx.exception))

    def test_use_json_mode_flag_passed_only_when_enabled(self) -> None:
        mock_ok = MagicMock(status_code=200)
        mock_ok.json.return_value = {"choices": [{"message": {"content": "{}"}}]}

        with patch("core.requests.post", return_value=mock_ok) as mock_post:
            core.call_llm_api(self.messages, self.config)
            sent_payload = mock_post.call_args.kwargs["json"]
            self.assertNotIn("response_format", sent_payload)

            cfg_json = dict(self.config, use_json_mode=True)
            core.call_llm_api(self.messages, cfg_json)
            sent_payload_json = mock_post.call_args.kwargs["json"]
            self.assertEqual(
                sent_payload_json["response_format"],
                {"type": "json_object"},
            )

    def test_read_multiline_input_stops_on_blank_line_or_end(self) -> None:
        lines_blank = iter(["Baris satu.", "Baris dua.", ""])
        with patch.object(builtins, "print"):
            result_blank = core.read_multiline_input(lambda _: next(lines_blank))
        self.assertEqual(result_blank, "Baris satu.\nBaris dua.")

        lines_end = iter(["Catatan satu baris.", "END"])
        with patch.object(builtins, "print"):
            result_end = core.read_multiline_input(lambda _: next(lines_end))
        self.assertEqual(result_end, "Catatan satu baris.")


if __name__ == "__main__":
    unittest.main()
