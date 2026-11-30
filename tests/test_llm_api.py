"""LiteLLM proxy testi: gerçek anahtar ve internet gerektirmez (modellere sahte cevap verdirir).
Çalıştır:  python3 -m unittest tests.test_llm_api -v
"""
import json, os, pathlib, subprocess, tempfile, time, unittest, urllib.error, urllib.request

import yaml

KOK = pathlib.Path(__file__).resolve().parent.parent
PORT = int(os.environ.get("TEST_PORT", "4111"))
URL = f"http://127.0.0.1:{PORT}"
ANAHTAR = "sk-test-anahtari"
MODELLER = {"claude-opus", "claude-sonnet", "claude-haiku", "gpt", "gemini"}
# Yerel adrese giden istekler vekile (proxy) uğramasın
ACICI = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def istek(yol, govde=None, anahtar=ANAHTAR):
    basliklar = {"Content-Type": "application/json"}
    if anahtar:
        basliklar["Authorization"] = "Bearer " + anahtar
    r = urllib.request.Request(URL + yol, headers=basliklar,
                               data=json.dumps(govde).encode() if govde else None)
    with ACICI.open(r, timeout=60) as cevap:
        return json.load(cevap)


class LLMAPITesti(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ortam = dict(os.environ, LITELLM_MASTER_KEY=ANAHTAR,
                     ANTHROPIC_API_KEY="sk-ant-sahte", OPENAI_API_KEY="sk-sahte",
                     GEMINI_API_KEY="sahte", NO_PROXY="*", no_proxy="*")
        # Gerçek config.yaml'ın kopyası; her modele sahte cevap eklenir, internete çıkılmaz
        ayar = yaml.safe_load((KOK / "llm-api" / "config.yaml").read_text(encoding="utf-8"))
        for m in ayar["model_list"]:
            m["litellm_params"]["mock_response"] = "merhaba " + m["model_name"]
        cls.gecici = tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False)
        yaml.safe_dump(ayar, cls.gecici)
        cls.gecici.close()
        cls.log = open(KOK / "tests" / "litellm-test.log", "w")
        cls.surec = subprocess.Popen(
            ["litellm", "--config", cls.gecici.name, "--port", str(PORT)],
            env=ortam, stdout=cls.log, stderr=subprocess.STDOUT)
        for _ in range(90):
            try:
                with ACICI.open(URL + "/health/liveliness", timeout=2):
                    return
            except Exception:
                if cls.surec.poll() is not None:
                    break
                time.sleep(1)
        cls.tearDownClass()
        raise RuntimeError("Proxy açılmadı; tests/litellm-test.log dosyasına bak.")

    @classmethod
    def tearDownClass(cls):
        cls.surec.terminate()
        try:
            cls.surec.wait(10)
        except subprocess.TimeoutExpired:
            cls.surec.kill()
        cls.log.close()
        os.unlink(cls.gecici.name)

    def test_modeller_listeleniyor(self):
        adlar = {m["id"] for m in istek("/v1/models")["data"]}
        self.assertTrue(MODELLER <= adlar, f"Eksik modeller: {MODELLER - adlar}")

    def test_her_model_cevap_veriyor(self):
        for model in sorted(MODELLER):
            with self.subTest(model=model):
                cevap = istek("/v1/chat/completions", {
                    "model": model,
                    "messages": [{"role": "user", "content": "selam"}]})
                self.assertEqual(cevap["choices"][0]["message"]["content"], f"merhaba {model}")

    def test_sifresiz_istek_reddediliyor(self):
        with self.assertRaises(urllib.error.HTTPError) as hata:
            istek("/v1/models", anahtar=None)
        self.assertIn(hata.exception.code, (400, 401, 403))


if __name__ == "__main__":
    unittest.main(verbosity=2)
