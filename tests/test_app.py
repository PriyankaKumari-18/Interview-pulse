import os, tempfile, unittest
from unittest.mock import patch
from app import create_app

class InterviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.env = patch.dict(os.environ, {"OPENAI_API_KEY":""})
        self.env.start()
        self.app = create_app({"TESTING":True, "SECRET_KEY":"test", "DB_ENGINE":"sqlite", "DB_PATH":self.temp.name+"/test.db"})
        self.client = self.app.test_client()
    def tearDown(self):
        self.env.stop()
        self.temp.cleanup()
    def test_full_session_and_history(self):
        r=self.client.post("/api/interviews",json={"kind":"Mixed","role":"Python Developer","difficulty":"Beginner","count":3})
        self.assertEqual(r.status_code,201)
        data=r.json;self.assertEqual(len(data["questions"]),3);self.assertNotIn("example",data["questions"][0])
        path="/api/interviews/"+data["id"]
        for i in range(3):
            r=self.client.post(path+"/answer",json={"index":i,"answer":"For example, I explain the concept and apply it in a practical project.", "skip":False})
            self.assertEqual(r.status_code,200);self.assertEqual(len(r.json["results"]),i+1)
        self.assertIsNotNone(r.json["completed_at"])
        self.assertGreaterEqual(r.json["score"],0)
        self.assertEqual(self.client.get("/api/interviews").json["interviews"][0]["answered_count"],3)
        other=self.app.test_client();self.assertEqual(other.get(path).status_code,404)
        repeat=self.client.post(path+"/answer",json={"index":2,"answer":"retry"})
        self.assertEqual(len(repeat.json["results"]),3)
    def test_bad_settings_and_skip(self):
        self.assertEqual(self.client.post("/api/interviews",json={"kind":"bad"}).status_code,400)
        item=self.client.post("/api/interviews",json={"kind":"HR","role":"Software Developer","difficulty":"Advanced","count":5}).json
        path="/api/interviews/"+item["id"]+"/answer"
        self.assertEqual(self.client.post(path,json={"index":1,"answer":"oops"}).status_code,409)
        self.assertEqual(self.client.post(path,json={"index":0,"answer":""}).status_code,400)
        r=self.client.post(path,json={"index":0,"answer":"","skip":True})
        self.assertEqual(r.json["results"][0]["score"],0)
        self.assertTrue(r.json["results"][0]["skipped"])
    def test_home_status(self):
        self.assertEqual(self.client.get("/").status_code,200)
        self.assertFalse(self.client.get("/api/status").json["ai_configured"])

if __name__=="__main__": unittest.main()
