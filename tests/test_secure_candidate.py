import unittest
from unittest.mock import patch
import ilink

class SecureCandidateTests(unittest.TestCase):
    def test_urls(self):
        hosts = {"novac2c.cdn.weixin.qq.com"}
        good = "https://novac2c.cdn.weixin.qq.com/c2c/download"
        self.assertEqual(ilink._validate_wechat_url(good, hosts), good)
        for bad in ("http://novac2c.cdn.weixin.qq.com/x", "https://127.0.0.1/x",
                    "https://novac2c.cdn.weixin.qq.com.evil.test/x",
                    "https://evil@novac2c.cdn.weixin.qq.com/x",
                    "https://novac2c.cdn.weixin.qq.com:444/x"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                ilink._validate_wechat_url(bad, hosts)
    def test_outbound_denied(self):
        with patch.object(ilink, "load_owner_ids", return_value={"owner"}), patch.object(ilink, "load_session") as session:
            self.assertEqual(ilink.cmd_send("other", "ctx", "hello"), 1)
            self.assertEqual(ilink.cmd_proactive("other", "hello"), 1)
            self.assertEqual(ilink.cmd_send_media("other", "ctx", "/tmp/test", 2), 1)
            self.assertEqual(ilink.cmd_proactive_media("other", "/tmp/test", 2), 1)
            self.assertEqual(ilink.cmd_typing("other", "start"), 1)
            session.assert_not_called()
    def test_updates_disabled(self):
        self.assertEqual(ilink.cmd_version_check(), 1)
        self.assertEqual(ilink.cmd_update_to("v99.0.0"), 1)
        self.assertEqual(ilink.cmd_rollback(), 1)

if __name__ == "__main__":
    unittest.main()
