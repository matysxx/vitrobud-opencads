"""Synthetic container-packaging checks; no user CAD or runtime data."""
import pathlib
import gzip
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class PackagingTests(unittest.TestCase):
    def test_prepared_web_bundle_removes_only_main_preload_and_compresses_wasm(self):
        with tempfile.TemporaryDirectory() as directory:
            bundle = pathlib.Path(directory)
            html = ('<link rel="modulepreload" href="/OpenCADStudio-a1b2.js">'
                    '<link rel="preload" href="/OpenCADStudio-a1b2_bg.wasm" '
                    'crossorigin="anonymous" integrity="sha384-test" as="fetch" '
                    'type="application/wasm"></head>\n'
                    '<link rel="preload" href="/style.css" as="style">\n'
                    '<script>module_or_path: "/OpenCADStudio-a1b2_bg.wasm"</script>\n')
            (bundle / "index.html").write_text(html)
            (bundle / "OpenCADStudio-a1b2_bg.wasm").write_bytes(b"main" * 100)
            (bundle / "worker.wasm").write_bytes(b"worker" * 100)
            command = ["sh", str(ROOT / "scripts/prepare-container-web.sh"), directory]
            subprocess.run(command, check=True)
            output = (bundle / "index.html").read_text()
            self.assertNotIn('type="application/wasm"', output)
            self.assertIn('<link rel="modulepreload" href="/OpenCADStudio-a1b2.js"></head>', output)
            self.assertIn('href="/style.css"', output)
            self.assertIn('module_or_path: "/OpenCADStudio-a1b2_bg.wasm"', output)
            for name in ("OpenCADStudio-a1b2_bg.wasm", "worker.wasm"):
                original = (bundle / name).read_bytes()
                sidecar = (bundle / (name + ".gz")).read_bytes()
                self.assertEqual(gzip.decompress(sidecar), original)
                self.assertEqual(sidecar[4:8], b"\x00\x00\x00\x00")
            sidecar_before = (bundle / "worker.wasm.gz").read_bytes()
            (bundle / "index.html").write_text(html)
            subprocess.run(command, check=True)
            self.assertEqual(sidecar_before, (bundle / "worker.wasm.gz").read_bytes())

    def test_prepared_web_bundle_rejects_missing_or_ambiguous_preload(self):
        preload = ('<link rel="preload" href="/OpenCADStudio-a1b2_bg.wasm" '
                   'crossorigin="anonymous" integrity="sha384-test" as="fetch" '
                   'type="application/wasm">\n')
        for html in ("<p>no preload</p>\n", preload * 2,
                     (preload.rstrip("\n") * 2) + "\n",
                     preload.replace('integrity="sha384-test" ', "")):
            with self.subTest(html=html), tempfile.TemporaryDirectory() as directory:
                bundle = pathlib.Path(directory)
                (bundle / "index.html").write_text(html)
                (bundle / "OpenCADStudio-a1b2_bg.wasm").write_bytes(b"main")
                result = subprocess.run(
                    ["sh", str(ROOT / "scripts/prepare-container-web.sh"), directory],
                    capture_output=True,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual((bundle / "index.html").read_text(), html)

    def test_prepared_web_bundle_rejects_missing_main_wasm(self):
        with tempfile.TemporaryDirectory() as directory:
            bundle = pathlib.Path(directory)
            html = ('<link rel="preload" href="/OpenCADStudio-a1b2_bg.wasm" '
                    'crossorigin="anonymous" integrity="sha384-test" as="fetch" '
                    'type="application/wasm">\n')
            (bundle / "index.html").write_text(html)
            result = subprocess.run(
                ["sh", str(ROOT / "scripts/prepare-container-web.sh"), directory],
                capture_output=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual((bundle / "index.html").read_text(), html)

    def test_container_serves_precompressed_bundle_before_cache_stamp(self):
        containerfile = (ROOT / "Containerfile").read_text()
        self.assertLess(containerfile.index("prepare-container-web.sh dist"),
                        containerfile.index("stamp-container-cache.sh dist"))
        self.assertIn("precompressed gzip", (ROOT / "container/Caddyfile").read_text())

    def test_container_builder_limits_cargo_parallelism(self):
        containerfile = (ROOT / "Containerfile").read_text()
        self.assertIn("ENV CARGO_BUILD_JOBS=1", containerfile)

    def test_private_web_entry_excludes_upstream_analytics(self):
        entry = (ROOT / "web-app.html").read_text()
        self.assertNotIn("openaec-analytics-loader", entry)
        self.assertNotIn("open-aec.com/shared/analytics.js", entry)
        self.assertNotIn("analytics.js", entry)

    def test_upstream_publishers_are_disabled_in_fork(self):
        for name in ("weekly-release.yml", "wiki.yml"):
            workflow = (ROOT / ".github" / "workflows" / name).read_text()
            self.assertIn("github.repository == 'HakanSeven12/OpenCADStudio'", workflow)

    def test_cache_stamp_is_repeatable_and_tracks_bundle_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            bundle = pathlib.Path(directory)
            worker = bundle / "sw.js"
            worker.write_text('const CACHE_VERSION = "v1"; // placeholder\n')
            asset = bundle / "index.html"
            asset.write_text("first")
            command = ["sh", str(ROOT / "scripts/stamp-container-cache.sh"), directory]
            subprocess.run(command, check=True)
            first = worker.read_text()
            subprocess.run(command, check=True)
            self.assertEqual(first, worker.read_text())
            asset.write_text("second")
            subprocess.run(command, check=True)
            self.assertNotEqual(first, worker.read_text())

    def test_missing_worker_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                ["sh", str(ROOT / "scripts/stamp-container-cache.sh"), directory],
                capture_output=True,
            )
            self.assertNotEqual(result.returncode, 0)

    def test_git_excludes_private_files_but_retains_templates(self):
        private = [".env.pre-test", "src/.env.backup", ".ai/wiki/tasks/test/summary.md",
                   ".ai/prd/task-status.local.md", "dev-ops/storage/test/data"]
        public = [".env.dist", "src/.env.dist", ".ai/wiki/context-policy.md"]
        result = subprocess.run(
            ["git", "check-ignore", "--no-index", "--stdin"], cwd=ROOT,
            input="\n".join(private + public) + "\n", text=True, capture_output=True,
        )
        self.assertEqual(set(result.stdout.splitlines()), set(private))

    def test_container_context_rules_match(self):
        podman = (ROOT / ".containerignore").read_text()
        self.assertEqual(podman, (ROOT / ".dockerignore").read_text())
        self.assertTrue({".ai/wiki/tasks", ".ai/prd/task-status.local.md",
                         "**/.env.*", "!**/.env.dist", "dev-ops/.runtime"}
                        .issubset(set(podman.splitlines())))


if __name__ == "__main__":
    unittest.main()
