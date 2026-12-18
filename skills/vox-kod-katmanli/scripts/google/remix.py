import sys; sys.argv=["x"]
exec(open("spec.py").read().split('if __name__ == "__main__":')[0])
from vox_engine import mix_audio
mix_audio(SPEC, "yeni_ses.wav"); print("ses ok", SPEC.get("music"))
