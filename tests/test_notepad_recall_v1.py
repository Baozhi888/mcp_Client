import unittest
import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"notepad_mcp"))
from recall_v1 import recall

class Recall(unittest.TestCase):
    rows=[dict(id=1,title='天文望远镜',content='观星'),dict(id=2,content='天文望远镜'),dict(id=3,tags='LED灯带')]
    def test_title(self): self.assertEqual(recall(self.rows,'天文望远镜')[0]['id'],1)
    def test_partial(self): self.assertEqual(recall(self.rows,'上次的望远镜',1)[0]['id'],1)
    def test_tag(self): self.assertEqual(recall(self.rows,'ｌｅｄ')[0]['id'],3)
    def test_empty(self): self.assertFalse(recall(self.rows,' '))
    def test_missing(self): self.assertFalse(recall(self.rows,'火山岩'))
    def test_delete(self): self.assertFalse(recall(self.rows[:2],'灯带'))
