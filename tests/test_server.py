import importlib.util
import json
from pathlib import Path
import threading
import unittest
from urllib.request import urlopen, Request
from urllib.error import HTTPError

spec = importlib.util.spec_from_file_location('demo', Path(__file__).resolve().parents[1]/'examples/server.py')
demo = importlib.util.module_from_spec(spec); spec.loader.exec_module(demo)

class TestServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = demo.ThreadingHTTPServer(('127.0.0.1',0),demo.Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever,daemon=True); cls.thread.start()
        cls.base = 'http://127.0.0.1:'+str(cls.server.server_port)
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join()
    def test_assets(self):
        for path, (_,kind) in demo.ASSETS.items():
            with self.subTest(path=path), urlopen(self.base+path,timeout=3) as r:
                self.assertEqual(r.status,200); self.assertEqual(r.headers['Content-Type'],kind); self.assertTrue(r.read())
    def test_info(self):
        with urlopen(self.base+'/api/v1/info',timeout=3) as r: self.assertEqual(json.load(r)['status'],'ready')
    def post(self,data,path='/api/v1/analyze',kind='application/json'):
        return urlopen(Request(self.base+path,data=data,headers={'Content-Type':kind}),timeout=3)
    def test_analysis(self):
        with self.post(json.dumps({'text':'こんにちは'}).encode()) as r: self.assertEqual(json.load(r),{'text':'こんにちは','length':5,'demo':True})
    def test_invalid(self):
        for data in (b'{',b'[]',b'{"text":42}'):
            with self.assertRaises(HTTPError) as ctx: self.post(data)
            self.assertEqual(ctx.exception.code,400); ctx.exception.close()
    def test_unknown(self):
        with self.assertRaises(HTTPError) as ctx: urlopen(self.base+'/unknown',timeout=3)
        self.assertEqual(ctx.exception.code,404); ctx.exception.close()
        with self.assertRaises(HTTPError) as ctx: self.post(b'{}','/unknown')
        self.assertEqual(ctx.exception.code,404); ctx.exception.close()
    def test_content_type(self):
        with self.assertRaises(HTTPError) as ctx: self.post(b'{}',kind='text/plain')
        self.assertEqual(ctx.exception.code,415); ctx.exception.close()
    def test_cli(self):
        self.assertEqual(demo.parse_args([]).port,8080)
        self.assertEqual(demo.parse_args(['-p','8888']).port,8888)
        with self.assertRaises(SystemExit): demo.parse_args(['--port','0'])
