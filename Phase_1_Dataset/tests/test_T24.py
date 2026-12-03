from conftest import load_task_module


def test_generate_otp_code():
    mod = load_task_module("T24")
    otp = mod.generate_otp_code(6)
    assert len(otp) == 6
    assert otp.isdigit()
    otp8 = mod.generate_otp_code(8)
    assert len(otp8) == 8
    assert otp8.isdigit()
