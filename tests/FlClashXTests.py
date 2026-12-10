"""Exercise the process checks without starting FlClashX or touching pf."""
from dataclasses import replace
from concurrent.futures import Future
from pathlib import Path
import runpy
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


controls = Path(__file__).resolve().parents[1] / "outputs/flclashx-guard"
guard = runpy.run_path(str(controls / "egress-guard"))
guide = runpy.run_path(str(controls / "guard-guide"))
pair = guard["pair"]
Process = guard["Process"]


class FlClashXTests(unittest.TestCase):
    def setUp(self):
        owner = patch.dict(pair.__globals__, gui_owner=lambda: 501)
        owner.start()
        self.addCleanup(owner.stop)
        self.gui = Process(10, 1, 501, 501, 20, 39999,
                           "/Applications/FlClashX.app/Contents/MacOS/FlClashX")
        self.core = Process(11, 10, 501, 0, 20, 39999,
                            "/Library/Application Support/com.follow.clashx/FlClashCore")

    def test_accepts_the_privileged_flclashx_core(self):
        self.assertEqual(pair(39999, [self.gui, self.core]), self.core)

    def test_rejects_the_original_flclash(self):
        gui = Process(10, 1, 501, 501, 20, 39999,
                      "/Applications/FlClash.app/Contents/MacOS/FlClash")
        core = Process(11, 10, 501, 0, 20, 39999,
                       "/Applications/FlClash.app/Contents/MacOS/FlClashCore")
        with self.assertRaises(guard["GuardError"]):
            pair(39999, [gui, core])

    def test_rejects_a_core_outside_the_flclashx_privileged_location(self):
        core = replace(self.core, path="/Applications/FlClashX.app/Contents/MacOS/FlClashCore")
        with self.assertRaises(guard["GuardError"]):
            pair(39999, [self.gui, core])

    def test_requires_the_core_to_inherit_the_dedicated_group(self):
        with self.assertRaises(guard["GuardError"]):
            pair(39999, [self.gui, replace(self.core, egid=20)])

    def test_guide_detects_a_bundled_core_still_running_after_gui_exit(self):
        bundled = replace(self.core, ppid=1, euid=501, egid=20,
                          path="/Applications/FlClashX.app/Contents/MacOS/FlClashCore")
        engine = dict(guard, processes=lambda: [bundled])
        self.assertEqual(guide["launch_info"](engine), ("ordinary", 0))


class ConnectivityTests(unittest.TestCase):
    def setUp(self):
        self.check = guide["site_results"]
        patcher = patch.dict(self.check.__globals__, APP_MODE=False,
                             result=lambda label, ok: ok, log_result=lambda label, ok: None)
        patcher.start()
        self.addCleanup(patcher.stop)

    def sites(self, first, second):
        pending = []
        for label, outcome in (("Cloudflare", first), ("Google", second)):
            future = Future()
            future.set_result(outcome)
            pending.append((label, future))
        return pending

    def test_one_https_response_confirms_connectivity(self):
        self.assertTrue(self.check(self.sites("http", "blocked"), "日常保护"))

    def test_tcp_connection_alone_does_not_confirm_connectivity(self):
        self.assertFalse(self.check(self.sites("connected", "blocked"), "日常保护"))

    def test_lock_requires_all_targets_to_be_unreachable(self):
        self.assertFalse(self.check(self.sites("http", "blocked"), "登录后接通前", expect_offline=True))
        self.assertTrue(self.check(self.sites("blocked", "dns"), "登录后接通前", expect_offline=True))


class AutomaticReconnectTests(unittest.TestCase):
    def setUp(self):
        self.client = Process(10, 1, 501, 501, 20, 20,
                              "/Applications/FlClashX.app/Contents/MacOS/FlClashX")
        self.engine = dict(guard, gui_owner=lambda: 501)

    def test_selects_an_ordinary_launch_by_the_desktop_user(self):
        self.assertEqual(guide["ordinary_client_pid"](self.engine, [self.client], 39999), 10)

    def test_ignores_guard_launch_before_the_core_appears(self):
        client = replace(self.client, egid=39999)
        self.assertIsNone(guide["ordinary_client_pid"](self.engine, [client], 39999))

    def test_ignores_a_duplicate_or_another_users_launch(self):
        other = replace(self.client, pid=11, ruid=502, euid=502)
        candidate = guide["ordinary_client_pid"]
        self.assertIsNone(candidate(self.engine, [other], 39999))
        self.assertIsNone(candidate(self.engine, [self.client, other], 39999))

    def test_automatic_reconnect_keeps_the_login_item_without_boot_protection(self):
        wanted = guide["login_wanted"]
        with tempfile.TemporaryDirectory() as folder:
            flag = Path(folder) / "auto-reconnect"
            with patch.dict(wanted.__globals__, AUTO_FLAG=flag):
                self.assertFalse(wanted({"boot_registered": lambda: False}))
                flag.touch()
                self.assertTrue(wanted({"boot_registered": lambda: False}))
                self.assertTrue(wanted({"boot_registered": lambda: True}))

    def test_waits_for_a_slow_tun_through_the_privileged_preview(self):
        wait = guide["wait_for_automatic_tun"]
        client = replace(self.client, egid=39999)
        engine = dict(self.engine, processes=lambda: [client])
        elapsed = [0.0]
        actions = []

        def controller(action):
            actions.append(action)
            return SimpleNamespace(returncode=0 if elapsed[0] >= 32 else 1)

        def sleep(seconds):
            elapsed[0] += seconds

        clock = SimpleNamespace(monotonic=lambda: elapsed[0], sleep=sleep)
        with patch.dict(wait.__globals__, controller=controller, time=clock,
                        dedicated_gid=lambda _: 39999, owns_guide=lambda: True):
            self.assertTrue(wait(engine))
        self.assertGreaterEqual(elapsed[0], 32)
        self.assertEqual(set(actions), {"preview"})

    def test_stops_waiting_if_the_protected_gui_exits(self):
        wait = guide["wait_for_automatic_tun"]
        engine = dict(self.engine, processes=lambda: [])
        with patch.dict(wait.__globals__, dedicated_gid=lambda _: 39999, owns_guide=lambda: True):
            self.assertFalse(wait(engine))


class AppNamingTests(unittest.TestCase):
    def test_prefers_the_new_app_to_a_legacy_installation_during_migration(self):
        locate = guard["installed_panel"]
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder) / "user"
            system = Path(folder) / "Applications"
            legacy = home / "Applications/FlClash 出网保护.app"
            new = system / "FlClashX Egress Guard.app"
            for bundle in (legacy, new):
                guide = bundle / "Contents/Resources/guard-guide"
                guide.parent.mkdir(parents=True)
                guide.touch()
            self.assertEqual(locate(home, system), new)
            (new / "Contents/Resources/guard-guide").unlink()
            self.assertEqual(locate(home, system), legacy)


if __name__ == "__main__":
    unittest.main()
